import csv
import json
import os
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch, MagicMock
from urllib.parse import urlsplit, parse_qs
from discovery import search as s
from discovery.scripts.audit_run import audit

class DiscoveryTests(unittest.TestCase):
 def test_pmc(self):
  r=list(s.normalize('europe_pmc',{'resultList':{'result':[{'doi':'10.1/a','title':'HF','source':'MED','id':'1'}]}}));self.assertEqual(r[0][0],'10.1/a')
 def test_tasks(self): self.assertEqual(len(list(s.tasks())),31)
 def test_deadline(self): self.assertEqual(s.DEADLINE.isoformat(),'2026-12-01T05:59:00+00:00')
 def test_zenodo_page_limit(self):
  for source,_,u in s.tasks():
   if source=='zenodo': self.assertEqual(parse_qs(urlsplit(u).query)['size'],['25'])
 def test_targeted_profile(self):
  t=list(s.tasks('targeted')); self.assertEqual(len(t),11)
  self.assertIn(('pride','PXD068672'),[(a,b) for a,b,_ in t]); self.assertIn(('geo',s.GEO_EXACT_QUERY),[(a,b) for a,b,_ in t])
 def test_redaction(self):
  with patch.dict(os.environ,{'CDDE_EMAIL':'test+tag@example.invalid'}):
   u=s.geo_url('HF'); self.assertIn('email=',u); self.assertNotIn('email=',s.safe_url(u)); self.assertNotIn('example.invalid',s.redact(u))
 def test_total_hits(self):
  self.assertEqual(s.total_hits('europe_pmc',{'hitCount':201}),201)
  self.assertEqual(s.total_hits('zenodo',{'hits':{'total':{'value':50}}}),50)
  self.assertIsNone(s.total_hits('pride',{}))
 def test_local_git(self):
  with patch.object(s.subprocess,'check_output',side_effect=['abc\n',' M discovery/search.py\n']):
   g=s.git_provenance(); self.assertEqual(g['git_commit'],'abc');self.assertTrue(g['git_worktree_dirty'])
 def test_missing_email_fails(self):
  with patch.dict(os.environ,{'CDDE_EMAIL':''}),patch.object(s,'DEADLINE',s.now()+timedelta(hours=1)):
   with self.assertRaises(SystemExit): s.run(Path('/unused'))
 def test_expired_no_requests(self):
  with patch.object(s,'DEADLINE',s.now()-timedelta(seconds=1)),patch.object(s.ur,'urlopen') as req:
   s.run(Path('/unused')); req.assert_not_called()
 def test_mocked_run_manifest_and_log(self):
  with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{'CDDE_EMAIL':'test+tag@example.invalid'}),patch.object(s,'DEADLINE',s.now()+timedelta(hours=1)),patch.object(s,'sleep_bounded'),patch.object(s,'tasks',return_value=[('geo','HF',s.url('https://example.invalid',email='test+tag@example.invalid'))]),patch.object(s.ur,'urlopen') as req:
   req.return_value.__enter__.return_value.read.side_effect=[b'{"esearchresult":{"count":"1","idlist":["123"]}}', b'{"result":{"uids":["123"],"123":{"accession":"GSE59867","title":"HF","taxon":"Homo sapiens"}}}']
   s.run(Path(tmp)); folder=next(Path(tmp).iterdir()); m=json.loads((folder/'manifest.json').read_text()); log=(folder/'search_log.jsonl').read_text(); self.assertNotIn('example.invalid%40',log); self.assertNotIn('email=',log); self.assertNotIn('test+tag',log); self.assertEqual(m['candidate_rows'],1); self.assertEqual(m['version'],'0.1.2'); self.assertEqual(m['files']['search_log.jsonl'],s.digest((folder/'search_log.jsonl').read_bytes()));self.assertEqual(m['executed_queries'],1);self.assertEqual(m['http_attempts'],2);self.assertTrue(audit(folder)['geo_exact_accession_found']);self.assertTrue(audit(folder)['integrity_pass']);(folder/'candidates.csv').write_text('tampered');self.assertFalse(audit(folder)['integrity_pass'])
 def test_mocked_error_redacted(self):
  with tempfile.TemporaryDirectory() as tmp,patch.dict(os.environ,{'CDDE_EMAIL':'test+tag@example.invalid'}),patch.object(s,'DEADLINE',s.now()+timedelta(hours=1)),patch.object(s,'sleep_bounded'),patch.object(s,'tasks',return_value=[('geo','HF','https://example.invalid')]),patch.object(s.ur,'urlopen',side_effect=ValueError('test+tag@example.invalid')):
   s.run(Path(tmp)); log=(next(Path(tmp).iterdir())/'search_log.jsonl').read_text();self.assertNotIn('test+tag',log);self.assertIn('[REDACTED]',log)
if __name__=='__main__': unittest.main()
