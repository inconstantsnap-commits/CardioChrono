"""Metadata-only discovery; Python 3.11+, standard library. No patient downloads."""
import argparse,csv,datetime as dt,hashlib,json,os,pathlib,time,urllib.parse as up,urllib.request as ur,urllib.error as ue,uuid
ROOT=pathlib.Path(__file__).resolve().parent
DEADLINE=dt.datetime.fromisoformat('2026-12-01T05:59:00+00:00')
QUERIES=['heart failure improved ejection fraction longitudinal','heart failure serial LVEF case report','cardiomyopathy ejection fraction follow-up patient','carfilzomib cardiotoxicity serial echocardiography','LVAD longitudinal proteomics']
def now(): return dt.datetime.now(dt.timezone.utc)
def digest(b): return hashlib.sha256(b).hexdigest()
def url(base,**kw): return base+'?'+up.urlencode(kw)
def tasks():
 for q in QUERIES:
  yield 'europe_pmc',q,url('https://www.ebi.ac.uk/europepmc/webservices/rest/search',query=q,format='json',pageSize=100)
  yield 'datacite',q,url('https://api.datacite.org/dois',query=q,**{'page[size]':100})
  yield 'zenodo',q,url('https://zenodo.org/api/records',q=q,size=100)
  yield 'geo',q,url('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',db='gds',term=q,retmode='json',retmax=100,tool='CardioChrono',email=os.environ.get('CDDE_EMAIL',''))
  yield 'trials',q,url('https://clinicaltrials.gov/api/v2/studies',**{'query.term':q,'pageSize':100,'format':'json'})
 for accession in ['PXD060431','PXD018678','PXD045677','PXD068395','PXD068397']:
  yield 'pride',accession,'https://www.ebi.ac.uk/pride/ws/archive/v2/projects/'+accession

def normalize(source,p):
 if source=='europe_pmc':
  for r in p.get('resultList',{}).get('result',[]):
   yield r.get('doi') or r.get('pmid') or r.get('id'),r.get('title'),r.get('firstPublicationDate'),None,'https://europepmc.org/article/'+str(r.get('source','MED'))+'/'+str(r.get('id',''))
 elif source=='datacite':
  for r in p.get('data',[]):
   a=r['attributes']; yield r['id'],next((x.get('title') for x in a.get('titles',[])),None),a.get('published'),'; '.join(str(x.get('rightsUri') or x.get('rights') or '') for x in a.get('rightsList',[])),a.get('url')
 elif source=='zenodo':
  for r in p.get('hits',{}).get('hits',[]):
   a=r.get('metadata',{}); yield r.get('doi') or str(r['id']),a.get('title'),a.get('publication_date'),json.dumps(a.get('license')),r.get('links',{}).get('html')
 elif source=='geo':
  for i in p.get('esearchresult',{}).get('idlist',[]): yield i,None,None,None,'https://www.ncbi.nlm.nih.gov/gds/?term='+i+'[UID]'
 elif source=='trials':
  for r in p.get('studies',[]):
   a=r.get('protocolSection',{}).get('identificationModule',{}); i=a.get('nctId'); yield i,a.get('briefTitle'),None,None,'https://clinicaltrials.gov/study/'+str(i)
 elif source=='pride':
  i=p.get('accession'); yield i,p.get('title'),p.get('publicationDate'),None,'https://www.ebi.ac.uk/pride/archive/projects/'+str(i)

def run(out):
 if now()>=DEADLINE: print('Deadline reached; no requests'); return
 rid=now().strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:8]; folder=out/rid; folder.mkdir(parents=True); rows=[]; logs=[]
 for source,q,u in tasks():
  if now()>=DEADLINE: break
  log={'source':source,'query':q,'url':u,'retrieved_at':now().isoformat(),'status':'failed'}
  try:
   for attempt in range(3):
    try:
     with ur.urlopen(ur.Request(u,headers={'User-Agent':'CardioChrono-CDDE/0.1.0 '+os.environ.get('CDDE_EMAIL',''),'Accept':'application/json'}),timeout=30) as response:
      raw=response.read(10_000_001)
     if len(raw)>10_000_000: raise ValueError('response exceeds cap')
     break
    except ue.HTTPError as e:
     if e.code not in (429,500,502,503,504) or attempt==2: raise
     delay=e.headers.get('Retry-After',''); time.sleep(max(5*2**attempt,int(delay) if delay.isdigit() else 60))
    except (TimeoutError,ue.URLError):
     if attempt==2: raise
     time.sleep(5*2**attempt)
   p=json.loads(raw); h=digest(raw); log['sha256']=h
   # Hash raw response, but do not retain unreviewed response bodies by default.
   found=list(normalize(source,p)); log.update(status='ok',returned=len(found),coverage='first_page_only')
   for i,title,date,license,link in found:
    if not i: continue
    rows.append(dict(candidate_id=digest((source+':'+str(i)).encode())[:24],source=source,identifier=i,title=title,source_date=date,license_reported=license,source_url=link,query=q,retrieved_at=log['retrieved_at'],response_sha256=h,review_status='unreviewed',evidence_level='unknown'))
  except Exception as e: log['error']=str(e)[:500]
  logs.append(log); time.sleep(1.1)
 fields=['candidate_id','source','identifier','title','source_date','license_reported','source_url','query','retrieved_at','response_sha256','review_status','evidence_level']
 with (folder/'candidates.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
 (folder/'search_log.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in logs))
 (folder/'manifest.json').write_text(json.dumps({'run_id':rid,'version':'0.1.0','deadline':DEADLINE.isoformat(),'git_commit':os.environ.get('GITHUB_SHA','unknown'),'files':{p.name:digest(p.read_bytes()) for p in folder.iterdir()},'candidate_rows':len(rows),'failed_queries':sum(x['status']!='ok' for x in logs)},indent=2))
 print(folder)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=ROOT/'runs');run(p.parse_args().out)
