import importlib.util
import json
import pathlib
import unittest
from io import BytesIO
s=importlib.util.spec_from_file_location('watch',pathlib.Path(__file__).with_name('origin-fallback-watch.py'));w=importlib.util.module_from_spec(s);s.loader.exec_module(w)
class Reply:
 def __init__(self,j,status=200,header=True): self.status=status;self.headers={'X-Node-Mesh-Observation':'canonical-read-only'} if header else {};self.raw=BytesIO(json.dumps(j).encode())
 def __enter__(self):return self
 def __exit__(self,*a):pass
 def read(self,n):return self.raw.read(n)
class Fake:
 def __init__(self,r):self.r=r
 def open(self,req,timeout):assert req.full_url==w.PUBLIC;assert not req.has_header('Authorization');assert not req.has_header('Cookie');return self.r
class Test(unittest.TestCase):
 def check(self,j,expected,status=200,header=True):self.assertEqual(w.probe(Fake(Reply(j,status,header)))['observation'],expected)
 def test_healthy(self):self.check({'ok':True,'origin':'macbook','source':w.SOURCE,'http':200},'reachable')
 def test_actual_down(self):self.check({'ok':False,'source':w.SOURCE,'http':530},'endpoint_unavailable')
 def test_noncanonical(self):self.check({'ok':True,'origin':'macbook','source':'wrong'},'unknown')
 def test_no_header(self):self.check({'ok':True,'origin':'macbook','source':w.SOURCE},'unknown',header=False)
 def test_down_no_proof(self):self.check({'ok':False,'source':w.SOURCE,'http':0},'unknown')
 def test_200_unknown(self):self.check({'ok':True,'origin':'session','source':w.SOURCE},'unknown')
 def test_bad_status(self):self.check({'ok':True,'origin':'macbook','source':w.SOURCE},'unknown',status=503)
if __name__=='__main__':unittest.main()
