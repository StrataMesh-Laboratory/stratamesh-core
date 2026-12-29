import { assetRoutes, media } from './asset-routes.mjs';
const ETAG='"'+media.sha256+'"';
function isHTML(req){return (req.headers.get('Accept')||'').includes('text/html')}
function mediaRange(s){if(!s)return {start:0,end:media.size-1,partial:false};const m=/^bytes=(\d*)-(\d*)$/.exec(s);if(!m||(!m[1]&&!m[2]))return null;let start,end;if(!m[1]){const n=Number(m[2]);if(!Number.isSafeInteger(n)||n<=0)return null;start=Math.max(0,media.size-n);end=media.size-1}else{start=Number(m[1]);end=m[2]?Math.min(Number(m[2]),media.size-1):media.size-1;if(!Number.isSafeInteger(start)||!Number.isSafeInteger(end)||start>=media.size||end<start)return null}return {start,end,partial:true}}
export async function nodePublicAssets(req,env){
 const u=new URL(req.url);if(u.origin!=='https://node.spencer-morais.pt'||!['GET','HEAD'].includes(req.method)||!env.STATIC)return null;
 if(media.paths.includes(u.pathname)){
  const h=new Headers({'Content-Type':'video/mp4','Accept-Ranges':'bytes','ETag':ETAG,'Cache-Control':'public, max-age=86400','X-Content-Type-Options':'nosniff'});
  if(req.headers.get('If-None-Match')===ETAG&&!req.headers.has('Range'))return new Response(null,{status:304,headers:h});
  const range=mediaRange(req.headers.get('If-Range')&&req.headers.get('If-Range')!==ETAG?null:req.headers.get('Range'));if(!range){h.set('Content-Range','bytes */'+media.size);return new Response(null,{status:416,headers:h})}
  h.set('Content-Length',String(range.end-range.start+1));if(range.partial)h.set('Content-Range',`bytes ${range.start}-${range.end}/${media.size}`);if(req.method==='HEAD')return new Response(null,{status:range.partial?206:200,headers:h});
  let offset=0,i=0;while(i<media.parts.length&&offset+media.parts[i].size<=range.start){offset+=media.parts[i].size;i++}
  const stream=new ReadableStream({async pull(controller){if(i>=media.parts.length||offset>range.end){controller.close();return}const part=media.parts[i++],start=Math.max(0,range.start-offset),end=Math.min(part.size-1,range.end-offset);const dest=new URL(part.path,u.origin);const r=await env.STATIC.fetch(new Request(dest,{method:'GET'}));if(!r.ok)throw Error('Media asset unavailable');const bytes=new Uint8Array(await r.arrayBuffer());if(bytes.length!==part.size)throw Error('Media part integrity');controller.enqueue(bytes.subarray(start,end+1));offset+=part.size;if(offset>range.end)controller.close()}});return new Response(stream,{status:range.partial?206:200,headers:h})
 }
 // /sandbox/ currently provides a machine-readable service descriptor; browsers obtain the actual workbench page.
 if(['/sandbox/','/sandbox'].includes(u.pathname)&&!isHTML(req))return null;
 const path=assetRoutes[u.pathname];if(!path)return null;
 const dest=new URL(path,u.origin);const h=new Headers();for(const k of ['Accept','If-None-Match','Range','If-Range','If-Modified-Since'])if(req.headers.has(k))h.set(k,req.headers.get(k));
 const r=await env.STATIC.fetch(new Request(dest,{method:req.method,headers:h}));if(r.status===404)return null;
 const hh=new Headers(r.headers);hh.set('X-Content-Type-Options','nosniff');hh.set('Referrer-Policy','strict-origin-when-cross-origin');if(path.endsWith('.html')){hh.set('Cache-Control','no-store');hh.set('X-Node-Presentation','canonical-git-assets')}
 return new Response(r.body,{status:r.status,headers:hh});
}
