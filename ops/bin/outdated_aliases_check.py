#!/usr/bin/env python3
"""Check canonical public presentation without deploying, writing or inventing topology."""
import json
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urlparse
from pathlib import Path

BASE = "https://node.spencer-morais.pt"
HTML = ("/", "/en/", "/roadmap/", "/en/roadmap/", "/fog-stack/", "/fog-appliance/", "/fog-infrastructure/", "/clp/")
HEALTH = ("/edge/health", "/gossip/health", "/academy/health", "/api-fog/v1/origin")
MAX_BYTES = 2_000_000

class Canonical(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() != "link": return
        a = dict(attrs)
        if "canonical" in (a.get("rel") or "").lower().split():
            self.links.append(a.get("href"))

def fetch(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "StrataMesh-Node-Alias-CI", "Accept": "application/json, text/html"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.read(MAX_BYTES + 1), r.geturl(), r.headers.get("Content-Type","")
    except urllib.error.HTTPError as e:
        return e.code, e.read(MAX_BYTES + 1), e.geturl(), e.headers.get("Content-Type","")

def inspect(path, kind, status, raw, final, content_type):
    row = {"path": path, "kind": kind, "http": status, "canonical_host": urlparse(final).netloc == urlparse(BASE).netloc}
    if not row["canonical_host"] or len(raw)>MAX_BYTES:
        row["alias_outdated"] = True
        row["reason"] = "noncanonical_redirect_or_oversize"
        return row
    if kind == "html":
        if status != 200 or "text/html" not in content_type.lower():
            row.update(alias_outdated=True,reason="unavailable_or_not_html")
            return row
        text = raw.decode("utf-8","replace")
        parser = Canonical(); parser.feed(text)
        if "Laboratório em manutenção" in text or "Laboratory under maintenance" in text:
            row.update(alias_outdated=True,reason="maintenance_document")
        elif path in ("/","/en/") and BASE + path not in parser.links:
            row.update(alias_outdated=True,reason="canonical_link_mismatch")
        elif parser.links and any(urlparse(link or "").netloc not in ("",urlparse(BASE).netloc) for link in parser.links):
            row.update(alias_outdated=True,reason="external_canonical")
        else:
            row["alias_outdated"] = False
        return row
    if status != 200:
        row.update(operational="unavailable",alias_outdated=False)
        return row
    try:
        data = json.loads(raw)
        if not isinstance(data,dict): raise ValueError("not object")
    except (ValueError,TypeError):
        row.update(alias_outdated=True,operational="unverified",reason="health_not_json")
        return row
    row["alias_outdated"] = False
    row["operational"] = "available" if data.get("ok") is True or data.get("status") == "ok" else "degraded_or_unverified"
    return row

def main():
    rows=[]
    for kind,paths in (("html",HTML),("health",HEALTH)):
        for path in paths:
            try: row=inspect(path,kind,*fetch(path))
            except Exception as e:
                row={"path":path,"kind":kind,"reason":type(e).__name__,"alias_outdated":kind=="html"}
                if kind=="health": row["operational"]="unavailable"
            rows.append(row); print(json.dumps(row))
    html_bad=any(r.get("alias_outdated") for r in rows if r["kind"]=="html")
    health_bad=any(r.get("alias_outdated") for r in rows if r["kind"]=="health")
    unavailable=[r["path"] for r in rows if r.get("operational") not in (None,"available")]
    report={"schema":"node.canonical-alias-report.v2","canonical":BASE,"outdated_aliases_check":html_bad or health_bad,"html_outdated":html_bad,"health_outdated":health_bad,"operational_unavailable_or_unverified":unavailable,"aliases":rows}
    Path("alias-report.json").write_text(json.dumps(report,indent=2)+"\n")
    print("CANONICAL ALIAS CHECK:", "FAIL" if html_bad or health_bad else "PASS")
    print("Operational observations separately:", unavailable)
    return 1 if html_bad or health_bad else 0

if __name__ == "__main__":
    sys.exit(main())
