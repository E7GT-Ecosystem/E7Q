'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),os=require('node:os'),path=require('node:path');
const {checkInputs,args,isExe,receipt,PINS,names}=require('./browser_qa_runner.cjs');
const root=path.resolve(process.argv[2]||'../e7q-malta-pilot');
assert(checkInputs(root).every(x=>x.match));console.log('PASS pinned original artifact bytes');
let tmp=fs.mkdtempSync(path.join(os.tmpdir(),'e7q-preflight-'));
try{for(const n of Object.keys(PINS))fs.copyFileSync(path.join(root,n),path.join(tmp,n));fs.appendFileSync(path.join(tmp,'historical.json'),'\n');assert(!checkInputs(tmp).find(x=>x.name==='historical.json').match);console.log('PASS altered fixture rejected');fs.unlinkSync(path.join(tmp,'test_browser.js'));assert(!checkInputs(tmp).find(x=>x.name==='test_browser.js').match);console.log('PASS missing baseline harness rejected');assert(!isExe(path.join(tmp,'missing')));console.log('PASS missing executable detected');assert.throws(()=>args(['--root',root]),/--out/);console.log('PASS missing output rejected');assert.throws(()=>args(['--root',root,'--out',tmp,'--unknown']),/unknown/);console.log('PASS unknown option rejected');const r=receipt();assert.equal(r.status,'BLOCKED_UNVERIFIED');assert.equal(r.controls.length,17);assert(r.controls.every(c=>c.status==='NOT_RUN'));assert.equal(r.new_claim_authorizations,null);console.log('PASS default receipt is blocked, no invented result');}finally{fs.rmSync(tmp,{recursive:true,force:true});}
console.log('TOTAL 7 PASS (preflight controls only; no browser).');
