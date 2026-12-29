"""Public presentation check; not AUTH/security acceptance."""
import json,re,sys,pathlib,hashlib
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'site-assets')
manifest=json.load(open('asset-manifest.json'))
old_brand=re.compile(r'(?i)\b(?:Nó(?: Fog)? Calhegas Morais|Calhegas Morais(?: Fog)? Node|Calhegas Morais reference node)\b')
legacy_url=re.compile(r'https?://[\w.-]*calhegasmorais\.pt',re.I)
count=0
for route,v in manifest.items():
 if not route.endswith('.html') or route.startswith('/os/'):continue
 b=(root/route[1:]).read_bytes();s=b.decode()
 assert 'casa-node.css' in s,route
 assert not old_brand.search(s),route
 assert not legacy_url.search(s),route
 assert len(b)==v['size'],route
 count+=1
eni=(root/'eni.html').read_text()
assert 'André Manuel Calhegas Morais' in eni and 'FOG-NODE-PT-CM-001' in eni
assert 'geral@eni.calhegasmorais.pt' in eni
for rel in ('portal-en.html','portal-pt.html','dashboard.html','en/portal.html','en/dashboard.html'):
 s=(root/rel).read_text();assert 'Spencer-Morais Node terms and conditions (version node-1.0)' in s
 assert 'Spencer-Morais Node (versão node-1.0)' in s
print(f'{count}/{count} public HTML source pages: Casa CSS and no former presentation branding/legacy absolute URLs; legal identity and consent version preserved')
