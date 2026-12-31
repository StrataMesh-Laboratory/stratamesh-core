"""Offline regression tests for the actual desk-tick entry point (no network)."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "bin" / "desk-tick.py"
spec = importlib.util.spec_from_file_location("desk_tick", SCRIPT)
desk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(desk)
ROOT = desk.ORIGIN
JSON = {"Content-Type": "application/json"}
EDGE = ROOT + "/edge/health"
FOG = ROOT + "/fog/health"
ORIGIN = ROOT + "/api-fog/v1/origin"

class CanonicalDeskTick(unittest.TestCase):
    def validate(self, url, body, status=200, final=None, headers=None):
        return desk.validate_response(url, final or url, status, headers or JSON, json.dumps(body).encode())

    def test_only_canonical_requests(self):
        self.assertTrue(all(u.startswith(ROOT + "/") for u in desk.HEALTH))
        self.assertFalse(any("calhegasmorais" in u or u.endswith("/status/status") for u in desk.HEALTH))
        self.assertEqual(len(desk.HEALTH), len(set(desk.HEALTH)))
        self.assertIn("gossip /have", desk.UNMAPPED)
        self.assertIn("fund /health", desk.UNMAPPED)

    def test_retired_host_is_not_requested(self):
        with patch.object(desk.urllib.request, "build_opener", side_effect=AssertionError("network")):
            self.assertFalse(desk.fetch("https://edge.calhegasmorais.pt/health")["ok"])

    def test_redirect_is_never_followed(self):
        self.assertIsNone(desk.NoRedirect().redirect_request(None, None, 301, None, {}, ROOT + "/"))
        r = desk.validate_response(EDGE, ROOT + "/", 200, {"Content-Type":"text/html"}, b"<html>Spencer-Morais Node</html>")
        self.assertFalse(r["ok"])
        self.assertEqual(r["final_url"], ROOT + "/")

    def test_http_301_is_not_health(self):
        self.assertFalse(self.validate(EDGE, {}, status=301)["ok"])

    def test_html_200_is_not_health(self):
        self.assertFalse(desk.validate_response(EDGE, EDGE, 200, {"Content-Type":"text/html"}, b"<html>ok</html>")["ok"])

    def test_wrong_service_is_not_health(self):
        self.assertFalse(self.validate(EDGE, {"status":"ok","service":"stratamesh-gossip","node_id":"EDGE-GROK-CMN-001"})["ok"])

    def test_wrong_node_is_not_health(self):
        self.assertFalse(self.validate(EDGE, {"status":"ok","service":"stratamesh-edge-grok","node_id":"other"})["ok"])

    def test_exact_edge_contract_reachable_not_membership(self):
        r = self.validate(EDGE, {"status":"ok","service":"stratamesh-edge-grok","node_id":"EDGE-GROK-CMN-001","mesh_member":None})
        self.assertTrue(r["ok"])
        self.assertIn("not physical or mesh proof", r["observation"])

    def test_origin_530_in_200_is_unavailable(self):
        r = self.validate(ORIGIN, {"ok":False,"http":530,"source":desk.ORIGIN_SOURCE,"origin":None}, headers={**JSON,"X-Node-Mesh-Observation":"canonical-read-only"})
        self.assertFalse(r["ok"])
        self.assertEqual(r["http"], 200)
        self.assertEqual(r["upstream_http"], 530)

    def test_origin_requires_source_and_marker(self):
        body = {"ok":True,"http":200,"source":desk.ORIGIN_SOURCE,"origin":"macbook"}
        self.assertFalse(self.validate(ORIGIN, body)["ok"])
        self.assertTrue(self.validate(ORIGIN, body, headers={**JSON,"X-Node-Mesh-Observation":"canonical-read-only"})["ok"])
        self.assertFalse(self.validate(ORIGIN, {**body,"source":"https://other.invalid"}, headers={**JSON,"X-Node-Mesh-Observation":"canonical-read-only"})["ok"])

    def test_document_is_not_fund_health(self):
        url = ROOT + "/fund/api/v1/lab-progress"
        self.assertFalse(self.validate(url, {"ok":True})["ok"])
        r = self.validate(url, {"schema":"desk.lab.progress.v1","version":"0.6.0-lab"})
        self.assertTrue(r["ok"])
        self.assertEqual(r["kind"], "document")
        self.assertIn("not Fund health", r["observation"])

    def test_unknown_json_and_oversize(self):
        self.assertFalse(self.validate(EDGE, [])["ok"])
        self.assertFalse(desk.validate_response(EDGE, EDGE, 200, JSON, b"x"*(desk.MAX_BODY+1))["ok"])

    def test_entrypoint_holds_not_false_green_or_extra_requests(self):
        def fake(url):
            if url == ORIGIN:
                return self.validate(ORIGIN, {"ok":False,"http":530})
            if url == FOG:
                return self.validate(FOG, {"status":"ok","node_id":"FOG-NODE-PT-CM-001","version":"0.3.0","n":1,"mesh_member":False})
            return {"url":url,"ok":True,"http":200,"kind":desk.ROUTES[url.removeprefix(ROOT)]["kind"],"final_url":url}
        with TemporaryDirectory() as d, patch.dict(os.environ, {"DESK_TICK_OUT":d,"GITHUB_OUTPUT":d+"/gha","GITHUB_STEP_SUMMARY":d+"/summary"}), patch.object(desk,"fetch",side_effect=fake) as f, patch.object(desk,"_secret",return_value=""), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(desk.main(),0)
            report = json.loads((Path(d)/"desk-tick.json").read_text())
            self.assertFalse(report["ok"])
            self.assertFalse(report["mesh_membership_verified"])
            self.assertEqual(report["n_unmapped"],3)
            self.assertEqual(f.call_count,len(desk.HEALTH))
            self.assertEqual(sum(c.args==(FOG,) for c in f.call_args_list),1)
            self.assertIn("hold=true", (Path(d)/"gha").read_text())
            self.assertIn("200 / 530", (Path(d)/"desk-tick.md").read_text())

if __name__ == "__main__":
    unittest.main()
