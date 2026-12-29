import { assetRoutes, media } from './asset-routes.mjs';
function isHTML(req){return (req.headers.get('Accept')||'').includes('text/html')}
function mediaRange(s,size){
 if(!s)return {start:0,end:size-1,partial:false};
 const m=/^bytes=(\d*)-(\d*)$/.exec(s);if(!m||(!m[1]&&!m[2]))return null;
 let start,end;if(!m[1]){const n=Number(m[2]);if(!Number.isSafeInteger(n)||n<=0)return null;start=Math.max(0,size-n);end=size-1}else{start=Number(m[1]);const terminal=m[2]?Number(m[2]):size-1;if(!Number.isSafeInteger(start)||!Number.isSafeInteger(terminal)||start>=size||terminal<start)return null;end=Math.min(terminal,size-1)}
 return {start,end,partial:true};
}
function ifNoneMatch(value,etag){if(!value)return false;return value.split(',').some(t=>{const x=t.trim();return x==='*'||x.replace(/^W\//,'')===etag})}
function mediaHeaders(desc,type){return new Headers({'Content-Type':type,'ETag':'"'+desc.sha256+'"','Cache-Control':'public, max-age=86400','X-Content-Type-Options':'nosniff'})}
async function serveVariant(req,env,u,desc){
 const h=mediaHeaders(desc,'video/mp4'),etag=h.get('ETag');h.set('Accept-Ranges','bytes');
 if(ifNoneMatch(req.headers.get('If-None-Match'),etag))return new Response(null,{status:304,headers:h});
 // Range applies only to GET. HEAD reports the complete selected representation without chunk access.
 if(req.method==='HEAD'){h.set('Content-Length',String(desc.size));return new Response(null,{status:200,headers:h})}
 const ifRange=req.headers.get('If-Range');const range=mediaRange(ifRange&&ifRange!==etag?null:req.headers.get('Range'),desc.size);
 if(!range){h.set('Content-Range','bytes */'+desc.size);h.set('Content-Length','0');return new Response(null,{status:416,headers:h})}
 h.set('Content-Length',String(range.end-range.start+1));if(range.partial)h.set('Content-Range',`bytes ${range.start}-${range.end}/${desc.size}`);
 let offset=0,i=0;while(i<desc.parts.length&&offset+desc.parts[i].size<=range.start){offset+=desc.parts[i].size;i++}
 const stream=new ReadableStream({async pull(controller){
  if(i>=desc.parts.length||offset>range.end){controller.close();return}
  const part=desc.parts[i++],start=Math.max(0,range.start-offset),end=Math.min(part.size-1,range.end-offset),dest=new URL(part.path,u.origin);
  const r=await env.STATIC.fetch(new Request(dest,{method:'GET'}));if(!r.ok)throw Error('Media asset unavailable');
  const bytes=new Uint8Array(await r.arrayBuffer());if(bytes.length!==part.size)throw Error('Media part integrity');
  controller.enqueue(bytes.subarray(start,end+1));offset+=part.size;if(offset>range.end)controller.close();
 }});
 return new Response(stream,{status:range.partial?206:200,headers:h});
}
async function servePoster(req,env,u,desc){
 const h=mediaHeaders(desc,'image/jpeg'),etag=h.get('ETag');
 if(ifNoneMatch(req.headers.get('If-None-Match'),etag))return new Response(null,{status:304,headers:h});
 // Static source is addressed by the exact established poster path; no client-supplied path or ETag forwarded.
 const r=await env.STATIC.fetch(new Request(new URL(u.pathname,u.origin),{method:req.method}));if(!r.ok)return r;
 h.set('Content-Length',String(desc.size));if(req.method==='HEAD'){const size=r.headers.get('Content-Length');if(size!==null&&Number(size)!==desc.size)return new Response('Poster integrity error',{status:502});return new Response(null,{status:200,headers:h})}
 const b=new Uint8Array(await r.arrayBuffer());if(b.length!==desc.size)return new Response('Poster integrity error',{status:502});return new Response(b,{status:200,headers:h});
}
export async function nodePublicAssets(req,env){
 const u=new URL(req.url);if(u.origin!=='https://node.spencer-morais.pt'||!['GET','HEAD'].includes(req.method)||!env.STATIC)return null;
 const variant=Object.hasOwn(media.variants,u.pathname)?media.variants[u.pathname]:null;
 if(variant)return serveVariant(req,env,u,variant);
 const poster=Object.hasOwn(media.posters,u.pathname)?media.posters[u.pathname]:null;
 if(poster)return servePoster(req,env,u,poster);
 // /sandbox/ currently provides a machine-readable service descriptor; browsers obtain the actual workbench page.
 if(['/sandbox/','/sandbox'].includes(u.pathname)&&!isHTML(req))return null;
 const path=assetRoutes[u.pathname];if(!path)return null;
 const dest=new URL(path,u.origin);const h=new Headers();for(const k of ['Accept','If-None-Match','Range','If-Range','If-Modified-Since'])if(req.headers.has(k))h.set(k,req.headers.get(k));
 const r=await env.STATIC.fetch(new Request(dest,{method:req.method,headers:h}));if(r.status===404)return null;
 const hh=new Headers(r.headers);hh.set('X-Content-Type-Options','nosniff');hh.set('Referrer-Policy','strict-origin-when-cross-origin');if(path.endsWith('.html')){hh.set('Cache-Control','no-store');hh.set('X-Node-Presentation','canonical-git-assets')}
 return new Response(r.body,{status:r.status,headers:hh});
}
