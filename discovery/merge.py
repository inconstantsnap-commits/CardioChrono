import csv,pathlib,sys
root=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); rows={}
for p in sorted(root.rglob('candidates.csv')):
 with p.open(encoding='utf-8') as f:
  for r in csv.DictReader(f):
   i=r['identifier'].lower(); key=('doi:'+i.removeprefix('https://doi.org/')) if i.startswith(('10.','https://doi.org/')) else r['candidate_id']; old=rows.get(key)
   if not old or r['retrieved_at']>old['retrieved_at']: rows[key]=r
if not rows: raise SystemExit('No candidates found; inspect logs')
with out.open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=list(next(iter(rows.values()))));w.writeheader();w.writerows(rows.values())
print(len(rows),'unique candidate identifiers')
