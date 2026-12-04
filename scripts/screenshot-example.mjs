// node scripts/screenshot-example.mjs <cdp-port> <page-url> <out.png> [light|dark]
// Headless Chrome only (start it with --headless=new --remote-debugging-port=<port>). Waits until diagrams render and the bar says Listening, then crops to the content.
import {writeFileSync} from 'node:fs';
const [port,url,out,scheme='light']=process.argv.slice(2);
const t=await (await fetch(`http://localhost:${port}/json/new?${encodeURIComponent(url)}`,{method:'PUT'})).json();
const ws=new WebSocket(t.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pending=new Map(); ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id)}};
const send=(method,params={})=>new Promise(r=>{const i=++id; pending.set(i,r); ws.send(JSON.stringify({id:i,method,params}))});
await send('Emulation.setDeviceMetricsOverride',{width:1280,height:600,deviceScaleFactor:1,mobile:false});
await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:scheme},{name:'prefers-reduced-motion',value:'reduce'}]});
const ev=async x=>(await send('Runtime.evaluate',{expression:x,returnByValue:true})).result.result.value;
let ok=false;
for(let i=0;i<60;i++){ await new Promise(r=>setTimeout(r,250));
  ok=await ev(`(()=>{const r=document.querySelector('#a2ui-root'); if(!r||!r.innerText.trim()) return false; if(/Rendering diagram/.test(r.innerText)) return false; if(document.querySelector('.a2-blueprint')) return false; return /Listening/.test(r.innerText)})()`);
  if(ok) break; }
await new Promise(r=>setTimeout(r,600));
const h=await ev(`Math.ceil(Math.max(...[...document.querySelectorAll('#a2ui-root *')].map(e=>e.getBoundingClientRect().bottom+scrollY))+24)`);
await send('Emulation.setDeviceMetricsOverride',{width:1280,height:h,deviceScaleFactor:1,mobile:false}); await new Promise(r=>setTimeout(r,400));
const shot=await send('Page.captureScreenshot',{format:'png'});
writeFileSync(out,Buffer.from(shot.result.data,'base64'));
console.log(JSON.stringify({ready:ok,height:h}));
await fetch(`http://127.0.0.1:${port}/json/close/${t.id}`); ws.close(); process.exit(0);
