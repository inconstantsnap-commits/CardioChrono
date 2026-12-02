#!/usr/bin/env python3
"""Offline export from private response repository; default excludes names, emails and free text."""
import argparse,csv,json,hashlib,re
from pathlib import Path

def cell(v):
    s=str(v if v is not None else '')
    return "'"+s if s.lstrip().startswith(('=','+','-','@')) or s.startswith(('\t','\r','\n')) else s

def main():
    p=argparse.ArgumentParser();p.add_argument('--responses',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--include-identities',action='store_true');p.add_argument('--include-comments',action='store_true');a=p.parse_args()
    if not a.responses.is_dir(): p.error('Response directory does not exist')
    if a.out.exists():p.error('Output directory already exists; use a new path')
    survey=json.loads((Path(__file__).resolve().parents[1]/'docs/questionnaire.json').read_text())
    questions={q['id']:q for page in survey['pages'] for q in page['questions']}
    records=[]; ids=set();emails=set();duplicates=0
    for path in sorted(a.responses.glob('*.json')):
        r=json.loads(path.read_text());assert r['schema_version']=='1.0' and r['survey_id']==survey['id'] and r['survey_version']==survey['version'],f'Unsupported schema/version: {path.name}'
        assert r['questionnaire_sha256']==hashlib.sha256(json.dumps(survey,ensure_ascii=False,separators=(',',':')).encode()).hexdigest(),f'Questionnaire hash mismatch: {path.name}'
        assert r['consent'] is True and r['submission_id'] not in ids and path.stem==r['submission_id'],f'Invalid consent/ID: {path.name}'
        assert set(r['answers'])==set(questions) and all(r['answers'][k] in {o['id'] for o in q['options']} for k,q in questions.items()),f'Invalid answers: {path.name}'
        data={k:v for k,v in r.items() if k not in ('received_at_utc','payload_sha256')}
        assert hashlib.sha256(json.dumps(data,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()==r['payload_sha256'],f'Payload hash mismatch: {path.name}'
        ids.add(r['submission_id']);email=r['reviewer']['email'].strip().casefold();duplicates+=int(email in emails);emails.add(email);records.append(r)
    a.out.mkdir(parents=True)
    common=['submission_id','survey_version','received_at_utc','specialty','experience','independence']+(['name','email'] if a.include_identities else [])
    def base(r):return {**{k:r[k] for k in common[:3]},**{k:r['reviewer'][k] for k in common[3:]}}
    def write(name,fields,rows):
        with (a.out/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows({k:cell(v) for k,v in r.items()} for r in rows)
    write('responses_wide.csv',common+list(questions)+([k+'_comment' for k in questions] if a.include_comments else []),({**base(r),**r['answers'],**({k+'_comment':r.get('comments',{}).get(k,'') for k in questions} if a.include_comments else {})} for r in records))
    write('responses_long.csv',common+['question_id','option_id','option_label']+(['comment'] if a.include_comments else []),({**base(r),'question_id':k,'option_id':r['answers'][k],'option_label':next(o['label'] for o in q['options'] if o['id']==r['answers'][k]),**({'comment':r.get('comments',{}).get(k,'')} if a.include_comments else {})} for r in records for k,q in questions.items()))
    write('option_counts.csv',['question_id','option_id','option_label','n'],({'question_id':k,'option_id':o['id'],'option_label':o['label'],'n':sum(r['answers'][k]==o['id'] for r in records)} for k,q in questions.items() for o in q['options']))
    (a.out/'summary.json').write_text(json.dumps({'survey_version':survey['version'],'submissions':len(records),'repeated_email_submissions_flagged':duplicates,'identities_included':a.include_identities,'comments_included':a.include_comments,'status':'descriptive only; no clinical approval or automatic consensus'},indent=2)+'\n')
    print(f'Exported {len(records)} responses; repeated-email submissions flagged: {duplicates}. Keep exports restricted.')
if __name__=='__main__':main()
