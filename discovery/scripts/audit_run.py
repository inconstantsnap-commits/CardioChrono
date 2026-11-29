"""Local run integrity audit; prints aggregates, never raw request URLs."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
from collections import Counter
from urllib.parse import quote, quote_plus, urlsplit, parse_qsl


def audit(folder):
    m = json.loads((folder / 'manifest.json').read_text())
    logs = [json.loads(line) for line in (folder / 'search_log.jsonl').read_text().splitlines() if line.strip()]
    with (folder / 'candidates.csv').open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    checks = {name: hashlib.sha256((folder / name).read_bytes()).hexdigest() == m.get('files', {}).get(name) for name in ('candidates.csv','search_log.jsonl')}
    email = os.getenv('CDDE_EMAIL','')
    texts = [(folder / name).read_text() for name in ('search_log.jsonl','candidates.csv','manifest.json')]
    email_found = bool(email and any(t in text for t in {email,quote(email,safe=''),quote_plus(email)} for text in texts))
    credential_query = any(k.lower() in {'email','api_key','access_token','token'} for r in logs for request in [r]+r.get('requests',[]) for k,v in parse_qsl(urlsplit(request.get('url','')).query,keep_blank_values=True))
    counts = Counter((r.get('source'),r.get('status')) for r in logs)
    failed = sum(r.get('status') != 'ok' for r in logs)
    report = {'run_id':m['run_id'],'version':m['version'],'profile':m.get('profile'),'git_commit':m.get('git_commit'),'git_worktree_dirty':m.get('git_worktree_dirty'),'checksums':checks,'candidate_rows':len(rows),'unique_candidate_ids':len({r['candidate_id'] for r in rows}),'queries':len(logs),'planned_queries':m.get('planned_queries'),'failed_queries':failed,'request_status_by_source':{f'{a}:{b}':n for (a,b),n in sorted(counts.items())},'configured_email_checked':bool(email),'configured_email_found':email_found,'credential_query_parameter_found':credential_query,'coverage':'first page only; no claim of exhaustion'}
    if m.get('version') == '0.1.2':
        attempts = [request for r in logs for request in r.get('requests', [])]
        report['http_attempts'] = len(attempts)
        report['http_attempts_with_json'] = sum(r.get('status') == 'ok' for r in attempts)
        report['geo_resolution'] = dict(Counter(d['decision'] for r in logs for d in r.get('geo_resolution', [])))
        report['geo_exact_accession_found'] = any(r['source']=='geo' and r['identifier']=='GSE59867' for r in rows)
        report['missing_source_url_by_source'] = dict(Counter(r['source'] for r in rows if not r.get('source_url')))
        report['missing_title_by_source'] = dict(Counter(r['source'] for r in rows if not r.get('title')))
    report['integrity_pass'] = all(checks.values()) and len(rows)==m.get('candidate_rows') and failed==m.get('failed_queries') and len(logs)==m.get('executed_queries') and not email_found and not credential_query
    if 'http_attempts' in report:
        report['integrity_pass'] = report['integrity_pass'] and report['http_attempts'] == m.get('http_attempts')
    return report

if __name__ == '__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=Path);a=p.parse_args()
    report=audit(a.folder);print(json.dumps(report,indent=2));raise SystemExit(0 if report['integrity_pass'] else 1)
