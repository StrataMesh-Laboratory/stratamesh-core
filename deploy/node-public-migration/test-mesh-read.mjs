import {nodeMeshRead} from './mesh-read.mjs';import assert from 'node:assert/strict';
const R='https://node.spencer-morais.pt',F='https://fog-origin.spencer-morais.pt/health';
let calls=[];const req=(p,init)=>new Request(R+p,init);
const mk=(name,d)=>({fetch:async r=>{calls.push([name,r.url,r.headers.get('Authorization'),r.headers.get('Cookie')]);return Response.json(d)}});
const env={EDGE:mk('EDGE',{status:'ok',service:'stratamesh-edge-grok',origin:'edge',n:2,mesh_member:true}),GOSSIP:mk('GOSSIP',{status:'ok',service:'stratamesh-gossip',n:2,mesh_member:true}),EDGE_API:mk('EDGE_API',{status:'ok',service:'stratamesh-edge-api',origin:'edge',n:2,mesh_member:true,lab:true}),FOG_API:mk('FOG_API',{status:'ok',service:'stratamesh-fog-api',origin:'macbook',n:2,mesh_member:true,lab:true})};
const down=async r=>{calls.push(['FOG',r.url,r.headers.get('Authorization'),r.headers.get('Cookie')]);return Response.json({ok:true,origin:'macbook',n:99,mesh_member:true},{status:502})};
const up=async r=>{calls.push(['FOG',r.url,null,null]);return Response.json({ok:true,origin:'macbook',node_id:'FOG-NODE-PT-CM-001',mac_live:true,n:2,mesh_member:true,oracle_live:false})};
const generic=async()=>Response.json({ok:true,n:99});
const standby=async()=>Response.json({ok:true,origin:'macbook',standby:true,n:99});
let r=await nodeMeshRead(req('/api-edge/v1/mesh',{headers:{authorization:'Bearer test',cookie:'test=x'}}),env,down);let j=await r.json();assert.equal(j.ok,false);assert.equal(j.status,'degraded');assert.equal(j.n,null);assert.equal(j.configured.n,2);assert.equal(j.probes.fog.http,502);assert.equal(j.probes.fog.n,null);assert.equal(j.probes.edge.ok,true);assert.equal(j.probes.gossip.ok,true);assert.equal(j.probes.api_fog.ok,true);assert.equal(calls.length,5);assert(calls.every(c=>c[2]===null&&c[3]===null));assert.equal(calls.find(c=>c[0]==='FOG')[1],F);console.log('PASS down tunnel honest, 5 bounded calls, no credentials');calls=[];
r=await nodeMeshRead(req('/api-fog/v1/mesh'),env,up);j=await r.json();assert.equal(j.ok,true);assert.equal(j.origin,'macbook');assert.equal(j.n,2);assert.equal(j.probes.edge_api.ok,true);assert.equal(calls.length,5);console.log('PASS verified actual source shape; no standby');calls=[];
for(const f of [down,generic,standby,async()=>Response.json({ok:true,origin:'macbook',node_id:'WRONG'})]){j=await(await nodeMeshRead(req('/api-fog/v1/origin'),env,f)).json();assert.equal(j.ok,false);assert.equal(j.origin,null);assert.equal(j.n,null);assert.equal(j.mesh_member,null);}
console.log('PASS four negative cases');
j=await(await nodeMeshRead(req('/api-fog/v1/mesh'),{...env,GOSSIP:undefined},up)).json();assert.equal(j.ok,false);assert.equal(j.probes.gossip.error,'binding_missing:GOSSIP');console.log('PASS missing binding no fallback');calls=[];
r=await nodeMeshRead(req('/api-edge/v1/mesh',{method:'HEAD'}),env,up);assert.equal(await r.text(),'');assert.equal(calls.length,0);
for(const [p,init,status] of [['/api-edge/v1/mesh?x=1',{},400],['/api-fog/v1/origin',{method:'POST'},405],['/api-fog/v1/mesh',{headers:{range:'bytes=0-8'}},400]])assert.equal((await nodeMeshRead(req(p,init),env,up)).status,status);
assert.equal(calls.length,0);assert.equal(await nodeMeshRead(req('/api/auth/me'),env,up),null);console.log('PASS HEAD, method, query, range and out-of-scope deny without upstream');
