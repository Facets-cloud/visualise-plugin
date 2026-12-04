// Record a click -> update or Talk-bar typing sequence from isolated headless Chrome CDP.
// Usage: node scripts/record-demo.mjs <port> <url> <surface> <mode> <frame-dir> [button text] [update file]
import {mkdirSync, writeFileSync} from 'node:fs';
import {spawn, execFileSync} from 'node:child_process';
import {dirname, resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

const [port,url,surface,mode,frameDir,buttonText='',updateFile='']=process.argv.slice(2);
if(!port||!url||!surface||!['click','talk'].includes(mode)||!frameDir) throw new Error('invalid arguments');
mkdirSync(frameDir,{recursive:true});
const launcher=resolve(dirname(fileURLToPath(import.meta.url)),'../plugins/visualise/bin/a2ui');
const env={...process.env,A2UI_NO_UPDATE_CHECK:'1'};
const wait=()=>spawn(launcher,['wait',surface,'--timeout','2m','--json'],{env,stdio:'ignore'});
let waiter=wait();
const target=await(await fetch(`http://localhost:${port}/json/new?about:blank`,{method:'PUT'})).json();
const ws=new WebSocket(target.webSocketDebuggerUrl); await new Promise((ok,fail)=>{ws.onopen=ok;ws.onerror=fail});
let id=0,frame=0;const pending=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id)}else if(m.method==='Page.screencastFrame'){frame++;writeFileSync(`${frameDir}/frame-${String(frame).padStart(4,'0')}.jpg`,Buffer.from(m.params.data,'base64'));send('Page.screencastFrameAck',{sessionId:m.params.sessionId})}};
const send=(method,params={})=>new Promise(ok=>{const n=++id;pending.set(n,ok);ws.send(JSON.stringify({id:n,method,params}))});
const evaluate=async expression=>(await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})).result?.result?.value;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
await send('Page.enable');await send('Runtime.enable');await send('Emulation.setDeviceMetricsOverride',{width:1050,height:900,deviceScaleFactor:1,mobile:false});
await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-reduced-motion',value:'reduce'}]});
await send('Page.startScreencast',{format:'jpeg',quality:70,maxWidth:1050,maxHeight:900,everyNthFrame:3});
await send('Page.navigate',{url});
let ready=false;
for(let i=0;i<80;i++){await sleep(250);ready=await evaluate(`(()=>{const r=document.querySelector('#a2ui-root');return !!r&&/Listening/.test(r.innerText)})()`);if(ready)break}
if(!ready)throw new Error('page did not reach Listening state');
await sleep(1000);
if(mode==='click'){
  const clicked=await evaluate(`(()=>{const b=[...document.querySelectorAll('#a2ui-root button')].find(x=>x.innerText.includes(${JSON.stringify(buttonText)}));if(!b)return false;b.click();return true})()`);
  if(!clicked)throw new Error(`button not found: ${buttonText}`);
  await sleep(350);
  execFileSync(launcher,['update',surface,updateFile,'--json'],{env,stdio:'pipe'});
  waiter.kill('SIGTERM');await sleep(250);waiter=wait();
  await sleep(1700);
} else {
  const prompt='Show the retry path and explain where the rollback limit is checked.';
  for(let i=1;i<=prompt.length;i++){await evaluate(`(()=>{const el=document.querySelector('#a2ui-root input[placeholder="Ask a question or ask for a change"]');if(!el)return false;el.value=${JSON.stringify(prompt.slice(0,i))};el.dispatchEvent(new Event('input',{bubbles:true}));return true})()`);await sleep(75)}
  await sleep(1300);
}
await send('Page.stopScreencast');ws.close();waiter.kill('SIGTERM');
console.log(`recorded ${frame} headless CDP frames`);
