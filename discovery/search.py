"""Metadata-only discovery; Python 3.11+, standard library. No patient downloads."""
import argparse,csv,datetime as dt,hashlib,json,os,pathlib,subprocess,time,urllib.parse as up,urllib.request as ur,urllib.error as ue,uuid
ROOT=pathlib.Path(__file__).resolve().parent
VERSION="0.1.1"
PROTOCOL_VERSION="cdde-search-1.1"
PRIDE_ACCESSIONS=["PXD060431","PXD018678","PXD045677","PXD068395","PXD068397","PXD068672"]
TARGET_QUERIES=[
 ("europe_pmc", '(TITLE_ABS:"heart failure" OR TITLE_ABS:cardiomyopathy) AND (TITLE_ABS:"ejection fraction" OR TITLE_ABS:LVEF) AND (TITLE_ABS:"case report" OR TITLE_ABS:"follow-up" OR TITLE_ABS:recovery)'),
 ("europe_pmc", '(TITLE_ABS:"heart failure" OR TITLE_ABS:cardiomyopathy) AND (TITLE_ABS:BNP OR TITLE_ABS:"NT-proBNP" OR TITLE_ABS:troponin) AND (TITLE_ABS:serial OR TITLE_ABS:"follow-up" OR TITLE_ABS:"case report")'),
 ("europe_pmc", '(TITLE_ABS:carfilzomib OR TITLE_ABS:daratumumab OR TITLE_ABS:anthracycline OR TITLE_ABS:trastuzumab) AND (TITLE_ABS:cardiomyopathy OR TITLE_ABS:"heart failure") AND (TITLE_ABS:LVEF OR TITLE_ABS:"ejection fraction")'),
 ("geo", "GSE59867[ACCN]"),
 ("geo", '("heart failure" OR cardiomyopathy OR "myocardial infarction") AND (longitudinal OR "time course" OR follow-up) AND "Homo sapiens"[Organism] AND gse[Entry Type]'),
]
DEADLINE=dt.datetime.fromisoformat('2026-12-01T05:59:00+00:00')
QUERIES=['heart failure improved ejection fraction longitudinal','heart failure serial LVEF case report','cardiomyopathy ejection fraction follow-up patient','carfilzomib cardiotoxicity serial echocardiography','LVAD longitudinal proteomics']
def now(): return dt.datetime.now(dt.timezone.utc)
def digest(b): return hashlib.sha256(b).hexdigest()
def url(base,**kw): return base+'?'+up.urlencode(kw)
def geo_url(q):
 return url('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',db='gds',term=q,retmode='json',retmax=100,tool='CardioChrono',email=os.environ.get('CDDE_EMAIL',''))
def tasks(profile="baseline"):
 if profile=="targeted":
  for source,q in TARGET_QUERIES:
   yield source,q,geo_url(q) if source=="geo" else url('https://www.ebi.ac.uk/europepmc/webservices/rest/search',query=q,format='json',pageSize=100)
  for accession in PRIDE_ACCESSIONS:
   yield "pride",accession,"https://www.ebi.ac.uk/pride/ws/archive/v2/projects/"+accession
  return
 if profile!="baseline": raise ValueError("unknown profile")
 for q in QUERIES:
  yield 'europe_pmc',q,url('https://www.ebi.ac.uk/europepmc/webservices/rest/search',query=q,format='json',pageSize=100)
  yield 'datacite',q,url('https://api.datacite.org/dois',query=q,**{'page[size]':100})
  yield 'zenodo',q,url('https://zenodo.org/api/records',q=q,size=25)
  yield 'geo',q,geo_url(q)
  yield 'trials',q,url('https://clinicaltrials.gov/api/v2/studies',**{'query.term':q,'pageSize':100,'format':'json'})
 for accession in PRIDE_ACCESSIONS:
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
   a=r.get('metadata',{}); yield r.get('doi') or str(r['id']),a.get('title'),a.get('publication_date'),json.dumps(a.get('license')) if a.get('license') else None,r.get('links',{}).get('html')
 elif source=='geo':
  for i in p.get('esearchresult',{}).get('idlist',[]): yield i,None,None,None,'https://www.ncbi.nlm.nih.gov/gds/?term='+i+'[UID]'
 elif source=='trials':
  for r in p.get('studies',[]):
   a=r.get('protocolSection',{}).get('identificationModule',{}); i=a.get('nctId'); yield i,a.get('briefTitle'),None,None,'https://clinicaltrials.gov/study/'+str(i)
 elif source=='pride':
  i=p.get('accession'); yield i,p.get('title'),p.get('publicationDate'),None,'https://www.ebi.ac.uk/pride/archive/projects/'+str(i)

def redact(text):
 if not isinstance(text,str): return text
 email=os.environ.get('CDDE_EMAIL','')
 if email:
  for token in {email,up.quote(email,safe=''),up.quote_plus(email)}:
   text=text.replace(token,'[REDACTED]')
 return text

def safe_url(value):
 parts=up.urlsplit(value)
 pairs=up.parse_qsl(parts.query,keep_blank_values=True)
 query=up.urlencode([(k,v) for k,v in pairs if k.lower() not in {'email','api_key','access_token','token'}])
 return redact(up.urlunsplit((parts.scheme,parts.netloc,parts.path,query,parts.fragment)))

