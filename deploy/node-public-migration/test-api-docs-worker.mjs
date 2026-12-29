import {Miniflare} from 'miniflare';
import fs from 'node:fs/promises';import assert from 'node:assert/strict';
const old=/https?:\/\/[\w.-]*calhegasmorais\.pt/i;
const edge=await fs.readFile('docs-source/api-edge-README.html','utf8'),fog=await fs.readFile('docs-source/api-fog-README.html','utf8');
const specs={};for(const kind of ['api-edge','api-fog'])for(const p of ['openapi.json','SPEC.txt'])specs[kind+'/'+p]=await fs.readFile('docs-source/'+kind+'-'+p,'utf8');
let n=0;const bind=(kind)=>async r=>{n++;const p=new URL(r.url).pathname;assert(!r.headers.has('authorization'));const body=p==='/README'?(kind==='api-edge'?edge:fog):specs[kind+p];return new Response(r.method==='HEAD'?null:body,{status:body?200:404,headers:{'Content-Type':p==='/README'?'text/html':p.endsWith('.json')?'application/json':'text/plain'}})};
const mf=new Miniflare({workers:[{name:'nav',modules:true,scriptPath:'worker.mjs',compatibilityDate:'2026-08-06',serviceBindings:{EDGE_API:bind('api-edge'),FOG_API:bind('api-fog'),PRIOR:async()=>new Response('prior')}}]});
try{for(const svc of ['api-edge','api-fog'])for(const p of ['README','SPEC.txt','openapi.json']){const c=n;const r=await mf.dispatchFetch('https://node.spencer-morais.pt/'+svc+'/'+p);const b=await r.text();assert.equal(n,c+1);assert.equal(r.status,200);assert(!old.test(b),svc+'/'+p+' old network URL');assert(b.includes('https://node.spencer-morais.pt/'+svc));if(p==='README')assert(b.includes('migration-notice'));console.log('PASS',svc+'/'+p)}
const r=await mf.dispatchFetch('https://node.spencer-morais.pt/api-edge/v1/integrations',{method:'POST',body:'{}'});assert.equal(await r.text(),'prior');assert.equal(n,6);console.log('7/7 actual snapshot service-binding paths; POST not forwarded')
}finally{await mf.dispose()}
