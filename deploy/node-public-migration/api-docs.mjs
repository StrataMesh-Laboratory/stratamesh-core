import { serviceRoutes } from './links.mjs';
import { meshPublicReadPaths } from './mesh-read.mjs';
const ROOT='https://node.spencer-morais.pt';
const LEGACY=Object.freeze({
 'api-edge.calhegasmorais.pt':'/api-edge','api.edge.calhegasmorais.pt':'/api-edge',
 'api-fog.calhegasmorais.pt':'/api-fog','edge.calhegasmorais.pt':'/edge',
 'fog.calhegasmorais.pt':'/fog','gossip.calhegasmorais.pt':'/gossip',
 'calhegasmorais.pt':''
});
const BASES=new Set(['/api-edge/','/api-fog/','/edge/','/fog/','/gossip/','/','/favicon.ico','/favicon-32.png','/apple-touch-icon.png']);
const PENDING=new Set();
const METHODS=['get','head','post','put','patch','delete','options','trace'];
const DOCS=new Set(['/openapi.json','/openapi.txt','/SPEC.txt','/instructions.txt','/llms.txt','/README','/v1/install','/v1/install-guide','/v1/manifest','/v1/catalog','/v1/register-schema','/v1/va/instructions.txt','/','/health','/v1/meta']);
function canonicalRead(path){return !PENDING.has(path)&&(BASES.has(path)||meshPublicReadPaths.has(path)||Object.hasOwn(serviceRoutes,path));}
function statusFor(path){return canonicalRead(path)?'public GET/HEAD route':'pending migration; not callable';}
function pathFor(host,path){const prefix=LEGACY[host];return prefix+(path==='/'?'/':path);}
const pending=(path,method='')=>'[migration pending: '+(method?method+' ':'')+path+']';
function replaceUrl(raw,method=''){
 try{let u=new URL(raw);if(!Object.hasOwn(LEGACY,u.hostname))return raw;
 let p=pathFor(u.hostname,u.pathname);if(p==='/api/v1/gossip/peers')p='/gossip/peers';
 if(method&&method!=='GET'&&method!=='HEAD')return pending(p,method);
 if(!canonicalRead(p)||u.search||u.hash)return pending(p,method);
 return ROOT+p;
 }catch{return raw}
}
// Keep operational identifiers and registered e-mail addresses verbatim. Only presentation URLs change.
export function rewriteDocText(input){
 return input.replace(/https?:\/\/(?:api-edge\.|api\.edge\.|api-fog\.|edge\.|fog\.|gossip\.)?calhegasmorais\.pt(?:\/[^\s"'<>\\,;]*)?/gi,(s,offset,source)=>{
  // A URL followed by a sentence punctuation mark is not a path.
  const trail=s.match(/[.)]+$/)?.[0]??'';const raw=trail?s.slice(0,-trail.length):s;
  const before=source.slice(Math.max(0,offset-100),offset);
  const method=before.match(/\b(GET|HEAD|POST|DELETE|PUT|PATCH)\s*$/i)?.[1]?.toUpperCase()??'';
  const after=source.slice(offset+s.length,offset+s.length+30);
  // Dynamic path templates are pending even if the base registry is public.
  if(after.startsWith('/{'))return pending(raw.replace(/https?:\/\/[^/]+/,'')+'/{id}')+trail;
  return replaceUrl(raw,method)+trail;
 }).replaceAll('Calhegas Morais Fog graph','Spencer-Morais Node graph');
}
function mapStrings(x){if(typeof x==='string')return rewriteDocText(x);if(Array.isArray(x))return x.map(mapStrings);if(x&&typeof x==='object'){const y={};for(const [k,v] of Object.entries(x))y[k]=mapStrings(v);return y}return x}
function banner(base){
 return 'CANONICAL MIGRATION — READ-ONLY PUBLIC SURFACE\n'+ROOT+base+'\nOnly the public GET/HEAD routes listed in the canonical OpenAPI document are available here. Registration, bootstrap, personal VA, desk, other writes remain pending; mesh health reflects observed upstream availability; examples below describe the upstream contract, not executable instructions at this host. Do not send credentials or attempt pending operations. Original identities and definitions are retained.\n\n';
}
export function projectOpenApi(base,j){
 if(!j||typeof j!=='object'||!/^3\./.test(j.openapi||'')||!j.paths||typeof j.paths!=='object')return null;
 const x=mapStrings(j);const available={},unavailable={};
 for(const [p,ops] of Object.entries(x.paths)){
  for(const [m,op] of Object.entries(ops)){
   if(!METHODS.includes(m))continue;
   const dest=(m==='get'&&canonicalRead(base+p))?available:unavailable;
   (dest[p]??={})[m]=op;
  }
 }
 x.servers=[{url:ROOT+base,description:'Canonical public read-only routes'}];
 x.paths=available;
 x['x-upstream-operations-pending-migration']=unavailable;
 x['x-canonical-migration']={status:'partial',public_methods:['GET','HEAD'],pending_not_callable:true};
 x['x-upstream-auth']=x['x-auth'];x['x-auth']='Public GET only; pending operations not exposed on the canonical route';
 return x;
}
function replacePendingFields(base,path,j){
 const x=mapStrings(j);
 if(base==='/api-edge'){
  if(path==='/'&&x.service==='stratamesh-edge-api'){
   if(x.register){x.register.url=null;x.register.migration_status='pending';x.register.path='/v1/integrations'}
   if(x.links){x.links.integrations=ROOT+'/api-edge/v1/integrations';x.links.va_me=null;x.links.desk_mail=null;x.links.mesh=ROOT+'/api-edge/v1/mesh'}
  }
  if(path==='/v1/register-schema'&&x.method==='POST'){x.url=null;x.path='/v1/integrations';x.migration_status='pending'}
  if(path==='/v1/install-guide'||path==='/v1/install'){if(typeof x.curl==='string')x.curl='Migration pending: POST /v1/integrations (upstream example only). '+x.curl}
 }else if(base==='/api-fog'){
  const endpoints=path==='/'?x.installer:x.identity?.endpoints;
  if(endpoints&&typeof endpoints==='object'){
   for(const k of ['challenge','verify','session'])if(Object.hasOwn(endpoints,k))endpoints[k]=null;
   if(Object.hasOwn(endpoints,'aliases'))endpoints.aliases=[];
   endpoints.migration_status='pending';endpoints.operation_paths=['/v1/bootstrap/challenge','/v1/bootstrap/verify','/v1/bootstrap/session'];
  }
  if(path==='/'&&x.links){x.links.mesh=ROOT+'/api-fog/v1/mesh';x.links.origin=ROOT+'/api-fog/v1/origin'}
 }
 x.canonical_migration={status:'partial',public_read:ROOT+base+'/',pending_operations_not_callable:true};
 return x;
}
export function projectDoc(base,path,body,ct){
 if(!DOCS.has(path))return null;
 if(path==='/openapi.json'||path==='/openapi.txt'){
  try{const x=projectOpenApi(base,JSON.parse(body));return x?JSON.stringify(x,null,2)+'\n':null}catch{return null}
 }
 if(/^application\/json(?:;|$)/i.test(ct)){
  try{const x=JSON.parse(body);if(!x||typeof x!=='object'||Array.isArray(x)||['signature','signature_input','content_digest','hmac','signed_payload'].some(k=>Object.hasOwn(x,k)))return null;return JSON.stringify(replacePendingFields(base,path,x),null,2)+'\n'}catch{return null}
 }
 if(/^text\/plain(?:;|$)/i.test(ct)){
  let out=body;
  // Preserve the full written upstream contract, replacing embedded OpenAPI with its full
  // public operations plus pending extension; non-exposed commands lose their executable URL.
  const marker='7. OPENAPI (EMBEDDED JSON)';
  const at=out.indexOf(marker);
  if(at>=0){const start=out.indexOf('{',at);if(start>=0){let depth=0,quote=false,escape=false,end=-1;
   for(let i=start;i<out.length;i++){const c=out[i];if(quote){if(escape)escape=false;else if(c==='\\')escape=true;else if(c==='"')quote=false;continue}if(c==='"')quote=true;else if(c==='{')depth++;else if(c==='}'&&--depth===0){end=i+1;break}}
   if(end>start){try{const doc=projectOpenApi(base,JSON.parse(out.slice(start,end)));if(doc)out=out.slice(0,start)+JSON.stringify(doc,null,2)+out.slice(end)}catch{}}
  }}
  return banner(base)+rewriteDocText(out);
 }
 return null;
}
export function docTarget(path){for(const base of ['/api-edge','/api-fog'])if(path===base||path.startsWith(base+'/')){const rest=path.slice(base.length)||'/';if(DOCS.has(rest))return [base,rest]}return null}
export function canonicalDocLink(base,href){if(typeof href!=='string')return href;if(href.startsWith('/')&&!href.startsWith('//')){const p=base+href;return canonicalRead(p)?ROOT+p:null}if(/^https?:\/\//i.test(href)){const z=replaceUrl(href);return z.startsWith('[migration pending:')?null:z}return href}
export function documentationBanner(base){return banner(base)}
