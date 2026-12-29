import {projectDoc,projectOpenApi,rewriteDocText,canonicalDocLink} from './api-docs.mjs';
import {serviceRoutes} from './links.mjs';
import {meshPublicReadPaths} from './mesh-read.mjs';
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
const samples='docs-source';
const old=/https?:\/\/[\w.-]*calhegasmorais\.pt/i;
let passed=0;
for(const base of ['/api-edge','/api-fog']){
 for(const p of ['/openapi.json','/openapi.txt','/SPEC.txt']){
  const src=await fs.readFile(samples+base+'-'+(p==='/SPEC.txt'?'SPEC.txt':'openapi.json'),'utf8').catch(()=>fs.readFile(samples+'/'+base.slice(1)+'-'+(p==='/SPEC.txt'?'SPEC.txt':'openapi.json'),'utf8'));
  const r=projectDoc(base,p,src,p.endsWith('.json')?'application/json':'text/plain');assert(r);assert(!old.test(r),base+p);
  if(p!=='/SPEC.txt'){
   const a=JSON.parse(src),b=JSON.parse(r);assert.equal(b.servers[0].url,'https://node.spencer-morais.pt'+base);
   for(const [path,ops] of Object.entries(b.paths)){assert.deepEqual(Object.keys(ops),['get']);assert(path==='/'||meshPublicReadPaths.has(base+path)||Object.hasOwn(serviceRoutes,base+path));}
   const total=Object.values(b.paths).flatMap(Object.keys).length+Object.values(b['x-upstream-operations-pending-migration']).flatMap(Object.keys).length;
   assert.equal(total,Object.values(a.paths).flatMap(Object.keys).length);
   assert.equal(b.info.contact.email,a.info.contact.email);
   assert(b['x-canonical-migration'].pending_not_callable);
  }else{assert(r.includes('READ-ONLY PUBLIC SURFACE'));assert(r.includes('migration pending: POST'));assert(r.includes('FOG-NODE-PT-CM-001'))}
  console.log('PASS',base+p);passed++;
 }
}
for(const [base,p,file] of [
 ['/api-fog','/','api-fog_.json'],['/api-fog','/v1/install','api-fog_v1_install.json'],['/api-edge','/v1/install-guide','api-edge_v1_install-guide.json'],['/api-edge','/v1/register-schema','api-edge_v1_register-schema.json']
]){
 const src=await fs.readFile(samples+'/'+file,'utf8');const r=projectDoc(base,p,src,'application/json');assert(r);assert(!old.test(r));let q=JSON.parse(r);assert(q.canonical_migration.pending_operations_not_callable);
 if(p==='/v1/register-schema'){assert.equal(q.url,null);assert.equal(q.method,'POST')}
 if(base==='/api-fog'){const e=p==='/'?q.installer:q.identity.endpoints;assert.equal(e.challenge,null);assert.equal(e.verify,null)}
 console.log('PASS',base+p);passed++;
}
assert.equal(canonicalDocLink('/api-edge','/SPEC.txt'),'https://node.spencer-morais.pt/api-edge/SPEC.txt');assert.equal(canonicalDocLink('/api-edge','/desk'),null);assert.equal(projectDoc('/api-edge','/v1/catalog','{"signature":"x"}','application/json'),null);passed++;
console.log(passed+'/11 PASS actual public snapshots, full operation-count preservation, no legacy network URLs or invented writes');
