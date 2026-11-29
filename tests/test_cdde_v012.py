"""Offline regression fixtures; API responses are mocked, not live evidence."""
import csv
import json
import os
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
from discovery import search as s
from discovery.scripts.audit_run import audit


class MetadataRepairTests(unittest.TestCase):
    def test_zenodo_link_fields(self):
        for key in ('html', 'self_html'):
            self.assertEqual(s.zenodo_url({'id':123, 'links':{key:'https://zenodo.org/records/123'}}), 'https://zenodo.org/records/123')

    def test_zenodo_doi_fallback(self):
        payload={'hits':{'hits':[{'id':123,'doi':'10.5281/zenodo.123','metadata':{'title':'HF'},'links':{}}]}}
        self.assertEqual(list(s.normalize('zenodo',payload))[0][-1], 'https://doi.org/10.5281/zenodo.123')

    def test_zenodo_record_fallback(self):
        self.assertEqual(s.zenodo_url({'id':123,'links':{'html':'https://example.invalid/fake'}}), 'https://zenodo.org/records/123')
        self.assertIsNone(s.zenodo_url({}))

    def test_geo_exact_query_has_series_filter(self):
        q=s.GEO_EXACT_QUERY
        self.assertIn('gse[Entry Type]',q)
        self.assertEqual(parse_qs(urlsplit(s.geo_url(q)).query)['term'],[q])

    def test_geo_summary_url(self):
        with patch.dict(os.environ,{'CDDE_EMAIL':'contact@example.invalid'}):
            u=s.geo_summary_url(['123','456'])
            self.assertEqual(parse_qs(urlsplit(u).query)['id'],['123,456'])
            self.assertNotIn('email=',s.safe_url(u))

    def test_geo_exact_resolution_and_nonseries(self):
        records={'result':{'uids':['1','2','3','4'],'1':{'accession':'GSE59867','title':'HF','taxon':'Homo sapiens'},'2':{'accession':'GSE999','title':'Other'},'3':{'accession':'GDS5','title':'Dataset'},'4':{'accession':'GPL2','title':'Platform'}}}
        rows,decisions=s.resolve_geo(['1','2','3','4','5'],records,'GSE59867')
        self.assertEqual([r[0] for r in rows],['GSE59867'])
        self.assertEqual([r['decision'] for r in decisions],['accepted_series','not_requested_accession','non_series','non_series','unresolved_summary'])

    def test_geo_missing_fields(self):
        _,decisions=s.resolve_geo(['1','2'],{'result':{'1':{'accession':'GSE1'},'2':{'title':'HF'}}})
        self.assertEqual([r['decision'] for r in decisions],['missing_title','unresolved_accession'])

    def test_geo_error_response(self):
        for p in ({'error':'fail'},{'esearchresult':{'count':'1','idlist':['invalid']}}):
            with self.assertRaises(ValueError): s.geo_ids(p)
        with self.assertRaises(ValueError): s.resolve_geo(['1'],{'error':'fail'})

    def run_geo(self, search, summary=None, query=None):
        query=query or s.GEO_EXACT_QUERY
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{'CDDE_EMAIL':'contact@example.invalid'}), patch.object(s,'DEADLINE',s.now()+timedelta(hours=1)), patch.object(s,'sleep_bounded'), patch.object(s,'tasks',return_value=[('geo',query,s.geo_url(query))]), patch.object(s.ur,'urlopen') as req:
            bodies=[json.dumps(search).encode()]
            if summary is not None: bodies.append(json.dumps(summary).encode())
            req.return_value.__enter__.return_value.read.side_effect=bodies
            s.run(Path(tmp),'targeted')
            folder=next(Path(tmp).iterdir())
            report=audit(folder)
            log=json.loads((folder/'search_log.jsonl').read_text())
            with (folder/'candidates.csv').open() as f: rows=list(csv.DictReader(f))
            return report,log,rows,req.call_count

    def test_geo_exact_miss_not_success(self):
        r,l,rows,n=self.run_geo({'esearchresult':{'count':'1','idlist':['1']}},{'result':{'1':{'accession':'GSE999','title':'Other'}}})
        self.assertEqual(r['failed_queries'],1)
        self.assertEqual(rows,[])
        self.assertEqual(n,2)
        self.assertTrue(r['integrity_pass'])
        self.assertIn('not resolved',l['error'])

    def test_geo_zero_broad_no_summary(self):
        r,l,rows,n=self.run_geo({'esearchresult':{'count':'0','idlist':[]}},query='broad HF')
        self.assertEqual(n,1)
        self.assertEqual(r['failed_queries'],0)
        self.assertEqual(rows,[])

    def test_geo_partial_resolution_provenance(self):
        r,l,rows,n=self.run_geo({'esearchresult':{'count':'5','idlist':['1','2']}},{'result':{'1':{'accession':'GSE59867','title':'HF'}}})
        self.assertEqual(l['status'],'partial')
        self.assertEqual(r['failed_queries'],1)
        self.assertEqual(r['http_attempts'],2)
        self.assertEqual(rows[0]['response_sha256'],l['geo_summary_sha256'])
        self.assertEqual(rows[0]['identifier'],'GSE59867')
        self.assertTrue(r['integrity_pass'])
        self.assertTrue(r['configured_email_checked'])
        self.assertFalse(r['configured_email_found'])


if __name__=='__main__': unittest.main()