def git_provenance():
 def git(*args):
  return subprocess.check_output(['git','-C',str(ROOT.parent),*args],stderr=subprocess.DEVNULL,text=True,timeout=5).strip()
 try: commit=git('rev-parse','HEAD')
 except (OSError,subprocess.SubprocessError): commit=None
 try: dirty=bool(git('status','--porcelain','--untracked-files=normal'))
 except (OSError,subprocess.SubprocessError): dirty=None
 return {'git_commit':commit,'git_worktree_dirty':dirty,'github_sha':os.environ.get('GITHUB_SHA'),'search_code_sha256':digest(pathlib.Path(__file__).read_bytes())}

def total_hits(source,p):
 if source=='europe_pmc': return p.get('hitCount')
 if source=='datacite': return p.get('meta',{}).get('total')
 if source=='zenodo':
  total=p.get('hits',{}).get('total'); return total.get('value') if isinstance(total,dict) else total
 if source=='geo': return p.get('esearchresult',{}).get('count')
 if source=='trials': return p.get('totalCount')
 return None

def sleep_bounded(seconds):
 remaining=(DEADLINE-now()).total_seconds()
 if remaining>0: time.sleep(min(seconds,remaining))

def run(out,profile='baseline'):
 if now()>=DEADLINE: print('Deadline reached; no requests'); return
 if not os.environ.get('CDDE_EMAIL','').strip(): raise SystemExit('CDDE_EMAIL is required for honest crawler identification')
 provenance=git_provenance()
 planned=list(tasks(profile))
 protocol_hash=digest(json.dumps([(a,b,safe_url(c)) for a,b,c in planned],separators=(',',':')).encode())
 if now()>=DEADLINE: print('Deadline reached; no requests'); return
 rid=now().strftime('%Y%m%dT%H%M%SZ')+'-'+uuid.uuid4().hex[:8]; folder=out/rid; folder.mkdir(parents=True); rows=[]; logs=[]
 for source,q,u in planned:
  if now()>=DEADLINE: break
  log={'source':source,'query':q,'url':safe_url(u),'retrieved_at':now().isoformat(),'status':'failed'}
  try:
   for attempt in range(3):
    try:
     if now()>=DEADLINE: raise RuntimeError('deadline reached before request')
     with ur.urlopen(ur.Request(u,headers={'User-Agent':'CardioChrono-CDDE/'+VERSION+' '+os.environ.get('CDDE_EMAIL',''),'Accept':'application/json'}),timeout=min(30,max(0.1,(DEADLINE-now()).total_seconds()))) as response:
      raw=response.read(10_000_001)
     if len(raw)>10_000_000: raise ValueError('response exceeds cap')
     break
    except ue.HTTPError as e:
     if e.code not in (429,500,502,503,504) or attempt==2: raise
     delay=e.headers.get('Retry-After',''); sleep_bounded(max(5*2**attempt,int(delay) if delay.isdigit() else 60))
    except (TimeoutError,ue.URLError):
     if attempt==2: raise
     sleep_bounded(5*2**attempt)
   p=json.loads(raw); h=digest(raw); log['sha256']=h
   if source=='geo' and ('error' in p or p.get('esearchresult',{}).get('ERROR') or p.get('esearchresult',{}).get('errorlist')): raise ValueError('GEO application error: '+str(p.get('error') or p.get('esearchresult',{}).get('ERROR') or p.get('esearchresult',{}).get('errorlist')))
   # Hash raw response, but do not retain unreviewed response bodies by default.
   found=list(normalize(source,p)); log.update(status='ok',returned=len(found),coverage='first_page_only',total_hits=total_hits(source,p))
   for i,title,date,license,link in found:
    if not i: continue
    rows.append(dict(candidate_id=digest((source+':'+str(i)).encode())[:24],source=source,identifier=i,title=title,source_date=date,license_reported=license,source_url=redact(link),query=q,retrieved_at=log['retrieved_at'],response_sha256=h,review_status='unreviewed',evidence_level='unknown'))
  except Exception as e: log['error']=redact(str(e))[:500]
  logs.append(log); sleep_bounded(2.1)
 fields=['candidate_id','source','identifier','title','source_date','license_reported','source_url','query','retrieved_at','response_sha256','review_status','evidence_level']
 with (folder/'candidates.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows({k:redact(v) for k,v in r.items()} for r in rows)
 (folder/'search_log.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in logs))
 (folder/'manifest.json').write_text(json.dumps({'run_id':rid,'version':VERSION,'deadline':DEADLINE.isoformat(),**provenance,'search_protocol_version':PROTOCOL_VERSION,'profile':profile,'search_config_sha256':protocol_hash,'planned_queries':len(planned),'executed_queries':len(logs),'files':{p.name:digest(p.read_bytes()) for p in folder.iterdir()},'candidate_rows':len(rows),'failed_queries':sum(x['status']!='ok' for x in logs)},indent=2))
 print(folder)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=ROOT/'runs');p.add_argument('--profile',choices=['baseline','targeted'],default='baseline');a=p.parse_args();run(a.out,a.profile)
