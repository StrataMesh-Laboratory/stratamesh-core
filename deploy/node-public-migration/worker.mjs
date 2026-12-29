import { rewrites, serviceRoutes } from './links.mjs';
import { casaStyle } from './casa-style.mjs';
import { nodePublicAssets } from './public-assets.mjs';
import { nodeMeshRead } from './mesh-read.mjs';
import { docTarget, projectDoc, canonicalDocLink, rewriteDocText, documentationBanner } from './api-docs.mjs';
import { projectPublicOperator, noncommercialPublicNotice, fundPublicRewriter } from './operator-public.mjs';
const ROOT='https://node.spencer-morais.pt';
const OLD_REGISTRY='https://github.com/StrataMesh-Laboratory/calhegas-morais-node';
const NEW_REGISTRY='https://github.com/StrataMesh-Laboratory/spencer-morais-node';
const JSON_PATHS=new Set(['/status/','/aiops/','/academy/','/gossip/','/api-edge/']);
const MAX_JSON=128*1024;
const SIGNED=['Signature','Signature-Input','Content-Digest','Digest','X-Signature','X-Content-Signature'];
function isObject(x){return x!==null&&typeof x==='object'&&!Array.isArray(x)}
function replaceExact(o,k,old,next){if(isObject(o)&&o[k]===old){o[k]=next;return true}return false}
// Do not change any node_id, canonical signed CLP/PPC payload, timestamp, operator, auth or upstream origin.
export function publicJson(path,j){
 if(!isObject(j)||['signature','signature_input','content_digest','hmac','signed_payload'].some(k=>Object.hasOwn(j,k)))return false;
 let changed=false;
 const put=(o,k,a,b)=>{if(replaceExact(o,k,a,b))changed=true};
 if(path==='/status/'&&j.node_id==='FOG-NODE-PT-CM-001'&&isObject(j.foundation?.node)&&j.foundation.node.node_id===j.node_id&&isObject(j.links)){
  put(j,'name','Calhegas Morais','Spencer-Morais Node');
  put(j,'name_pt','Nó de Névoa Calhegas Morais','Nó de Névoa Spencer-Morais');
  put(j.foundation.node,'name','Calhegas Morais Node','Spencer-Morais Node');
  put(j.links,'site','https://calhegasmorais.pt/',ROOT+'/');
  put(j.links,'portal','https://calhegasmorais.pt/dashboard',ROOT+'/dashboard/');
  put(j.links,'node_registry',OLD_REGISTRY,NEW_REGISTRY);
  if(projectPublicOperator(j))changed=true;
 }else if(path==='/aiops/'&&typeof j.service==='string'&&j.service.toLowerCase().includes('aiops')){
  put(j,'mandate','Continuous development and operations of the Calhegas Morais Fog Node — not health-check theatre','Continuous development and operations of the Spencer-Morais Node — not health-check theatre');
 }else if(path==='/academy/'&&j.service&&typeof j.service==='string'&&j.service.toLowerCase().includes('academy')){put(j,'host','https://academy.calhegasmorais.pt',ROOT+'/academy')}
 else if((path==='/gossip/'||path==='/gossip/health')&&j.service&&typeof j.service==='string'&&j.service.toLowerCase().includes('gossip')){if(replaceExact(j,'host','gossip.calhegasmorais.pt','node.spencer-morais.pt')){j.base_path='/gossip';j.public_url=ROOT+'/gossip/';changed=true}}
 else if(path==='/api-edge/'&&j.service==='stratamesh-edge-api'){
  const edgeBase='https://api-edge.calhegasmorais.pt', fogBase='https://api-fog.calhegasmorais.pt';
  put(j,'preferred_host',edgeBase,ROOT+'/api-edge');put(j.managed_by,'desk','https://edge.calhegasmorais.pt',ROOT+'/edge/');
  put(j.sister,'api_fog',fogBase,ROOT+'/api-fog/');put(j.sister,'install',fogBase+'/v1/install',ROOT+'/api-fog/v1/install');put(j.sister,'spec',fogBase+'/SPEC.txt',ROOT+'/api-fog/SPEC.txt');put(j.policy,'fog_installer',fogBase,ROOT+'/api-fog/');
  put(j.register,'guide',edgeBase+'/v1/install-guide',ROOT+'/api-edge/v1/install-guide');put(j.register,'schema',edgeBase+'/v1/register-schema',ROOT+'/api-edge/v1/register-schema');put(j.personal_va,'instructions',edgeBase+'/v1/va/instructions.txt',ROOT+'/api-edge/v1/va/instructions.txt');
  if(Array.isArray(j.bot_fetch_order))for(let i=0;i<j.bot_fetch_order.length;i++){const value=j.bot_fetch_order[i];if(typeof value==='string'&&value.startsWith(edgeBase)&&Object.hasOwn(serviceRoutes,'/api-edge'+value.slice(edgeBase.length))){j.bot_fetch_order[i]=ROOT+'/api-edge'+value.slice(edgeBase.length);changed=true}}
  if(isObject(j.links))for(const [k,value] of Object.entries(j.links)){if(['integrations','va_me','desk_mail'].includes(k))continue;if(typeof value==='string'&&value.startsWith(edgeBase)&&Object.hasOwn(serviceRoutes,'/api-edge'+value.slice(edgeBase.length))){j.links[k]=ROOT+'/api-edge'+value.slice(edgeBase.length);changed=true}else if(value===fogBase+'/v1/install'){j.links[k]=ROOT+'/api-fog/v1/install';changed=true}}
 }
 return changed;
}
function eligible(req,u){return u.hostname==='node.spencer-morais.pt'&&u.protocol==='https:'&&!u.search&&!req.headers.has('Range')&&['GET','HEAD'].includes(req.method)&&(Object.hasOwn(rewrites,u.pathname)||JSON_PATHS.has(u.pathname));}
function headersFor(upstream,json=false){const h=new Headers(upstream.headers);h.delete('Content-Length');h.delete('ETag');h.delete('Last-Modified');if(json)h.delete('Content-Encoding');else h.set('Cache-Control','no-store');return h}
async function boundedText(upstream){
 const size=upstream.headers.get('Content-Length');if(size!==null&&Number(size)>MAX_JSON)return null;
 const copy=upstream.clone();if(!copy.body)return null;const reader=copy.body.getReader(),decoder=new TextDecoder('utf-8',{fatal:true});let s='',n=0;
 try{while(true){const {done,value}=await reader.read();if(done)break;n+=value.byteLength;if(n>MAX_JSON){void reader.cancel().catch(()=>{});return null}s+=decoder.decode(value,{stream:true})}s+=decoder.decode();return s}catch{void reader.cancel().catch(()=>{});return null}
}
async function boundedJSON(upstream){try{return JSON.parse(await boundedText(upstream))}catch{return null}}
function textRewriter(from,to){let text='',bypass=false;return {text(t){if(bypass){if(t.lastInTextNode)bypass=false;return}text+=t.text;if(t.lastInTextNode){t.replace(text.split(from).join(to),{html:false});text='';return}if(text.length>16384){t.replace(text,{html:false});text='';bypass=true;return}t.remove()}}}
function docTextRewriter(base,pre=false){let text='',bypass=false;return {text(t){if(bypass){if(t.lastInTextNode)bypass=false;return}text+=t.text;if(t.lastInTextNode){const x=pre&&text.includes('FULL SPECIFICATION')?projectDoc(base,'/SPEC.txt',text,'text/plain'):null;t.replace((x??rewriteDocText(text)).replaceAll('api-edge.calhegasmorais.pt — integration management','Spencer-Morais Node · Edge API — integration management'),{html:false});text='';return}if(text.length>MAX_JSON){t.replace(text,{html:false});text='';bypass=true;return}t.remove()}}}
function htmlRewriter(path){
 const table=rewrites[path];let r=new HTMLRewriter().on('a[href]',{element(e){const href=e.getAttribute('href');if(!Object.hasOwn(table,href))return;const target=table[href];if(target)e.setAttribute('href',target);else{e.tagName='span';for(const k of ['href','target','rel','download','ping','tabindex','onclick'])e.removeAttribute(k);e.setAttribute('data-node-link','unavailable');e.append(' (ligação indisponível)',{html:false})}}});
 if(path==='/fund/')r=r.on(`a[href="${OLD_REGISTRY}"]`,{element(e){e.setAttribute('href',NEW_REGISTRY);e.setInnerContent('spencer-morais-node',{html:false})}}).on('link[rel="canonical"][href="https://fund.calhegasmorais.pt/"]',{element(e){e.setAttribute('href',ROOT+'/fund/')}});
 if(path==='/edge/')r=r.on('p.quote',textRewriter('a mirror of calhegasmorais.pt','a mirror of node.spencer-morais.pt')).on('link[rel="canonical"][href="https://edge.calhegasmorais.pt/"]',{element(e){e.setAttribute('href',ROOT+'/edge/')}}).on('meta[property="og:url"][content="https://edge.calhegasmorais.pt/"]',{element(e){e.setAttribute('content',ROOT+'/edge/')}}).on('link[href]',{element(e){const h=e.getAttribute('href');const icons=['/favicon.ico','/favicon-32.png','/apple-touch-icon.png'];for(const p of icons)if(h==='https://calhegasmorais.pt'+p)e.setAttribute('href',ROOT+p)}}).on('meta[name="agent-catalog"][content="https://edge.calhegasmorais.pt/.well-known/agent-catalog.json"]',{element(e){e.setAttribute('content',ROOT+'/edge/agent-catalog.json')}}).on('script[type="application/ld+json"]',textRewriter('https://edge.calhegasmorais.pt','https://node.spencer-morais.pt/edge/'));
 return r.on('head',{element(e){e.append('<style id="csm-node-casa-style">'+casaStyle+'</style>',{html:true})}});
}
export default {async fetch(req,env){
 const u=new URL(req.url);
 const notice=noncommercialPublicNotice(req);if(notice)return notice;
 const asset=await nodePublicAssets(req,env);if(asset)return asset;
 const mesh=await nodeMeshRead(req,env);if(mesh)return mesh;
 const doc=docTarget(u.pathname);
 const fundAlias=Object.hasOwn({'/fund':'/','/fund/':'/','/fund/en/':'/en','/fund/challenges/':'/challenges','/fund/contributors/':'/contributors'},u.pathname)?['FUND',{'/fund':'/','/fund/':'/','/fund/en/':'/en','/fund/challenges/':'/challenges','/fund/contributors/':'/contributors'}[u.pathname]]:undefined;
 const target=(u.hostname==='node.spencer-morais.pt'&&u.protocol==='https:'&&['GET','HEAD'].includes(req.method)&&!req.headers.has('Range'))?(serviceRoutes[u.pathname]??fundAlias):undefined;
 if(target&&env[target[0]]){
  const dest=new URL(u);dest.pathname=target[1];const h=new Headers();for(const k of ['Accept','Accept-Language','User-Agent'])if(req.headers.has(k))h.set(k,req.headers.get(k));
  const forwarded=new Request(dest,{method:req.method,headers:h});const r=await env[target[0]].fetch(forwarded);
  if(doc&&!u.search&&r.status===200&&!r.headers.has('Set-Cookie')&&!SIGNED.some(k=>r.headers.has(k))){
   const ct=r.headers.get('Content-Type')||'';
   if(req.method==='HEAD'&&/^(application\/json|text\/plain)/i.test(ct))return new Response(null,{status:200,headers:headersFor(r,true)});
   if(req.method==='GET'){
    const original=await boundedText(r);const projected=original===null?null:projectDoc(doc[0],doc[1],original,ct);
    if(projected!==null)return new Response(projected,{status:200,headers:headersFor(r,true)});
   }
  }
  if(!u.search&&['/edge/health','/gossip/health'].includes(u.pathname)&&r.status===200&&!r.headers.has('Set-Cookie')&&!SIGNED.some(k=>r.headers.has(k))&&/^application\/json(?:\s*;|$)/i.test(r.headers.get('Content-Type')||'')){
   if(req.method==='HEAD')return new Response(null,{status:200,headers:headersFor(r,true)});
   const j=await boundedJSON(r);
   if(u.pathname==='/edge/health'&&isObject(j)&&j.service==='stratamesh-edge-grok'&&j.node_id==='EDGE-GROK-CMN-001'&&j.role==='edge'&&j.status==='ok'&&!['signature','signature_input','content_digest','hmac','signed_payload'].some(k=>Object.hasOwn(j,k))){
    j.configured_topology={n:j.n??null,mesh_member:j.mesh_member??null};j.n=null;j.mesh_member=null;j.mesh_status='unverified';j.origin_status='unverified';j.institutional_authority='not_verified';j.service_response='reachable';
    if(isObject(j.agent)&&typeof j.agent.email==='string'&&j.agent.email.endsWith('@calhegasmorais.pt'))delete j.agent.email;
    return new Response(JSON.stringify(j,null,2)+'\n',{status:200,headers:headersFor(r,true)});
   }
   if(u.pathname==='/gossip/health'&&j!==null&&publicJson(u.pathname,j))return new Response(JSON.stringify(j,null,2)+'\n',{status:200,headers:headersFor(r,true)});
  }
  const family=target[0]==='FUND'?'/fund/':target[0]==='EDGE'?'/edge/':null;
  if(r.status===200&&/^text\/html(?:\s*;|$)/i.test(r.headers.get('Content-Type')||'')&&!r.headers.has('Set-Cookie')&&!SIGNED.some(k=>r.headers.has(k))){const hh=headersFor(r);if(req.method==='HEAD')return new Response(null,{status:r.status,headers:hh});let rw=family?htmlRewriter(family):new HTMLRewriter().on('head',{element(e){e.append('<style id="csm-node-casa-style">'+casaStyle+'</style>',{html:true})}});if(doc)rw=rw.on('a[href]',{element(e){const h=canonicalDocLink(doc[0],e.getAttribute('href'));if(h===null){e.tagName='span';e.removeAttribute('href');e.append(' (migration pending)',{html:false})}else e.setAttribute('href',h)}}).on('body',{element(e){e.prepend('<p class="migration-notice">'+documentationBanner(doc[0]).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')+'</p>',{html:true})}}).on('link[href]',{element(e){const h=canonicalDocLink(doc[0],e.getAttribute('href'));if(h===null)e.remove();else e.setAttribute('href',h)}}).on('h1',docTextRewriter(doc[0])).on('pre',docTextRewriter(doc[0],true));
  if(target[0]==='FUND')rw=fundPublicRewriter(rw,{english:u.pathname.includes('/en')||u.searchParams.get('lang')==='en'});
  if(target[0]==='ENI_PAY')rw=rw.on('a[href="https://eni.calhegasmorais.pt/"]',{element(e){e.setAttribute('href',ROOT+'/eni/')}}).on('a[href="https://calhegasmorais.pt/"]',{element(e){e.setAttribute('href',ROOT+'/');e.setInnerContent('Spencer-Morais Node',{html:false})}});const b=rw.transform(r);return new Response(b.body,{status:r.status,headers:hh})}
  return r;
 }
 const upstream=await env.PRIOR.fetch(req);
 if(!eligible(req,u)||upstream.status!==200||upstream.headers.has('Set-Cookie')||SIGNED.some(k=>upstream.headers.has(k)))return upstream;
 const ct=upstream.headers.get('Content-Type')||'';
 if(JSON_PATHS.has(u.pathname)&&/^application\/json(?:\s*;|$)/i.test(ct)){
  if(req.method==='HEAD')return new Response(null,{status:upstream.status,headers:headersFor(upstream,true)});
  const j=await boundedJSON(upstream);if(j===null||!publicJson(u.pathname,j))return upstream;
  const body=doc?projectDoc(doc[0],doc[1],JSON.stringify(j),ct):null;
  return new Response(body??JSON.stringify(j,null,2)+'\n',{status:upstream.status,headers:headersFor(upstream,true)});
 }
 if(!Object.hasOwn(rewrites,u.pathname)||!/^text\/html(?:\s*;|$)/i.test(ct))return upstream;
 const h=headersFor(upstream);if(req.method==='HEAD')return new Response(null,{status:upstream.status,headers:h});
 const rw=htmlRewriter(u.pathname);const body=(u.pathname==='/fund/'?fundPublicRewriter(rw,{english:u.searchParams.get('lang')==='en'}):rw).transform(upstream);return new Response(body.body,{status:upstream.status,headers:h});
}};
