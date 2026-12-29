#!/usr/bin/env python3
"""Read-only canonical Fog observation. No DNS, lease write, or authority transfer."""
from __future__ import annotations
import json
import os
from pathlib import Path
from urllib.request import HTTPRedirectHandler, Request, build_opener

PUBLIC = "https://node.spencer-morais.pt/api-fog/v1/origin"
SOURCE = "https://fog-origin.spencer-morais.pt/health"
UA = "Mozilla/5.0 (compatible; StrataMesh-origin-fallback-watch/2)"
MAX_BODY = 64 * 1024
OUT = Path(os.environ.get("GITHUB_OUTPUT") or "/dev/null")
MD = Path("origin-fallback.md")

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def probe(opener=None) -> dict:
    try:
        # Fixed canonical URL only; no override, redirects, credentials or arbitrary hosts.
        request = Request(PUBLIC, headers={"User-Agent": UA, "Accept": "application/json"})
        with (opener or build_opener(NoRedirect())).open(request, timeout=12) as r:
            raw = r.read(MAX_BODY + 1)
            if r.status != 200 or len(raw) > MAX_BODY:
                return {"observation": "unknown", "http": r.status}
            data = json.loads(raw)
            if (not isinstance(data, dict) or data.get("source") != SOURCE
                or r.headers.get("X-Node-Mesh-Observation") != "canonical-read-only"):
                return {"observation": "unknown", "http": r.status}
            if data.get("ok") is True and data.get("origin") == "macbook":
                return {"observation": "reachable", "http": r.status, "origin": "macbook",
                        "upstream_http": data.get("http"), "observed_at": data.get("timestamp")}
            if data.get("ok") is False and data.get("http") in (502,503,504,530):
                return {"observation": "endpoint_unavailable", "http": r.status,
                        "upstream_http": data.get("http"), "observed_at": data.get("timestamp")}
            return {"observation": "unknown", "http": r.status, "upstream_http": data.get("http")}
    except Exception as e:
        return {"observation": "unknown", "error": type(e).__name__}

def write_output(k: str, v: str) -> None:
    with OUT.open("a", encoding="utf-8") as fh:
        fh.write(f"{k}={v}\n")

def main() -> int:
    p = probe()
    dark = p["observation"] == "endpoint_unavailable"
    print(json.dumps({"canonical": PUBLIC, "observation": p, "dark": dark, "fallback": False}, indent=2))
    write_output("origin", p.get("origin", "unknown"))
    write_output("dark", "true" if dark else "false")
    write_output("fallback", "false")
    if dark:
        MD.write_text(
            "## origin-fallback watch\n\n"
            f"The canonical Fog observation at `{PUBLIC}` confirms endpoint unavailability; "
            "this is not proof of physical host failure, standby activation, or a custody transfer.\n\n"
            f"```json\n{json.dumps(p, indent=2)}\n```\n\n"
            "Read-only observation. No DNS or lease action is requested by this watcher.\n",
            encoding="utf-8",
        )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
