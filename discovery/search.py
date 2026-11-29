"""Metadata-only discovery; Python 3.11+, standard library. No patient downloads."""
import argparse,csv,datetime as dt,hashlib,json,os,pathlib,re,subprocess,time,urllib.parse as up,urllib.request as ur,urllib.error as ue,uuid
ROOT=pathlib.Path(__file__).resolve().parent
VERSION="0.1.2"
PROTOCOL_VERSION="cdde-search-1.2"
GEO_EXACT_ACCESSION="GSE59867"
GEO_EXACT_QUERY=GEO_EXACT_ACCESSION+"[ACCN] AND gse[Entry Type]"
PRIDE_ACCESSIONS=["PXD060431","PXD018678","PXD045677","PXD068395","PXD068397","PXD068672"]
TARGET_QUERIES=[
 ("europe_pmc", '(TITLE_ABS:"heart failure" OR TITLE_ABS:cardiomyopathy) AND (TITLE_ABS:"ejection fraction" OR TITLE_ABS:LVEF) AND (TITLE_ABS:"case report" OR TITLE_ABS:"follow-up" OR TITLE_ABS:recovery)'),
 ("europe_pmc", '(TITLE_ABS:"heart failure" OR TITLE_ABS:cardiomyopathy) AND (TITLE_ABS:BNP OR TITLE_ABS:"NT-proBNP" OR TITLE_ABS:troponin) AND (TITLE_ABS:serial OR TITLE_ABS:"follow-up" OR TITLE_ABS:"case report")'),
 ("europe_pmc", '(TITLE_ABS:carfilzomib OR TITLE_ABS:daratumumab OR TITLE_ABS:anthracycline OR TITLE_ABS:trastuzumab) AND (TITLE_ABS:cardiomyopathy OR TITLE_ABS:"heart failure") AND (TITLE_ABS:LVEF OR TITLE_ABS:"ejection fraction")'),
 ("geo", GEO_EXACT_QUERY),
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

def zenodo_url(record):
 # Prefer a version-specific record landing page, not a download or concept DOI.
 links=record.get('links') or {}
 for key in ('html','self_html'):
  value=links.get(key)
  if isinstance(value,str):
   parts=up.urlsplit(value)
   if parts.scheme=='https' and parts.hostname=='zenodo.org' and re.fullmatch(r'/records?/[0-9]+/?',parts.path):
    return up.urlunsplit((parts.scheme,parts.netloc,parts.path,'',''))
 doi=record.get('doi') or (record.get('metadata') or {}).get('doi')
 if isinstance(doi,str) and re.fullmatch(r'10\.\d{4,9}/\S+',doi): return 'https://doi.org/'+up.quote(doi,safe='/')
 rid=str(record.get('id',''))
 if rid.isdigit(): return 'https://zenodo.org/records/'+rid
 return None

def geo_summary_url(ids):
 return url('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi',db='gds',id=','.join(ids),retmode='json',version='2.0',tool='CardioChrono',email=os.environ.get('CDDE_EMAIL',''))

def geo_ids(payload):
 result=payload.get('esearchresult')
 if not isinstance(result,dict) or payload.get('error') or result.get('ERROR') or result.get('errorlist'):
  raise ValueError('GEO ESearch application error or invalid response')
 ids=result.get('idlist')
 if not isinstance(ids,list) or any(not isinstance(i,str) or not i.isdigit() for i in ids):
  raise ValueError('Invalid GEO ESearch UID list')
 if 'count' not in result or int(result['count'])<len(ids): raise ValueError('Invalid GEO ESearch count')
 return list(dict.fromkeys(ids))

def resolve_geo(ids,payload,exact=None):
 result=payload.get('result')
 if not isinstance(result,dict) or payload.get('error') or result.get('error'):
  raise ValueError('GEO ESummary application error or invalid response')
 rows=[]; decisions=[]
 for uid in ids:
  record=result.get(uid)
  if not isinstance(record,dict) or record.get('error'):
   decisions.append({'uid':uid,'decision':'unresolved_summary'}); continue
  accession=str(record.get('accession') or '').strip().upper()
  title=str(record.get('title') or '').strip()
  match=re.fullmatch(r'(GSE|GDS|GPL|GSM)[0-9]+',accession)
  kind=match.group(1) if match else None
  decision={'uid':uid,'accession':accession or None,'record_type':kind,'organism':record.get('taxon')}
  if not kind: decision['decision']='unresolved_accession'
  elif kind!='GSE': decision['decision']='non_series'
  elif exact and accession!=exact: decision['decision']='not_requested_accession'
  elif not title: decision['decision']='missing_title'
  else:
   decision['decision']='accepted_series'
   # pdat is provider-reported metadata; not clinical or public assertion availability.
   rows.append((accession,title,record.get('pdat'),None,'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc='+accession))
  decisions.append(decision)
 return rows,decisions

def normalize(source,p):
 if source=='europe_pmc':
  for r in p.get('resultList',{}).get('result',[]):
   yield r.get('doi') or r.get('pmid') or r.get('id'),r.get('title'),r.get('firstPublicationDate'),None,'https://europepmc.org/article/'+str(r.get('source','MED'))+'/'+str(r.get('id',''))
 elif source=='datacite':
  for r in p.get('data',[]):
   a=r['attributes']; yield r['id'],next((x.get('title') for x in a.get('titles',[])),None),a.get('published'),'; '.join(str(x.get('rightsUri') or x.get('rights') or '') for x in a.get('rightsList',[])),a.get('url')
 elif source=='zenodo':
  for r in p.get('hits',{}).get('hits',[]):
   a=r.get('metadata',{}); yield r.get('doi') or a.get('doi') or str(r['id']),a.get('title'),a.get('publication_date'),json.dumps(a.get('license')) if a.get('license') else None,zenodo_url(r)
 elif source=='geo':
  raise ValueError('GEO requires ESummary accession resolution')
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

def request_json(u,log,stage):
 # Log each actual request attempt, including retries. Never persist contact email.
 for attempt in range(3):
  if now()>=DEADLINE: raise RuntimeError('deadline reached before request')
  reqlog={'stage':stage,'attempt':attempt+1,'url':safe_url(u),'retrieved_at':now().isoformat(),'status':'failed'}
  log.setdefault('requests',[]).append(reqlog)
  try:
   with ur.urlopen(ur.Request(u,headers={'User-Agent':'CardioChrono-CDDE/'+VERSION+' '+os.environ.get('CDDE_EMAIL',''),'Accept':'application/json'}),timeout=min(30,max(0.1,(DEADLINE-now()).total_seconds()))) as response:
    raw=response.read(10_000_001)
   if len(raw)>10_000_000: raise ValueError('response exceeds cap')
   h=digest(raw); reqlog['sha256']=h
   payload=json.loads(raw)
   reqlog['status']='ok'
   return payload,h,reqlog['retrieved_at']
  except (ue.HTTPError,TimeoutError,ue.URLError) as e:
   reqlog['error']=redact(str(e))[:500]
   if attempt==2 or isinstance(e,ue.HTTPError) and e.code not in (429,500,502,503,504): raise
   delay=e.headers.get('Retry-After','') if isinstance(e,ue.HTTPError) and e.headers else ''
   sleep_bounded(max(5*2**attempt,int(delay) if delay.isdigit() else (60 if isinstance(e,ue.HTTPError) else 0)))
  except Exception as e:
   reqlog['error']=redact(str(e))[:500]; raise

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
   p,h,retrieved=request_json(u,log,'esearch' if source=='geo' else 'search')
   log['sha256']=h
   log['total_hits']=total_hits(source,p)
   log['coverage']='first_page_only'
   if source=='geo':
    ids=geo_ids(p); log['retrieved_uids']=len(ids)
    exact=GEO_EXACT_ACCESSION if q==GEO_EXACT_QUERY else None
    if ids:
     sleep_bounded(2.1)
     summary,h,retrieved=request_json(geo_summary_url(ids),log,'esummary')
     log['geo_summary_sha256']=h
     found,decisions=resolve_geo(ids,summary,exact)
    else: found,decisions=[],[]
    log['geo_resolution']=[{k:redact(v) for k,v in d.items()} for d in decisions]
    log['returned']=len(found)
    if any(d['decision'] in {'unresolved_summary','unresolved_accession','missing_title'} for d in decisions):
     # Keep valid candidates, but explicitly flag incomplete metadata resolution.
     log['resolution_incomplete']=True
    if exact and not any(r[0]==exact for r in found): raise ValueError('Exact GEO accession not resolved in retrieved page: '+exact)
   else:
    found=list(normalize(source,p)); log['returned']=len(found)
   log['status']='ok' if not log.get('resolution_incomplete') else 'partial'
   for i,title,date,license,link in found:
    if not i: continue
    rows.append(dict(candidate_id=digest((source+':'+str(i)).encode())[:24],source=source,identifier=i,title=title,source_date=date,license_reported=license,source_url=redact(link),query=q,retrieved_at=retrieved,response_sha256=h,review_status='unreviewed',evidence_level='unknown'))
  except Exception as e: log['status']='failed'; log['error']=redact(str(e))[:500]
  logs.append(log); sleep_bounded(2.1)
 fields=['candidate_id','source','identifier','title','source_date','license_reported','source_url','query','retrieved_at','response_sha256','review_status','evidence_level']
 with (folder/'candidates.csv').open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows({k:redact(v) for k,v in r.items()} for r in rows)
 (folder/'search_log.jsonl').write_text(''.join(json.dumps(x)+'\n' for x in logs))
 (folder/'manifest.json').write_text(json.dumps({'run_id':rid,'version':VERSION,'deadline':DEADLINE.isoformat(),**provenance,'search_protocol_version':PROTOCOL_VERSION,'profile':profile,'search_config_sha256':protocol_hash,'planned_queries':len(planned),'executed_queries':len(logs),'http_attempts':sum(len(x.get('requests',[])) for x in logs),'files':{p.name:digest(p.read_bytes()) for p in folder.iterdir()},'candidate_rows':len(rows),'failed_queries':sum(x['status']!='ok' for x in logs)},indent=2))
 print(folder)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,default=ROOT/'runs');p.add_argument('--profile',choices=['baseline','targeted'],default='baseline');a=p.parse_args();run(a.out,a.profile)
