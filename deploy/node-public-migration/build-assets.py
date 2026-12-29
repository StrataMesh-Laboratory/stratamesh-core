import pathlib,shutil,re,json,hashlib,base64,mimetypes,argparse
from intro_media import stage_intro,write_routes
ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True,type=pathlib.Path);ap.add_argument('--out',required=True,type=pathlib.Path);ap.add_argument('--style',required=True,type=pathlib.Path);ap.add_argument('--texture-source',required=True,type=pathlib.Path);ap.add_argument('--texture-provenance',required=True,type=pathlib.Path);ap.add_argument('--intro-desktop',required=True,type=pathlib.Path);ap.add_argument('--intro-portrait',required=True,type=pathlib.Path);ap.add_argument('--poster-desktop',required=True,type=pathlib.Path);ap.add_argument('--poster-portrait',required=True,type=pathlib.Path);ap.add_argument('--routes-template',required=True,type=pathlib.Path);args=ap.parse_args();root=args.repo.resolve();out=args.out.resolve();src=root/'frontend';dst=out/'site-assets';dst.mkdir(parents=True,exist_ok=True)
N='https://node.spencer-morais.pt';paths={'status':'/status','fog':'/fog','edge':'/edge','api-edge':'/api-edge','api.edge':'/api-edge','academy':'/academy','gossip':'/gossip','origin':'/origin','fund':'/fund','sandbox':'/sandbox','aiops':'/aiops','auth':'/auth','dashboard':'','api-fog':'/api-fog','mw':'/mw','deomail':'/deomail','eni':'/eni','forum':'/forum'}
# Only host-qualified references; preserve plain legal names, persisted identifiers, encoded keys, and provider-independent assets.
maprev={'stratamesh-token':'/token','stratamesh-holons':'/holons','stratamesh-acb':'/acb','stratamesh-agora':'/agora','stratamesh-dag':'/dag','stratamesh-republic':'/republic','stratamesh-consensus':'/consensus','stratamesh-poc':'/poc','stratamesh-aiops':'/aiops','stratamesh-status':'/status','stratamesh-academy':'/academy','stratamesh-gossip':'/gossip','stratamesh-edge-api':'/api-edge','stratamesh-edge-grok':'/edge','stratamesh-sandbox':'/sandbox','stratamesh-orchestrator':'/orchestrator','stratamesh-auth':'/auth','stratamesh-origin-archive':'/origin','stratamesh-fund':'/fund','stratamesh-ipfs':'/ipfs','stratamesh-realms':'/realms','stratamesh-worlds':'/worlds','stratamesh-eni':'/eni'}
changes=[]
for f in src.rglob('*'):
 if not f.is_file():continue
 rel=f.relative_to(src)
 if rel.parts[0]=='functions' or rel.name in ('_routes.json','_redirects','_headers','.gitkeep') or rel.suffix.lower() not in ('.html','.js','.json','.png','.ico','.svg','.webmanifest','.jpg','.mp4','.txt','.css'):continue
 o=dst/rel;o.parent.mkdir(parents=True,exist_ok=True);b=f.read_bytes();s=None
 if rel.suffix in ('.html','.js','.json','.webmanifest') and rel.parts[0]!='vendor':
  s=b.decode('utf-8');old=s
  for h,pp in sorted(paths.items(),key=lambda x:-len(x[0])):
   s=s.replace('https://'+h+'.calhegasmorais.pt',N+pp)
  s=s.replace('https://calhegasmorais.pt',N).replace('https://www.calhegasmorais.pt',N)
  for h,pp in maprev.items():s=s.replace('https://'+h+'.stratamesh.workers.dev',N+pp)
  s=s.replace(N+'/edge/api/',N+'/api-edge/').replace(N+'/edge/api"',N+'/api-edge"').replace(N+'/sandbox/sandbox',N+'/sandbox').replace(N+'/sandbox/gnu-atelier.html',N+'/gnu-atelier.html').replace(N+'/status/status',N+'/status/')
  if rel.suffix=='.html':s=s.replace('</head>','<link rel="stylesheet" href="/assets/casa-node.css"/>\n</head>',1)
  # Replace the old five live probes in the landing with one authoritative aggregate, with no synthetic status claims.
  if str(rel) in ('index.html','en/index.html','pt/index.html','landing-pt.html','landing-en.html'):
   pat=r'\(async function\(\)\{\s*var box=document\.getElementById\(\x27livePills\x27\);.*?\}\)\(\);'
   new="""(async function(){const box=document.getElementById('livePills'),meta=document.getElementById('liveMeta');if(!box)return;function pill(label,value){const e=document.createElement('span');e.className='pill '+(value===true?'ok':value===false?'err':'');e.textContent=label+' '+(value===true?'OK':value===false?'—':'?');return e}try{const r=await fetch('/status/',{headers:{Accept:'application/json'}});if(!r.ok)throw Error('status');const d=await r.json();box.replaceChildren(pill('status',true),pill('fog',typeof d.upstream?.fog==='boolean'?d.upstream.fog:undefined),pill('gossip',typeof d.spa?.aligned_with_gossip==='boolean'?d.spa.aligned_with_gossip:undefined),pill('edge',undefined),pill('academy',undefined));if(meta)meta.textContent=[d.version||'status',d.spa?.total!==undefined?'n='+d.spa.total:'',typeof d.spa?.mesh_member==='boolean'?'mesh_member='+d.spa.mesh_member:'',d.timestamp||''].filter(Boolean).join(' · ')}catch(_){box.replaceChildren(pill('status',false));if(meta)meta.textContent=''}})();"""
   s,n=re.subn(pat,lambda _:new,s,count=1,flags=re.S);assert n==1,rel
  assert old.count('André Manuel Calhegas Morais')==s.count('André Manuel Calhegas Morais'),rel
  if s!=old:changes.append(str(rel));b=s.encode()
 o.write_bytes(b)
