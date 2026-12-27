// SPDX-License-Identifier: Apache-2.0
// DOM-stub/JS smoke only, NOT full rendering or browser QA.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import {webcrypto,createHash} from 'node:crypto';
const file=new URL('./index.html',import.meta.url);
const html=fs.readFileSync(file,'utf8');
const data=html.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const script=html.match(/<script>\n([\s\S]*?)<\/script>/)[1];
class E {
 constructor(tag='div'){this.tag=tag;this.children=[];this.attrs={};this.style={};this.dataset={};this.events={};this._text=''}
 set textContent(s){this._text=String(s);this.children=[]}
 get textContent(){return this._text+this.children.map(x=>x.textContent).join(' ')}
 append(...v){this.children.push(...v)}
 replaceChildren(...v){this.children=v;this._text=''}
 setAttribute(k,v){this.attrs[k]=String(v)}
 addEventListener(k,v){this.events[k]=v}
 remove(){}
 focus(){}
 click(){return this.events.click?.()??this.onclick?.()}
}
const ids=Object.fromEntries(['data','cases','caseTitle','caseCaption','caseSummary','metrics','integrity','content','verify','download','checksum','casePosition','prevCase','nextCase','decisionFlow'].map(k=>[k,new E()]));
ids.data.textContent=data;
const tabs=['overview','evidence','checkers','limits','pilot'].map(x=>{const e=new E('button');e.dataset.tab=x;return e});
let saved;
const document={getElementById:k=>ids[k],createElement:k=>new E(k),querySelectorAll:()=>tabs,body:new E('body')};
const context=vm.createContext({document,crypto:webcrypto,TextEncoder,Uint8Array,atob,Blob,URL:{createObjectURL:b=>{saved=b;return 'blob:demo'},revokeObjectURL:()=>{}},setTimeout:f=>f(),console});
vm.runInContext(script,context);
const cases=JSON.parse(data).cases;
const hash=x=>createHash('sha256').update(x).digest('hex');
function find(n,tag){return [...(n.tag===tag?[n]:[]),...n.children.flatMap(x=>find(x,tag))]}
for(const [i,c] of cases.entries()){
 ids.cases.children[i].click();
 assert.equal(ids.caseTitle.textContent,c.title);
 assert.equal(ids.casePosition.textContent,"Case "+(i+1)+" of 3");
 assert.equal(ids.prevCase.disabled,i===0);assert.equal(ids.nextCase.disabled,i===2);
 assert(ids.decisionFlow.textContent.includes(i===0?"ADMITTED":"WITHHELD"));
 assert(ids.metrics.textContent.includes(i===0?'ADMITTED':'WITHHELD'));
 await ids.verify.click();
 assert(ids.integrity.textContent.includes(i<2?'5/5 present byte commitments match':'1/1 present byte commitments match'));
 if(i===2)assert(ids.integrity.textContent.includes('circuit bytes missing'));
 ids.download.click();assert.equal(await saved.text(),c.packet);assert.equal(hash(c.packet),c.packet_sha256);
 ids.checksum.click();assert.equal(await saved.text(),c.packet_sha256+"  e7q-"+c.id+"-historical.json\n");
 tabs[1].click();assert(ids.content.textContent.includes('Original QPY circuit commitments'));
 tabs[2].click();
 if(i<2){
  const s=find(ids.content,'button').find(x=>x.textContent==='Structured receipt');s.click();
  const pre=find(ids.content,'pre').at(-1);assert.deepEqual(JSON.parse(pre.textContent),JSON.parse(c.packet).row.C.raw);
  find(ids.content,'button').find(x=>x.textContent==='Ordinary field log').click();
  const items=JSON.parse(find(ids.content,'pre').at(-1).textContent),reconstructed={};
  for(const a of items){let o=reconstructed;for(const k of a.field_path.slice(0,-1))o=o[k]??={};o[a.field_path.at(-1)]=a.value}
  assert.deepEqual(reconstructed,JSON.parse(c.packet).row.C.raw);
 }
 tabs[3].click();assert(ids.content.textContent.includes('Production')||ids.content.textContent.includes('production'));
 tabs[4].click();assert(ids.content.textContent.includes('Blocked'));
 tabs[0].click();
}
ids.prevCase.click();assert.equal(ids.caseTitle.textContent,cases[1].title);ids.nextCase.click();assert.equal(ids.caseTitle.textContent,cases[2].title);
console.log('PASS: 3 case selections, browser-API digest computations, byte-identical download payloads, 2 complete receipt parity checks, all 5 views (DOM stub; not browser layout).');
