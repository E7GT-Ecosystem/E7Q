/* DOM stub, not a browser. Executes generated HTML inline JS and export code. */
const vm=require('vm'),fs=require('fs'),path=require('path'),assert=require('node:assert/strict');
const root=__dirname, html=fs.readFileSync(path.join(root,'E7Q_Offline_Intake_Studio.html'),'utf8');
const parts=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)].map(m=>m[1]);assert.equal(parts.length,3);
class Element{constructor(tag){this.tagName=tag;this.children=[];this.textContent='';this.value='0';this.disabled=false;this.files=[]}append(...args){this.children.push(...args)}replaceChildren(...args){this.children=args}click(){}remove(){}}
const nodes=new Map();const get=id=>{if(!nodes.has(id))nodes.set(id,new Element(id));return nodes.get(id)};get('historical-data').textContent=parts[0];
let ctx=vm.createContext({document:{getElementById:get,createElement:t=>new Element(t),body:new Element('body')},crypto:globalThis.crypto,TextEncoder,TextDecoder,atob,btoa,Blob,URL,setTimeout,console});vm.runInContext(parts[1],ctx);vm.runInContext(parts[2],ctx);
(async()=>{await vm.runInContext('run(historicalText,true)',ctx);let r=JSON.parse(vm.runInContext('JSON.stringify(current)',ctx));assert.equal(r.summary.matched,44);assert.equal(r.summary.new_authorizations,0);
const e=vm.runInContext('reportHTML(current,false)',ctx),t=vm.runInContext('reportHTML(current,true)',ctx);
assert(e.includes('New publication authorizations: 0')&&e.includes('44 matching'));assert(t.includes('source_original')&&t.includes('Missing observation.shots'));assert(!e.includes('<script')&&!t.includes('<script'));
assert.equal(r.input_sha256,require('crypto').createHash('sha256').update(fs.readFileSync(path.join(root,'historical.json'))).digest('hex'));
const dir=path.join(root,'sample_exports');fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,'E7Q_executive_report.html'),e);fs.writeFileSync(path.join(dir,'E7Q_technical_report.html'),t);fs.writeFileSync(path.join(dir,'E7Q_technical_report.json'),JSON.stringify(r,null,2)+'\n');
let escaped=vm.runInContext("e('<img src=x onerror=alert(1)>')",ctx);assert(escaped.startsWith('&lt;img'));
let fixture=JSON.parse(parts[0]);fixture.cases[0].artifacts[0].b64='AAAA';ctx.changed=JSON.stringify(fixture);await vm.runInContext('run(changed,false)',ctx);assert.equal(vm.runInContext('current.summary.mismatched',ctx),1);assert.equal(vm.runInContext('current.summary.historical_admitted',ctx),0);assert.equal(vm.runInContext('current.summary.new_authorizations',ctx),0);
await vm.runInContext("run('{',false)",ctx);assert.equal(vm.runInContext('current',ctx),null);assert(get('exec').disabled);
console.log('PASS report generation: executive HTML, technical HTML, technical JSON; actual generated JS in DOM stub; source hash match, escaping, corruption and stale-report reset. Not browser download/layout QA.');
})().catch(e=>{console.error(e);process.exit(1)});
