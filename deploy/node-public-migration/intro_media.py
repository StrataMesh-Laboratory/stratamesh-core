"""Variant-aware intro asset staging. No transcoding, network, deployment, or authority access.
Input files must be authorized native video/poster outputs. Public routes remain unchanged.
"""
from __future__ import annotations
import hashlib,json,pathlib,re,struct,subprocess
CHUNK=262144
VIDEO_PATHS={'desktop':'/video/stratamesh-lab.mp4','portrait':'/video/stratamesh-lab-portrait.mp4'}
POSTER_PATHS={'desktop':'/video/stratamesh-lab.jpg','portrait':'/video/stratamesh-lab-portrait.jpg'}
LANDINGS=('index.html','en/index.html','pt/index.html','landing-pt.html','landing-en.html')
RATIOS={'desktop':(16,9),'portrait':(9,16)}
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def probe(path:pathlib.Path)->dict:
 result=subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)],check=True,capture_output=True,text=True)
 d=json.loads(result.stdout);return d

def faststart_mp4(b:bytes)->bool:
 """Check top-level MP4 atoms; reject malformed sizes or missing moov/mdat."""
 pos=0;seen=[]
 while pos<len(b):
  if len(b)-pos<8:return False
  size,typ=struct.unpack_from('>I4s',b,pos);header=8
  if size==1:
   if len(b)-pos<16:return False
   size=struct.unpack_from('>Q',b,pos+8)[0];header=16
  elif size==0:size=len(b)-pos
  if size<header or pos+size>len(b):return False
  seen.append(typ);pos+=size
 return bool(seen and seen[0]==b'ftyp' and b'moov' in seen and b'mdat' in seen and seen.index(b'moov')<seen.index(b'mdat'))

def validate_render(file:pathlib.Path,poster:pathlib.Path,variant:str)->dict:
 ratio=RATIOS[variant];meta=probe(file);streams=[s for s in meta['streams'] if s.get('codec_type')=='video'];assert len(streams)==1,(variant,'require one video stream');v=streams[0]
 w,h=int(v['width']),int(v['height']);assert v['codec_name']=='h264' and v.get('pix_fmt')=='yuv420p',(variant,'require h264 yuv420p',v.get('codec_name'),v.get('pix_fmt'));assert w>0 and h>0 and not(w%2 or h%2) and w*ratio[1]==h*ratio[0],(variant,'wrong native aspect',w,h)
 rotations=[v.get('tags',{}).get('rotate',0)]+[x.get('rotation',0) for x in v.get('side_data_list',[]) if 'rotation' in x];assert all(float(x)==0 for x in rotations),(variant,'rotation metadata not permitted',rotations)
 dur=float(meta['format']['duration']);assert dur>0,(variant,'invalid duration');assert 'mp4' in meta['format'].get('format_name',''),(variant,'require mp4 container');assert faststart_mp4(file.read_bytes()),(variant,'MP4 faststart required (moov before mdat)')
 p=probe(poster);pv=[s for s in p['streams'] if s.get('codec_type')=='video'];assert len(pv)==1 and pv[0].get('codec_name')=='mjpeg' and poster.read_bytes().startswith(b'\xff\xd8'),(variant,'require JPEG poster');pw,ph=int(pv[0]['width']),int(pv[0]['height']);assert pw>0 and ph>0 and pw*ratio[1]==ph*ratio[0],(variant,'poster aspect mismatch',pw,ph)
 return {'width':w,'height':h,'duration_seconds':dur,'codec':'h264','pixel_format':'yuv420p','poster_width':pw,'poster_height':ph}

def split_variant(dst:pathlib.Path,b:bytes,meta:dict|None=None)->dict:
 assert b,'zero-length intro media';digest=sha(b);folder=dst/'_node_media';folder.mkdir(exist_ok=True,parents=True);pieces=[]
 for index,offset in enumerate(range(0,len(b),CHUNK)):
  part=b[offset:offset+CHUNK];rel=f'/_node_media/{digest[:16]}-{index:02}.bin';p=dst/rel[1:]
  if p.exists():assert p.read_bytes()==part,('digest-prefix collision',rel)
  else:p.write_bytes(part)
  pieces.append({'path':rel,'size':len(part),'sha256':sha(part)})
 assert b==b''.join((dst/p['path'][1:]).read_bytes() for p in pieces)
 return {'size':len(b),'sha256':digest,'parts':pieces,**(meta or {})}

