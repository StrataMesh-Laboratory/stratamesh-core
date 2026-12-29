import pathlib,sys,hashlib,shutil,tempfile,json,subprocess,re
from intro_media import stage_intro,write_routes,CHUNK,VIDEO_PATHS,POSTER_PATHS,LANDINGS,sha
ROOT=pathlib.Path(__import__('os').environ['NODE_INTRO_FIXTURE_ROOT'])
THIS=pathlib.Path(__file__).parent
OUT=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else tempfile.mkdtemp(prefix='node-intro-test-'))
if not len(sys.argv)>1: OUT.rmdir()
assert not OUT.exists(),('test output already exists',OUT)
OUT.mkdir(parents=True);assets=OUT/'site-assets';shutil.copytree(ROOT/'site-assets',assets)
before={str(p.relative_to(assets)):sha(p.read_bytes()) for p in assets.rglob('*') if p.is_file()}
inputs={};fixture={}
for kind,size,seed in [('desktop',CHUNK*2+73,17),('portrait',CHUNK*3+149,83)]:
 video=OUT/(kind+'.mp4');poster=OUT/(kind+'.jpg');b=bytes((i*37+seed)%256 for i in range(size));q=bytes((i*53+seed)%256 for i in range(1200+seed));video.write_bytes(b);poster.write_bytes(q);inputs[kind]=(video,poster);fixture[kind]={'video_sha256':sha(b),'poster_sha256':sha(q)}
res=stage_intro(assets,inputs,validate=False);m=res['media'];assert m['version']==2;assert len(set(x['sha256'] for x in m['variants'].values()))==2
for kind in inputs:
 v=m['variants'][VIDEO_PATHS[kind]];p=m['posters'][POSTER_PATHS[kind]];assert (assets/POSTER_PATHS[kind][1:]).read_bytes()==inputs[kind][1].read_bytes();assert not (assets/VIDEO_PATHS[kind][1:]).exists();assert b''.join((assets/x['path'][1:]).read_bytes() for x in v['parts'])==inputs[kind][0].read_bytes();assert all(x['size']<=CHUNK and sha((assets/x['path'][1:]).read_bytes())==x['sha256'] for x in v['parts']);assert v['sha256']==fixture[kind]['video_sha256'] and p['sha256']==fixture[kind]['poster_sha256']
assert len(list((assets/'_node_media').iterdir()))==7 # 3 desktop +4 portrait, stale removed
changed={str(p.relative_to(assets)) for p in assets.rglob('*') if p.is_file() and sha(p.read_bytes())!=before.get(str(p.relative_to(assets)))};assert all(x.startswith('_node_media/') or x in LANDINGS or '/'+x in POSTER_PATHS.values() for x in changed),changed
assert all(x['only_url_revision'] for x in res['landing_receipt']); for_repeat=stage_intro(assets,inputs,validate=False);assert for_repeat['media']==m and all(x['before_sha256']==x['after_sha256'] for x in for_repeat['landing_receipt'])
try:stage_intro(assets,{'desktop':inputs['desktop'],'portrait':inputs['desktop']},validate=False);raise AssertionError('identical inputs accepted')
except AssertionError as e:assert 'must differ' in str(e)
write_routes(ROOT/'asset-routes.mjs',OUT/'asset-routes.mjs',m);shutil.copyfile(THIS/'public-assets.mjs',OUT/'public-assets.mjs');(OUT/'media.json').write_text(json.dumps(m));(OUT/'fixture-receipt.json').write_text(json.dumps({'fixtures':fixture,'landings':res['landing_receipt'],'files_changed':sorted(changed),'parts':{k:len(v['parts']) for k,v in m['variants'].items()}},indent=2));print('PASS 2 distinct variant/video+poster exact bytes, all 7 chunks integrity, 5 unchanged landing mechanisms, stale chunk removal, idempotency, same-byte reject, no unrelated file changes/routes changes')
