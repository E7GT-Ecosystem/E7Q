/*
 * E7Q Studio browser QA operator runner v0.2 (issue #110 candidate pins).
 * Additive to frozen candidate 48d190b8...; no quantum job, no data upload.
 * Run on an approved local host, not a remote browser session. Only public fixtures.
 */
'use strict';
const fs=require('node:fs'), path=require('node:path'), os=require('node:os'), crypto=require('node:crypto'), assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const PIN='48d190b86285b1a65e32e15453621f468ef9d1bc';
const PINS={
 'E7Q_Offline_Intake_Studio.html':'3e82a69f2bc9185145598ea66a724d173de3d5b1cb58f0c2dcb96b399569a6d5',
 'historical.json':'ddbb327cbffc09be3791a0ef66b85dba067c610a710569f50d5ca335e832ceb0',
 'test_browser.js':'1427b1399a54c835cbdf2e50e9f25ea16af92f2d4f5cdcb0ee81bb9be876b9c3'
};
const names=[
 'historical 12/44/10/0','desktop no overflow','viewport 320','viewport 390','viewport 768',
 'executive HTML download','technical HTML download','technical JSON download','blocked case details',
 'altered byte mismatch','missing shots','out of domain','untrusted import no authority',
 'malformed input reset','clear reset','keyboard focus and status','no HTTP requests or page errors'
];
const usage='node browser_qa_runner.cjs --root <extracted-original-package> --out <new-directory> [--browser <approved Chromium executable>] [--preflight-only]';
function args(argv){const a={};for(let i=0;i<argv.length;i++){let k=argv[i];if(k==='--preflight-only'){if(a.preflight)throw Error('duplicate option');a.preflight=true;}else if(['--root','--out','--browser'].includes(k)){let v=argv[++i];if(!v||v.startsWith('--')||a[k])throw Error('missing or duplicate '+k);a[k]=path.resolve(v);}else throw Error('unknown option '+k);}if(!a['--root']||!a['--out'])throw Error(usage);return a;}
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function checkInputs(root){return Object.entries(PINS).map(([name,expected])=>{try {const data=fs.readFileSync(path.join(root,name)),actual=hash(data);return {name,expected,actual,bytes:data.length,match:actual===expected};}catch(e){return{name,expected,match:false,error:e.code||String(e)}};});}
function isExe(p){try{let s=fs.statSync(p);if(!s.isFile())return false;fs.accessSync(p,fs.constants.X_OK);return true;}catch{return false;}}
function receipt(){return {schema:'e7q-browser-qa-receipt/v0.2',artifact_source_commit:PIN,scope:'public demo file UI only; not quantum semantics, independent human utility or OS-level network isolation',started_utc:new Date().toISOString(),node:process.version,platform:process.platform,arch:process.arch,os_release:os.release(),input_checks:[],runner_sha256:hash(fs.readFileSync(__filename)),playwright_version:null,browser_version:null,offline_context:true,os_network_isolation:'operator must separately establish; not measured by runner',chromium_sandbox_requested:true,status:'BLOCKED_UNVERIFIED',controls:names.map(name=>({name,status:'NOT_RUN'})),observed_http_requests:[],page_errors:[],downloads:[],screenshots:[],new_claim_authorizations:null};}
async function run(a){
 const root=a['--root'], out=a['--out']; if(out===root||out.startsWith(root+path.sep))throw Error('receipt directory must be outside frozen artifact root');
 // Never modify existing results or frozen files.
 fs.mkdirSync(out,{recursive:false}); const r=receipt();let browser,context,phase='preflight';
 const finish=()=>{r.finished_utc=new Date().toISOString();r.total_pass=r.controls.filter(x=>x.status==='PASS').length;r.total_fail=r.controls.filter(x=>x.status==='FAIL').length;r.total_not_run=r.controls.filter(x=>x.status==='NOT_RUN').length;fs.writeFileSync(path.join(out,'browser_qa_receipt.json'),JSON.stringify(r,null,2)+'\n',{flag:'wx'});console.log(JSON.stringify({status:r.status,pass:r.total_pass,fail:r.total_fail,not_run:r.total_not_run,reason:r.reason||null,receipt:path.join(out,'browser_qa_receipt.json')}));return r.status==='PASS'?0:r.status==='PREFLIGHT_READY'?0:r.status==='FAIL'?1:2;};
 try{
  r.input_checks=checkInputs(root);if(!r.input_checks.every(x=>x.match))throw Error('frozen artifact digest mismatch or missing input');
  let pw;try{pw=require('playwright');r.playwright_version=require('playwright/package.json').version;}catch{throw Error('Playwright module unavailable; provision exact approved version separately');}
  const executable=a['--browser']||pw.chromium.executablePath(); r.browser_selection=a['--browser']?'operator-supplied executable':'Playwright bundled executable';
  if(!isExe(executable))throw Error('approved Chromium executable missing or not executable');
  if(a.preflight){r.status='PREFLIGHT_READY';r.reason='inputs match and executable present; browser not launched';return finish();}
  phase='launch';browser=await pw.chromium.launch({executablePath:executable,headless:true,chromiumSandbox:true,timeout:15000});
  r.browser_version=browser.version();context=await browser.newContext({offline:true,serviceWorkers:'block',acceptDownloads:true,viewport:{width:1280,height:900}});let page=await context.newPage();page.setDefaultTimeout(15000);
  page.on('pageerror',e=>r.page_errors.push(String(e)));page.on('request',req=>{if(/^https?:/i.test(req.url()))r.observed_http_requests.push(req.url());});
  const ready=()=>page.waitForFunction(()=>document.querySelector('#status')?.textContent.startsWith('Inspection complete'));
  const check=async(i,fn)=>{const start=process.hrtime.bigint();try{await fn();r.controls[i].status='PASS';}catch(e){r.controls[i].status='FAIL';r.controls[i].reason=String(e);throw e;}finally{r.controls[i].elapsed_ms=Number(process.hrtime.bigint()-start)/1e6;}};
  const shots=async(name)=>{const data=await page.screenshot({path:path.join(out,name),fullPage:true});r.screenshots.push({name,sha256:hash(data),bytes:data.length});};
  const download=async(id,name)=>{const [dl]=await Promise.all([page.waitForEvent('download'),page.locator('#'+id).click()]);assert.equal(dl.suggestedFilename(),name);await dl.saveAs(path.join(out,name));const b=fs.readFileSync(path.join(out,name));r.downloads.push({name,sha256:hash(b),bytes:b.length});return b.toString('utf8');};
  phase='browser_controls';
  await check(0,async()=>{await page.goto(pathToFileURL(path.join(root,'E7Q_Offline_Intake_Studio.html')).href);await ready();assert.equal(await page.locator('#rows').textContent(),'12');assert.equal(await page.locator('#matches').textContent(),'44 / 44');assert.equal(await page.locator('#gaps').textContent(),'10');assert.equal(await page.locator('#auth').textContent(),'0');assert.equal(await page.locator('tbody tr').count(),12);r.new_claim_authorizations=0;});
  await check(1,async()=>assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)));await shots('desktop.png');
  for(const [i,w,h] of [[2,320,760],[3,390,844],[4,768,900]]){await check(i,async()=>{await page.setViewportSize({width:w,height:h});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));});if(w===390)await shots('mobile.png');}
  await page.setViewportSize({width:1280,height:900});
  await check(5,async()=>{const t=await download('exec','E7Q_executive_report.html');assert(t.includes('New publication authorizations: 0'));assert(t.includes('44 matching'));assert(t.includes('Historical decisions'));assert(!t.includes('<script'));});
  await check(6,async()=>{const t=await download('tech','E7Q_technical_report.html');assert(t.includes('source_original'));assert(t.includes('Missing observation.shots'));assert(!t.includes('<script'));});
  await check(7,async()=>{const j=JSON.parse(await download('json','E7Q_technical_report.json'));assert.equal(j.cases.length,12);assert.equal(j.summary.new_authorizations,0);assert(j.cases.every(c=>c.new_claim==='WITHHELD'));assert.equal(j.input_sha256,PINS['historical.json']);});
  await check(8,async()=>{await page.locator('#case').selectOption({label:'ae-c3-a0.75-L2'});assert((await page.locator('#details').textContent()).includes('RECORDED_OUT_OF_DOMAIN'));});
  await check(9,async()=>{await page.locator('#alter').click();await ready();assert.equal(await page.locator('#matches').textContent(),'3 / 4');assert((await page.locator('tbody').textContent()).includes('MISMATCH'));assert.equal(await page.locator('#auth').textContent(),'0');});
  await check(10,async()=>{await page.locator('#omit').click();await ready();assert.equal(await page.locator('#gaps').textContent(),'1');assert((await page.locator('#details').textContent()).includes('Missing observation.shots'));});
  await check(11,async()=>{await page.locator('#domain').click();await ready();assert((await page.locator('#details').textContent()).includes('DECLARED_OUT_OF_DOMAIN'));});
  await check(12,async()=>{await page.locator('#file').setInputFiles(path.join(root,'historical.json'));await ready();assert((await page.locator('#mode').textContent()).includes('UNTRUSTED_DEMO_INPUT'));assert((await page.locator('tbody').textContent()).includes('Not applicable'));assert.equal(await page.locator('#auth').textContent(),'0');});
  await check(13,async()=>{await page.locator('#file').setInputFiles({name:'invalid.json',mimeType:'application/json',buffer:Buffer.from('{')});await page.waitForFunction(()=>document.querySelector('#status').textContent.startsWith('Input rejected'));assert(await page.locator('#exec').isDisabled());assert.equal(await page.locator('#rows').textContent(),'—');});
  await check(14,async()=>{await page.locator('#historical').click();await ready();await page.locator('#clear').click();assert(await page.locator('#json').isDisabled());assert.equal(await page.locator('tbody tr').count(),0);});
  await check(15,async()=>{await page.locator('#historical').focus();assert.equal(await page.evaluate(()=>document.activeElement.id),'historical');await page.keyboard.press('Enter');await ready();assert.equal(await page.locator('#status').getAttribute('role'),'status');});
  await check(16,async()=>{assert.deepEqual(r.observed_http_requests,[]);assert.deepEqual(r.page_errors,[]);});
  r.status='PASS';r.reason='17/17 automated controls; separate visual inspection, accessibility breadth and network isolation review required';
 }catch(e){r.status=phase==='browser_controls'?'FAIL':'BLOCKED_UNVERIFIED';r.reason=phase+': '+String(e.message||e);if(phase==='browser_controls'&&r.controls.every(x=>x.status!=='FAIL'))r.non_control_failure=true;}
 finally{if(context)await context.close().catch(()=>{});if(browser)await browser.close().catch(()=>{});}
 return finish();
}
if(require.main===module){let a;try{a=args(process.argv.slice(2));}catch(e){console.error(e.message);process.exit(2);}run(a).then(code=>{process.exitCode=code}).catch(e=>{console.error(e.message);process.exitCode=2});}
module.exports={checkInputs,args,isExe,receipt,PINS,names};