def patch_landing_urls(dst:pathlib.Path,media:dict)->list[dict]:
 """Only add per-content revision queries; no behavior, controls or page-content changes."""
 urls={**media['variants'],**media['posters']};receipt=[]
 for rel in LANDINGS:
  p=dst/rel;before=p.read_bytes();s=before.decode('utf-8');after=s
  for path,desc in urls.items():
   # Idempotent replacement of exact quoted path (possibly with our own prior revision).
   rx=re.compile(r'(["\'])'+re.escape(path)+r'(?:\?v=[0-9a-f]{64})?\1')
   after,n=rx.subn(lambda m:m.group(1)+path+'?v='+desc['sha256']+m.group(1),after)
   assert n==1,(rel,path,n)
  # Support archived fixtures and the current audible player; never modify controls.
  controls=['v.muted=true;','var portrait=window.matchMedia(']
  controls+=(['v.addEventListener("ended",done)','playSound(false);'] if 'playSound(false);' in s else ['v.addEventListener("ended", done)'])
  assert all(after.count(x)==s.count(x)==1 for x in controls)
  # Prove normalization back to prior URL values is byte-exact apart from revision query.
  norm=lambda x:re.sub(r'(/video/stratamesh-lab(?:-portrait)?\.(?:mp4|jpg))\?v=[0-9a-f]{64}',r'\1',x)
  assert norm(after)==norm(s),(rel,'non-URL change')
  p.write_text(after,encoding='utf-8');receipt.append({'path':'/'+rel,'before_sha256':sha(before),'after_sha256':sha(after.encode()),'only_url_revision':True})
 return receipt

def stage_intro(dst:pathlib.Path,inputs:dict,*,validate:bool=True)->dict:
 variants={};posters={};bodies={};poster_bodies={};metadata={}
 for kind in RATIOS:
  vf,pf=map(pathlib.Path,inputs[kind]);bodies[kind]=vf.read_bytes();poster_bodies[kind]=pf.read_bytes();assert bodies[kind] and poster_bodies[kind],(kind,'empty input');metadata[kind]=validate_render(vf,pf,kind) if validate else {}
 assert sha(bodies['desktop'])!=sha(bodies['portrait']),'desktop and portrait video must differ'
 assert sha(poster_bodies['desktop'])!=sha(poster_bodies['portrait']),'desktop and portrait posters must differ'
 if validate:assert abs(metadata['desktop']['duration_seconds']-metadata['portrait']['duration_seconds'])<=.1,('variant duration mismatch',metadata)
 # Build the new content-addressed chunks before deleting stale chunks; do not touch unrelated files.
 for kind in RATIOS:
  vpath=VIDEO_PATHS[kind];ppath=POSTER_PATHS[kind];meta=metadata[kind];variants[vpath]=split_variant(dst,bodies[kind],{**meta,'poster':ppath,'variant':kind});p=dst/ppath[1:];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(poster_bodies[kind]);posters[ppath]={'size':len(poster_bodies[kind]),'sha256':sha(poster_bodies[kind]),'variant':kind,**({'width':meta['poster_width'],'height':meta['poster_height']} if validate else {})};v=dst/vpath[1:]
  if v.exists():v.unlink() # only explicit direct MP4 asset names; public worker reconstructs them
 keep={p['path'].split('/')[-1] for v in variants.values() for p in v['parts']}
 for p in (dst/'_node_media').iterdir():
  if p.is_file() and re.fullmatch(r'[0-9a-f]{16}-\d+\.bin',p.name) and p.name not in keep:p.unlink()
 media={'version':2,'variants':variants,'posters':posters};receipt=patch_landing_urls(dst,media)
 return {'media':media,'landing_receipt':receipt}

def write_routes(template:pathlib.Path,dest:pathlib.Path,media:dict)->None:
 s=template.read_text();new,n=re.subn(r'(?m)^export const media=Object\.freeze\(.*?\);\s*$',lambda _:'export const media=Object.freeze('+json.dumps(media,separators=(',',':'),ensure_ascii=False)+');',s)
 assert n==1,'media export not found';assert new.split('export const media=')[0]==s.split('export const media=')[0],'asset routes changed';dest.write_text(new+'\n')