# Existing public static os bundle included but not routed until generated source can be rebuilt and API validated.
for f in (root/'os-spa').rglob('*'):
 if f.is_file():
  o=dst/'os'/f.relative_to(root/'os-spa');o.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,o)
# Keep source actual CSS from Casa-styled network patch.
css=args.style.read_text().split('=`',1)[1].rsplit('`;',1)[0];(dst/'assets/casa-node.css').write_text(css)
# Resolve root asset URLs from legacy frontend's assets directory.
for n in ('favicon.ico','favicon-32.png','favicon.svg','apple-touch-icon.png'):
 if (dst/'assets'/n).is_file():shutil.copyfile(dst/'assets'/n,dst/n)
# Additional public host aliases from the second current-source scan.
for p in dst.rglob('*.html'):
 s=p.read_text();t=s
 for a,b in {'stratamesh-iot':'/iot','stratamesh-sca-ml':'/sca-ml','stratamesh-dao':'/dao','stratamesh-gate':'/gate','stratamesh-spa':''}.items():t=t.replace('https://'+a+'.stratamesh.workers.dev',N+b)
 if s!=t:p.write_text(t)
# Presentation-only institutional naming: preserve legal names, registered mailboxes,
# protocol IDs, AUTH cookie domains, origin allowlists and terms version.
for rel in ('portal-en.html','portal-pt.html','dashboard.html','en/portal.html','en/dashboard.html'):
 p=dst/rel;s=p.read_text();s=s.replace('I accept the Calhegas Morais Node terms and conditions (version node-1.0).','I accept the Spencer-Morais Node terms and conditions (version node-1.0).').replace('Aceito os termos e condições do Nó Calhegas Morais (versão node-1.0).','Aceito os termos e condições do Spencer-Morais Node (versão node-1.0).');p.write_text(s)
p=dst/'eni.html';s=p.read_text()
old=s
for a in ('Nó Fog Calhegas Morais','Nó Calhegas Morais','Calhegas Morais Fog Node','Calhegas Morais Node'):s=s.replace(a,'Spencer-Morais Node')
s=s.replace('nó de referência Calhegas Morais','nó de referência Spencer-Morais').replace('Calhegas Morais reference node','Spencer-Morais reference node')
s=re.sub(r'(?<![@\w.-])eni\.calhegasmorais\.pt','node.spencer-morais.pt/eni/',s)
s=re.sub(r'(?<![@\w.-])calhegasmorais\.pt','node.spencer-morais.pt',s)
assert s.count('André Manuel Calhegas Morais')==old.count('André Manuel Calhegas Morais') and s.count('geral@eni.calhegasmorais.pt')==old.count('geral@eni.calhegasmorais.pt')
p.write_text(s)
for rel,a,b in [('sandbox.html','Sandbox StrataMesh — sessão da conta em sandbox.calhegasmorais.pt.','Sandbox StrataMesh — interface de sessão em node.spencer-morais.pt/sandbox/.'),('en/sandbox.html','StrataMesh sandbox — account session on sandbox.calhegasmorais.pt.','StrataMesh sandbox — session interface on node.spencer-morais.pt/sandbox/.'),('gnu-atelier.html','(location.host || "sandbox.calhegasmorais.pt") + " · "','(location.host || "node.spencer-morais.pt") + " · "')]:
 p=dst/rel;s=p.read_text();assert s.count(a)+s.count(b)==1,(rel,s.count(a),s.count(b));p.write_text(s.replace(a,b))
# Stage two independently rendered native introductions, versioned by their exact bytes.
intro=stage_intro(dst,{'desktop':(args.intro_desktop,args.poster_desktop),'portrait':(args.intro_portrait,args.poster_portrait)})
(out/'media.json').write_text(json.dumps(intro['media'],sort_keys=True));(out/'intro-landing-receipt.json').write_text(json.dumps(intro['landing_receipt'],indent=2));write_routes(args.routes_template,out/'asset-routes.mjs',intro['media'])
# Restore the nine original public OS textures, never the incomplete OS runtime.
expected=json.loads(args.texture_provenance.read_text())
assert len(expected)==9
for route,v in expected.items():
 assert route.startswith('/os/tex/') and pathlib.PurePosixPath(route).name==route.removeprefix('/os/tex/')
 f=args.texture_source/pathlib.PurePosixPath(route).name
 b=f.read_bytes();assert len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256'] and hashlib.md5(b).hexdigest()==v['md5']
 o=dst/route[1:];o.parent.mkdir(parents=True,exist_ok=True);o.write_bytes(b)
manifest={};meta={}
for f in dst.rglob('*'):
 if not f.is_file():continue
 rel='/'+f.relative_to(dst).as_posix();b=f.read_bytes();ext=f.suffix[1:];h=hashlib.sha256(base64.b64encode(b)+ext.encode()).hexdigest()[:32];manifest[rel]={'hash':h,'size':len(b)};meta.setdefault(h,{'path':str(f),'size':len(b),'content_type':mimetypes.guess_type(f.name)[0] or 'application/octet-stream'})
(out/'asset-manifest.json').write_text(json.dumps(manifest,sort_keys=True));(out/'asset-hashes.json').write_text(json.dumps(meta,sort_keys=True));print('files',len(manifest),'unique',len(meta),'total',sum(x['size']for x in manifest.values()),'unique bytes',sum(x['size']for x in meta.values()),'changed',len(changes))
