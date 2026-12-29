const ROOT='https://node.spencer-morais.pt';
const FOG='https://fog-origin.spencer-morais.pt/health';
const ROUTES=new Map([['/api-edge/v1/mesh','edge'],['/api-fog/v1/mesh','fog'],['/api-fog/v1/origin','origin']]);
export const meshPublicReadPaths=new Set(ROUTES.keys());
const MAX=64*1024;
const iso=()=>new Date().toISOString();
function validFog(d){return d&&(!d.node_id||d.node_id==='FOG-NODE-PT-CM-001')&&d.standby!==true&&(d.origin==='macbook'||d.mac_live===true||d.node_id==='FOG-NODE-PT-CM-001')&&(d.ok===true||d.status==='operational'||d.mac_live===true)}
async function limitedJson(r){const n=r.headers.get('content-length');if(n&&Number(n)>MAX)return null;const read=r.body?.getReader();if(!read)return null;let size=0,s='';const d=new TextDecoder('utf-8',{fatal:true});try{while(true){const {done,value}=await read.read();if(done)break;size+=value.byteLength;if(size>MAX){void read.cancel().catch(()=>{});return null}s+=d.decode(value,{stream:true})}s+=d.decode();const j=JSON.parse(s);return j&&typeof j==='object'&&!Array.isArray(j)?j:null}catch{void read.cancel().catch(()=>{});return null}}
async function readHealth(env,target,expected,fetcher,meta=false){
 const binding=target?env[target]:null;if(target&&(!binding||typeof binding.fetch!=='function'))return {ok:false,http:0,data:null,error:'binding_missing:'+target};
 const controller=new AbortController();const timeout=setTimeout(()=>controller.abort(),1500);
 try{
  const path=target?(meta?'/v1/meta':'/health'):'';
  const req=new Request(target?ROOT+path:FOG,{method:'GET',headers:{Accept:'application/json'},redirect:'manual',signal:controller.signal});
  const r=target?await binding.fetch(req):await fetcher(req);const j=await limitedJson(r);
  const valid=target?j?.status==='ok'&&j?.service===expected:validFog(j);
  const ok=r.ok&&!!valid;return {ok,http:r.status,data:ok?j:null,error:ok?null:'unverified_health'};
 }catch{return {ok:false,http:0,data:null,error:'unreachable'}}finally{clearTimeout(timeout)}
}
function summarize(r,physical=false){const d=r.data||{};return {ok:r.ok,http:r.http,origin:physical?d.origin??null:null,n:d.n??null,mesh_member:d.mesh_member??null,version:d.version??d.service??null,error:r.error}}
function response(x,status=200,extra={}){return new Response(x===null?null:JSON.stringify(x,null,2)+'\n',{status,headers:{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','Access-Control-Allow-Origin':'*','X-Content-Type-Options':'nosniff','X-Node-Mesh-Observation':'canonical-read-only',...extra}})}
export async function nodeMeshRead(req,env,fetcher=fetch){
 const u=new URL(req.url);const kind=ROUTES.get(u.pathname);
 if(!kind||u.origin!==ROOT)return null;
 if(!['GET','HEAD'].includes(req.method))return response({ok:false,error:'method_not_allowed'},405,{Allow:'GET, HEAD'});
 if(u.search||req.headers.has('Range'))return response({ok:false,error:'unsupported_request'},400);
 if(req.method==='HEAD')return response(null);
 // Pure public GETs to the primary origin and existing service bindings; never call standby
 // (which may write its lease and query administrative analytics), or send bearer/cookie.
 const fog=readHealth(env,null,null,fetcher);
 if(kind==='origin'){const p=await fog,d=p.data||{};return response({ok:p.ok,origin:d.origin??null,mac_live:d.mac_live??(p.ok&&d.origin==='macbook'?true:null),edge_live:d.edge_live??null,n:d.n??null,mesh_member:d.mesh_member??null,hop:d.layer??null,source:FOG,http:p.http,error:p.error,fallback_status:'unverified; no standby lease activated',timestamp:iso()})}
 const metaBinding=kind==='edge'?'EDGE_API':'FOG_API',service=kind==='edge'?'stratamesh-edge-api':'stratamesh-fog-api';
 const targets=kind==='edge'?[['edge','EDGE','stratamesh-edge-grok'],['gossip','GOSSIP','stratamesh-gossip'],['api_fog','FOG_API','stratamesh-fog-api']]:[['edge','EDGE','stratamesh-edge-grok'],['gossip','GOSSIP','stratamesh-gossip'],['edge_api','EDGE_API','stratamesh-edge-api']];
 const all=await Promise.all([fog,readHealth(env,metaBinding,service,fetcher,true),...targets.map(x=>readHealth(env,x[1],x[2],fetcher))]);
 const p=all[0],m=all[1],d=p.data||{},md=m.data||{};
 const probes={fog:summarize(p,true)};targets.forEach((t,i)=>{probes[t[0]]=summarize(all[i+2])});
 const observed=Object.values(probes).every(v=>v.ok);
 return response({ok:m.ok&&observed,status:m.ok?(observed?'ok':'degraded'):'unverified',service:md.service??service,version:md.version??null,lab:md.lab??null,pre_testnet:md.pre_testnet??null,not_mainnet:md.not_mainnet??null,node_id:md.node_id??null,linked_edge:md.linked_edge??null,linked_fog:md.linked_fog??null,n:d.n??null,mesh_member:d.mesh_member??null,f_max:d.f_max??null,origin:kind==='fog'?d.origin??null:all[2]?.data?.origin??null,oracle_live:d.oracle_live??null,configured:{n:md.n??null,mesh_member:md.mesh_member??null,origin:md.origin??null},probes,source:FOG,timestamp:iso(),note:'Configured topology is not proof of runtime membership; only verified health observations populate runtime fields.'})
}
