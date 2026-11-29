import survey from './survey.mjs';
import page from './page.mjs';
const questions=survey.pages.flatMap(p=>p.questions);
const allowed={specialty:['Cardiology / heart failure','Cardio-oncology','Electrophysiology','Internal medicine','Other clinician / clinical researcher','Prefer not to specify'],experience:['In training','0–5','6–10','11–20','21+','Prefer not to specify'],independence:['No prior involvement or known conflict','Previously saw draft / helped develop project','Other potential conflict','Prefer to discuss privately']};
const security={'Cache-Control':'no-store','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer','X-Frame-Options':'DENY','Content-Security-Policy':"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'self'",'X-Robots-Tag':'noindex, nofollow'};
const json=(obj,status=200)=>new Response(JSON.stringify(obj),{status,headers:{...security,'Content-Type':'application/json; charset=utf-8'}});
const reject=(message,status=400)=>json({ok:false,message},status);
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const exact=(x,keys)=>obj(x)&&Object.keys(x).length===keys.length&&keys.every(k=>Object.hasOwn(x,k));
const safeText=(s,min,max)=>typeof s==='string'&&s.trim().length>=min&&s.length<=max&&!/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/.test(s);
const envReady=e=>e.COLLECTION_ENABLED==='true'&&typeof e.GITHUB_TOKEN==='string'&&e.GITHUB_TOKEN.length>10&&typeof e.INVITE_CODE==='string'&&e.INVITE_CODE.length>=16&&/^[\w.-]+\/[\w.-]+$/.test(e.DATA_REPO||'')&&safeText(e.REVIEW_CONTACT,5,250)&&safeText(e.RETENTION_NOTICE,10,600)&&!/(replace|placeholder|tbd)/i.test(e.REVIEW_CONTACT+' '+e.RETENTION_NOTICE);
const bytes=s=>new TextEncoder().encode(s);
async function sha(s){return [...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes(s)))].map(x=>x.toString(16).padStart(2,'0')).join('')}
async function equalSecret(a,b){const [x,y]=await Promise.all([sha(a),sha(b)]);let diff=0;for(let i=0;i<x.length;i++)diff|=x.charCodeAt(i)^y.charCodeAt(i);return diff===0}
const b64=s=>{let binary='';for(const b of bytes(s))binary+=String.fromCharCode(b);return btoa(binary)};
const from64=s=>new TextDecoder().decode(Uint8Array.from(atob(s.replace(/\s/g,'')),c=>c.charCodeAt(0)));
async function readBounded(req){const max=24000;if(Number(req.headers.get('content-length')||0)>max)throw Error('too large');if(!req.body)throw Error('missing');const reader=req.body.getReader();let n=0,chunks=[];while(true){const {done,value}=await reader.read();if(done)break;n+=value.byteLength;if(n>max){await reader.cancel();throw Error('too large')}chunks.push(value)}const all=new Uint8Array(n);let pos=0;for(const c of chunks){all.set(c,pos);pos+=c.length}return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(all))}
function validate(p){if(!exact(p,['surveyVersion','requestId','profile','answers','comments','consent','inviteCode'])||p.surveyVersion!==survey.version||!/^([0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$/.test(p.requestId||'')||p.consent!==true||!safeText(p.inviteCode,1,128))return null;
 const v=p.profile;if(!exact(v,['name','email','specialty','experience','independence'])||!safeText(v.name,2,120)||!safeText(v.email,3,254)||!/^\S+@[^\s@]+\.[^\s@]+$/.test(v.email.trim())||Object.keys(allowed).some(k=>!allowed[k].includes(v[k])))return null;
 if(!exact(p.answers,questions.map(q=>q.id))||!obj(p.comments)||Object.keys(p.comments).length>questions.length)return null;
 const answers={},comments={};for(const q of questions){if(!q.options.some(o=>o.id===p.answers[q.id]))return null;answers[q.id]=p.answers[q.id];if(Object.hasOwn(p.comments,q.id)){if(!safeText(p.comments[q.id],0,500))return null;if(p.comments[q.id].trim())comments[q.id]=p.comments[q.id].trim()}}
 if(Object.keys(p.comments).some(k=>!questions.some(q=>q.id===k)))return null;
 return {schema_version:'1.0',survey_id:survey.id,survey_version:survey.version,submission_id:p.requestId,reviewer:{name:v.name.trim(),email:v.email.trim(),specialty:v.specialty,experience:v.experience,independence:v.independence},consent:true,answers,comments,review_status:'submitted_pending_adjudication'};
}
export async function handle(request,env,fetcher=fetch){const url=new URL(request.url);if(request.method==='GET'&&url.pathname==='/')return new Response(page,{headers:{...security,'Content-Type':'text/html; charset=utf-8'}});
 if(request.method==='GET'&&url.pathname==='/survey.json')return json({survey,config:{enabled:envReady(env),contact:env.REVIEW_CONTACT||'Not configured',retention:env.RETENTION_NOTICE||'Retention not configured; preview only.'}});
 if(request.method!=='POST'||url.pathname!=='/api/submit')return reject('Not found.',404);
 if(!envReady(env))return reject('Collection is not enabled. Contact the study team.',503);
 if(request.headers.get('origin')!==url.origin||!/^application\/json(?:\s*;.*)?$/i.test(request.headers.get('content-type')||''))return reject('Invalid submission origin or format.',403);
 let p;try{p=await readBounded(request)}catch{return reject('Invalid or oversized submission.',400)}
 const data=validate(p);if(!data)return reject('Check required fields, questionnaire version and selected answers.',400);
 if(!await equalSecret(p.inviteCode,env.INVITE_CODE))return reject('Invitation code is not valid.',403);
 const base='https://api.github.com/repos/'+env.DATA_REPO;const headers={'Accept':'application/vnd.github+json','Authorization':'Bearer '+env.GITHUB_TOKEN,'X-GitHub-Api-Version':'2022-11-28','User-Agent':'CardioChrono-Clinician-Review'};
 try{const repository=await fetcher(base,{headers});if(!repository.ok)return reject('Storage unavailable; contact the study team.',503);const repo=await repository.json();if(repo.private!==true||repo.visibility!=='private'||repo.default_branch!=='main')return reject('Storage configuration not approved.',503);
 data.questionnaire_sha256=await sha(JSON.stringify(survey));const fingerprint=await sha(JSON.stringify(data));const record={...data,received_at_utc:new Date().toISOString(),payload_sha256:fingerprint};const path=base+'/contents/responses/'+data.submission_id+'.json';
 const saved=await fetcher(path,{method:'PUT',headers:{...headers,'Content-Type':'application/json'},body:JSON.stringify({message:'Record clinician review '+data.submission_id,branch:'main',content:b64(JSON.stringify(record,null,2)+'\n')})});
 if(saved.status===201)return json({ok:true,receipt:data.submission_id},201);
 if(saved.status===409||saved.status===422){const old=await fetcher(path+'?ref=main',{headers});if(old.ok){const prior=JSON.parse(from64((await old.json()).content));if(prior.payload_sha256===fingerprint)return json({ok:true,receipt:data.submission_id});return reject('This receipt is already associated with different answers. Contact the team before submitting again.',409)}}
 return reject('Storage did not confirm receipt. Retry with the same answers.',503);
 }catch{return reject('Storage did not confirm receipt. Retry with the same answers.',503)}
}
export default {fetch(request,env){return handle(request,env)}};
