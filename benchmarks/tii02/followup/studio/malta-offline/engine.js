/* Offline demonstration only. No semantic, provider, source-authentication or authorization path. */
"use strict";
const E7 = (() => {
 const LIMIT=2*1024*1024, ROLES=['source_original','emitted_original','source_projection','emitted_projection'];
 const OBS=['counts','shots','seed_simulator','parameters','baseline_console','baseline_seconds','score'];
 const validID=x=>typeof x==='string' && /^[a-zA-Z0-9._-]{1,100}$/.test(x);
 const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
 const hex=x=>typeof x==='string'&&/^[a-f0-9]{64}$/.test(x);
 const has=(o,k)=>obj(o)&&Object.hasOwn(o,k)&&o[k]!==null;
 const number=x=>typeof x==='number'&&Number.isFinite(x);
 const bytes=s=>new TextEncoder().encode(s);
 async function digest(b){if(!globalThis.crypto?.subtle)throw Error('SHA-256 unavailable in this browser context; no checks performed');return Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',b)),x=>x.toString(16).padStart(2,'0')).join('')}
 function decode(s){if(typeof s!=='string'||s.length>LIMIT||! /^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$/.test(s))throw Error('invalid base64'); return Uint8Array.from(atob(s),x=>x.charCodeAt(0))}
 async function inspect(text, historical=false) {
  const b=bytes(text); if(b.length>LIMIT)throw Error('Fixture exceeds 2 MiB limit');
  let p;try{p=JSON.parse(text)}catch{throw Error('Malformed JSON')}
  if(!obj(p)||p.schema!=='e7q.demo.intake.v1'||!validID(p.engagement_id)||!Array.isArray(p.expected_case_ids)||!Array.isArray(p.cases)||p.expected_case_ids.length<1||p.expected_case_ids.length>12||p.cases.length>12||!p.expected_case_ids.every(validID))throw Error('Unsupported or invalid fixture envelope');
  let issues=[]; let expected=new Set(p.expected_case_ids);if(expected.size!==p.expected_case_ids.length)issues.push('DUPLICATE_EXPECTED_ID');
  let seen=new Set(), results=[];
  for(const [index,c] of p.cases.entries()){
   if(!obj(c)||!validID(c.id)) {issues.push('INVALID_CASE_ID:'+index);continue}
   let gaps=[],checks=[], codes=new Set(['AUTHORITY_BLOCKED','NO_FRESH_SEMANTIC_CHECK','NO_OBSERVATION_VERIFICATION']);
   let add=(code,detail)=>{codes.add(code);gaps.push({code,detail})};
   if(seen.has(c.id)) {add('INTEGRITY_MISMATCH','Duplicate case ID');issues.push('DUPLICATE_CASE:'+c.id)}seen.add(c.id);
   if(!expected.has(c.id)){add('INTEGRITY_MISMATCH','Unexpected case ID');issues.push('UNEXPECTED_CASE:'+c.id)}
   const arts=Array.isArray(c.artifacts)?c.artifacts:[], used=new Set();
   if(arts.length>4)add('INTEGRITY_MISMATCH','Unexpected artifact count');
   for(const a of arts.slice(0,8)){
    if(!obj(a)||!ROLES.includes(a.role)){add('INTEGRITY_MISMATCH','Unexpected artifact role');continue}
    if(used.has(a.role)){add('INTEGRITY_MISMATCH','Duplicate role '+a.role);continue}used.add(a.role);
    let status='MISMATCH', actual=null, size=null, reason=null;
    try{const data=decode(a.b64);size=data.length;actual=await digest(data);let correctFormat=a.role.endsWith('projection')?a.format==='OpenQASM 2'&&a.edition==='2.0':a.format==='QPY'&&typeof a.edition==='string'&&a.edition.length>0;
     if(hex(a.sha256)&&actual===a.sha256&&size===a.size_bytes&&correctFormat&&size>0)status='MATCH';else reason='Digest, size or declared format/edition mismatch';
    }catch(e){reason=String(e.message)}
    checks.push({role:a.role,status,expected:hex(a.sha256)?a.sha256:null,actual,size_bytes:size,reason});
    if(status!=='MATCH')add('INTEGRITY_MISMATCH',a.role+': '+reason);
   }
   for(const role of ROLES)if(!used.has(role))add('INCOMPLETE','Missing '+role);
   const domain=c.domain;
   const ds=['source_qubits','emitted_qubits','source_ops','emitted_ops'];
   const declared=ds.every(k=>has(domain,k)&&Number.isSafeInteger(domain[k])&&domain[k]>=0);
   let domainStatus='UNVERIFIED';
   if(historical&&domain?.recorded_outside===true){domainStatus='RECORDED_OUT_OF_DOMAIN';add('UNSUPPORTED','Historical out-of-domain block')}
   else if(declared&&(domain.source_qubits<1||domain.emitted_qubits<1||domain.source_qubits>4||domain.emitted_qubits>4||domain.source_ops>2048||domain.emitted_ops>2048)){domainStatus='DECLARED_OUT_OF_DOMAIN';add('UNSUPPORTED','Declared domain exceeds first-slice bounds')}
   else {add('INCOMPLETE',declared?'Declared domain not independently parsed':'Missing or invalid domain counts; domain unverified')}
   if(!obj(c.transform))add('INCOMPLETE','Missing transform metadata');
   if(!obj(c.mapping))add('INCOMPLETE','Missing logical/terminal mapping');
   let sem='NOT_ASSESSED';
   if(obj(c.semantic)){
    const vals=['oracle','direct','wrapped'].map(k=>c.semantic[k]);
    if(vals.every(x=>x==='PASS'))sem='RECORDED_PRESERVED';
    else if(vals.every(x=>x==='FAIL'))sem='RECORDED_REFUTED';
    else sem='RECORDED_UNDETERMINED';
    if(c.semantic.raw_available!==true||!c.semantic.criterion)add('INCOMPLETE','Raw semantic evidence or criterion not retained in projection');
    if(sem==='RECORDED_UNDETERMINED')add('INCOMPLETE','Nonconcordant, blocked or missing checker decisions');
   }else add('INCOMPLETE','Missing semantic metadata');
   const missing=OBS.filter(k=>!has(c.observation,k));
   for(const k of missing)add('INCOMPLETE','Missing observation.'+k);
   let obs=missing.length?'INCOMPLETE':'RECORDED_UNVERIFIED';
   if(!missing.length){
    const o=c.observation;
    const goodCounts=obj(o.counts)&&Object.keys(o.counts).length>0&&Object.entries(o.counts).every(([k,v])=>/^[01 ]{1,100}$/.test(k)&&Number.isSafeInteger(v)&&v>=0);
    if(!goodCounts||!Number.isSafeInteger(o.shots)||o.shots<=0||Object.values(o.counts||{}).reduce((a,v)=>a+v,0)!==o.shots||!Number.isSafeInteger(o.seed_simulator)||!number(o.score)||o.score<0||o.score>1||typeof o.baseline_console!=='string'||!number(o.baseline_seconds)||o.baseline_seconds<0){obs='INCONSISTENT';add('OBSERVATION_INCONSISTENT','Counts/shots, seed, score or baseline metadata inconsistent')}
   }
   results.push({id:c.id,integrity:codes.has('INTEGRITY_MISMATCH')?'MISMATCH':checks.length===4&&checks.every(x=>x.status==='MATCH')?'AVAILABLE_BYTES_MATCH':'INCOMPLETE',domain:domainStatus,recorded_semantics:sem,observation:obs,provider:'NOT_ASSESSED',authority:'BLOCKED',new_claim:'WITHHELD',historical_disposition:historical?c.recorded?.disposition??null:null,historical_row_sha256:historical?c.recorded?.row_sha256??null:null,recorded_score:historical?c.recorded?.score??null:null,checks,gaps,reason_codes:[...codes]})
  }
  for(const id of expected)if(!seen.has(id))issues.push('MISSING_CASE:'+id);
  const flat=results.flatMap(r=>r.checks);
  return {schema:'e7q.demo.report.v1',input_sha256:await digest(b),input_size:b.length,source:historical?p.source:null,mode:historical?'BUILT_IN_PUBLIC_HISTORICAL_PROJECTION':'UNTRUSTED_DEMO_INPUT',engagement_id:p.engagement_id,expected_count:p.expected_case_ids.length,actual_count:p.cases.length,inventory_issues:issues,summary:{rows:results.length,matched:flat.filter(x=>x.status==='MATCH').length,mismatched:flat.filter(x=>x.status==='MISMATCH').length,observation_gaps:results.filter(x=>x.observation==='INCOMPLETE').length,observation_inconsistent:results.filter(x=>x.observation==='INCONSISTENT').length,domain_unverified:results.filter(x=>x.domain==='UNVERIFIED').length,domain_outside:results.filter(x=>x.domain.endsWith('OUT_OF_DOMAIN')).length,historical_admitted:results.filter(x=>x.historical_disposition==='ADMITTED').length,historical_withheld:results.filter(x=>x.historical_disposition==='WITHHELD').length,new_authorizations:0},cases:results,limits:['Projection of public records or untrusted demo input; not full dossier','Package-supplied digest matches are not source authentication','No independent parsing, operation counting, semantic or metric replay','No provider calls or reliance authorization; production blocked','No customer or confidential data permitted']}
 }
 return {inspect,digest,bytes,LIMIT};
})();
if(typeof module!=='undefined')module.exports=E7;
