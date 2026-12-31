#!/usr/bin/env python3
"""EDGE-GROK desk tick — observe only. Public GitHub Actions body.

Probes coalesced /health (never status-worker /status, never workers.dev).
Optional CF GraphQL remaining when GOD_API is set. Honesty canary on Fog.
Comment #52 on HOLD (check stays green). Never a 6th cron. Never publish from this script.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "ops/lib"))

# Configuration is required. Never silently resurrect a retired endpoint.
_PROBES = json.loads((ROOT / "ops/config/health-probes.json").read_text())
ORIGIN = _PROBES["canonical_origin"]
if ORIGIN != "https://node.spencer-morais.pt":
    raise ValueError("unexpected canonical Node origin")
ROUTES = _PROBES["probes"]
NEVER = tuple(x.lower() for x in _PROBES["never"])
if "/fog/health" not in ROUTES or any(
    not path.startswith("/") or path.startswith("//") or "?" in path or "#" in path
    or "\\" in path or ".." in path or "workers.dev" in path.lower()
    or any(block in (ORIGIN + path).lower() for block in NEVER)
    for path in ROUTES
):
    raise ValueError("invalid or forbidden desk-tick route")
HEALTH = [ORIGIN + path for path in ROUTES]
FOG_HEALTH = ORIGIN + "/fog/health"
UA = _PROBES["ua"]
UNMAPPED = _PROBES.get("unmapped", {})
MAX_BODY = 128 * 1024
ORIGIN_SOURCE = "https://fog-origin.spencer-morais.pt/health"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

CF_ACCOUNT = os.environ.get("CF_ACCOUNT") or "f3645fcb56675cf7250d8ba7358eb252"
CF_DAILY = 100_000


def _secret(name: str) -> str:
    v = (os.environ.get(name) or "").strip()
    if v:
        return v
    for p in (f"/tmp/{name.lower()}", "/tmp/god_api", "/tmp/gh_pat"):
        fp = Path(p)
        if fp.is_file() and name.lower() in p:
            return fp.read_text().strip()
    if name in ("GOD_API", "CLOUDFLARE_API_TOKEN") and Path("/tmp/god_api").is_file():
        return Path("/tmp/god_api").read_text().strip()
    return ""


def validate_response(url: str, final_url: str, status: int, headers: Any, raw: bytes) -> dict[str, Any]:
    """Validate the actual endpoint and its contract, not a redirect or an HTTP envelope."""
    cfg = ROUTES.get(url.removeprefix(ORIGIN)) if url.startswith(ORIGIN + "/") else None
    ct = headers.get("Content-Type") or ""
    result = {"url": url, "final_url": final_url, "http": status, "ct": ct,
              "ok": False, "kind": cfg["kind"] if cfg else "unknown"}
    def reject(msg):
        return {**result, "error": msg}
    if cfg is None or final_url != url:
        return reject("unverified destination")
    if status != 200:
        return reject("non-200")
    if len(raw) > MAX_BODY:
        return reject("body too large")
    if cfg["kind"] == "site":
        if ct.split(";")[0].strip().lower() != "text/html":
            return reject("not HTML")
        page = raw.decode("utf-8", "replace")
        if "Spencer-Morais Node" not in page or "Laboratório em manutenção" in page:
            return reject("site identity or maintenance")
        return {**result, "ok": True, "observation": "public site only"}
    if ct.split(";")[0].strip().lower() != "application/json":
        return reject("not JSON")
    try:
        body = json.loads(raw)
    except (ValueError, UnicodeError):
        return reject("invalid JSON")
    if not isinstance(body, dict):
        return reject("unexpected JSON shape")
    result["body"] = body
    if isinstance(body.get("http"), int) and not 200 <= body["http"] < 300:
        result["upstream_http"] = body["http"]
        return reject("upstream unavailable")
    if body.get("ok") is False or body.get("status") in ("error", "degraded", "unverified"):
        return reject("reported unavailable")
    kind = cfg["kind"]
    if kind == "service":
        if body.get("status") != "ok" or body.get("service") != cfg["service"]:
            return reject("wrong service identity or health")
        if "node_id" in cfg and body.get("node_id") != cfg["node_id"]:
            return reject("wrong node identity")
    elif kind == "fog":
        if body.get("node_id") != "FOG-NODE-PT-CM-001" or not (
            body.get("status") in ("ok", "operational") or body.get("ok") is True
        ):
            return reject("unverified Fog identity or health")
    elif kind == "origin":
        if (headers.get("X-Node-Mesh-Observation") != "canonical-read-only"
            or body.get("source") != ORIGIN_SOURCE or body.get("ok") is not True
            or body.get("origin") != "macbook" or body.get("http") != 200):
            return reject("unverified primary origin observation")
    elif kind == "document":
        if body.get("schema") != cfg["schema"]:
            return reject("wrong document schema")
    else:
        return reject("unknown probe contract")
    return {**result, "ok": True, "observation":
            "document only; not Fund health" if kind == "document" else
            "endpoint response; not physical or mesh proof"}


def fetch(url: str, timeout: int = 15) -> dict[str, Any]:
    cfg = ROUTES.get(url.removeprefix(ORIGIN)) if url.startswith(ORIGIN + "/") else None
    if cfg is None:
        return {"url": url, "ok": False, "error": "forbidden or unmapped URL", "http": 0}
    accept = "text/html" if cfg["kind"] == "site" else "application/json"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept}, method="GET")
    t0 = datetime.now(timezone.utc)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=timeout) as r:
            raw = r.read(MAX_BODY + 1)
            result = validate_response(url, r.geturl(), r.status, r.headers, raw)
            result["ms"] = int((datetime.now(timezone.utc) - t0).total_seconds() * 1000)
            return result
    except urllib.error.HTTPError as e:
        return {"url": url, "final_url": e.geturl(), "redirect_location": e.headers.get("Location"),
                "ok": False, "http": e.code, "error": str(e.reason), "ms": 0}
    except Exception as e:
        return {"url": url, "ok": False, "http": 0, "error": f"{type(e).__name__}: {e}", "ms": 0}


def cf_graphql(email: str, token: str) -> dict[str, Any] | None:
    now = datetime.now(timezone.utc)
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    hour = now.replace(minute=0, second=0, microsecond=0)
    payload = {
        "query": """
          query ($accountTag: String!, $dayFrom: Time!, $hourFrom: Time!, $to: Time!) {
            viewer { accounts(filter: { accountTag: $accountTag }) {
              day: workersInvocationsAdaptive(
                limit: 1
                filter: { datetime_geq: $dayFrom, datetime_lt: $to }
              ) { sum { requests } }
              hour: workersInvocationsAdaptive(
                limit: 1
                filter: { datetime_geq: $hourFrom, datetime_lt: $to }
              ) { sum { requests } }
            } }
          }
        """,
        "variables": {
            "accountTag": CF_ACCOUNT,
            "dayFrom": day.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "hourFrom": hour.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "to": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
    }
    req = urllib.request.Request(
        "https://api.cloudflare.com/client/v4/graphql",
        data=json.dumps(payload).encode(),
        method="POST",
        headers={
            "X-Auth-Email": email,
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.loads(r.read().decode())
    except Exception as e:
        return {"error": f"{type(e).__name__}: {e}"}
    if data.get("errors") or not data.get("data"):
        return {"error": data.get("errors") or "no data"}
    try:
        acct = data["data"]["viewer"]["accounts"][0]

        def _sum(key: str) -> int:
            rows = acct.get(key) or [{}]
            return int(((rows[0] or {}).get("sum") or {}).get("requests") or 0)

        used = _sum("day")
        hour_spent = _sum("hour")
        remaining = max(0, CF_DAILY - used)
        hours_left = max((24 - now.hour - now.minute / 60.0), 1.0 / 60.0)
        hourly_cap = remaining / hours_left
        return {
            "used": used,
            "hour_spent": hour_spent,
            "remaining": remaining,
            "hours_left": round(hours_left, 3),
            "hourly_cap": round(hourly_cap, 2),
            "circuit_hold": hour_spent >= 1.25 * hourly_cap,
            "circuit_stasis": hour_spent >= 2.0 * hourly_cap,
        }
    except Exception as e:
        return {"error": f"parse: {e}"}


def honesty(fog_status: dict[str, Any]) -> list[str]:
    holds: list[str] = []
    body = fog_status.get("body") if isinstance(fog_status.get("body"), dict) else {}
    if not fog_status.get("ok"):
        # Failure is already recorded in the health observation.
        holds.append("Fog honesty unavailable; no validated Fog response")
        return holds
    n = body.get("n")
    def count(value):
        return value if type(value) is int and value >= 0 else 0
    if body.get("mesh_member") is True and (n is None or count(n) < 2):
        holds.append("honesty: mesh_member true while n<2")
    prov = body.get("mesh_provision") if isinstance(body.get("mesh_provision"), dict) else {}
    if prov.get("mesh_member") is True and count(prov.get("n") if prov.get("n") is not None else n) < 2:
        holds.append("honesty: mesh_provision.mesh_member true while n<2")
    if body.get("oracle_live") is True:
        holds.append("honesty: oracle_live true")
    ver = str(body.get("version") or "")
    if ver and not (str(ver).startswith("0.2.3") or str(ver).startswith("0.3.")):
        holds.append(f"honesty: Fog version {ver!r} not 0.2.3*/0.3.*")
    return holds


def markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# desk-tick {report['at']}",
        "",
        f"ok={report['ok']}  fails={len(report['fails'])}  probes={report['ok_probes']}/{report['n_probes']}",
        "",
        "| URL | final URL | HTTP / upstream | ms | observation |",
        "|---|---|---:|---:|---|",
    ]
    for p in report["probes"]:
        note = p.get("error") or p.get("observation") or ""
        if p.get("session_expected"):
            note = f"session-expected http={p.get('http')} (EDGE hop, not Fog P0)"
        final = p.get("final_url") or "unverified"
        upstream = p.get("upstream_http")
        codes = str(p.get("http", 0)) + (f" / {upstream}" if upstream is not None else "")
        lines.append(f"| `{p['url']}` | `{final}` | {codes} | {p.get('ms', 0)} | {note or p.get('observation', '')} |")
    lines += ["", "## Unmapped observations (not counted healthy)"]
    lines += [f"- {k}: {v}" for k, v in report["unmapped"].items()]
    metab = report.get("metabolism")
    if metab:
        lines += ["", "## cf-worker-req", f"```json\n{json.dumps(metab, indent=2)}\n```"]
    if report["fails"]:
        lines += ["", "## HOLD (observe; check stays green)", *[f"- {f}" for f in report["fails"]]]
    else:
        lines += ["", "Honesty canary green. No publish from this tick."]
    return "\n".join(lines) + "\n"


def main() -> int:
    now = datetime.now(timezone.utc)
    probes = [fetch(u) for u in HEALTH]
    fog = next(p for p in probes if p["url"] == FOG_HEALTH)
    holds: list[str] = honesty(fog)
    hard: list[str] = []
    for p in probes:
        if not p.get("ok"):
            http = int(p.get("http") or 0)
            cfg = ROUTES[p["url"].removeprefix(ORIGIN)]
            if http in cfg.get("session_expected_http", []):
                p["session_expected"] = True
                continue
            holds.append(f"unverified {p['url']} http={http} {p.get('error') or ''}")
    if UNMAPPED:
        holds.append("unmapped legacy observations: " + ", ".join(UNMAPPED))

    email = os.environ.get("CLOUDFLARE_EMAIL") or "amcmorais@icloud.com"
    token = _secret("GOD_API") or _secret("CLOUDFLARE_API_TOKEN")
    metab = cf_graphql(email, token) if token else {"skipped": "no GOD_API"}
    if isinstance(metab, dict) and metab.get("circuit_stasis"):
        holds.append("cf-worker-req STASIS 2× hourly cap")
    elif isinstance(metab, dict) and metab.get("circuit_hold"):
        holds.append("cf-worker-req HOLD 1.25× hourly cap")

    fails = hard + holds

    ok_probes = sum(1 for p in probes if p.get("ok"))
    report = {
        "schema": "stratamesh.desk-tick.v1",
        "at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ok": not fails,
        "fails": fails,
        "n_probes": len(probes),
        "ok_probes": ok_probes,
        "n_unmapped": len(UNMAPPED),
        "validated_health_probes": sum(1 for p in probes if p.get("ok") and p.get("kind") in ("service", "fog", "origin")),
        "mesh_membership_verified": False,
        "probes": probes,
        "unmapped": UNMAPPED,
        "fog_status": {
            "source": FOG_HEALTH,
            "verified": fog.get("ok") is True,
            "http": fog.get("http"),
            "version": (fog.get("body") or {}).get("version") if isinstance(fog.get("body"), dict) else None,
            "mesh_member": (fog.get("body") or {}).get("mesh_member") if isinstance(fog.get("body"), dict) else None,
            "oracle_live": (fog.get("body") or {}).get("oracle_live") if isinstance(fog.get("body"), dict) else None,
        },
        "metabolism": metab,
        "hard": hard,
        "holds": holds,
        "no_sixth_cron": True,
        "no_publish": True,
        "session_expected": [
            {"url": p["url"], "http": p.get("http")}
            for p in probes
            if p.get("session_expected")
        ],
    }

    md = markdown(report)
    out_dir = Path(os.environ.get("DESK_TICK_OUT") or "/tmp/desk-tick")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "desk-tick.json").write_text(json.dumps(report, indent=2, default=str))
    (out_dir / "desk-tick.md").write_text(md)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as fh:
            fh.write(md)
    sys.stdout.write(md)

    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as fh:
            fh.write(f"hold={'true' if holds else 'false'}\n")
            fh.write(f"hard={'true' if hard else 'false'}\n")

    if hard:
        print("DESK-TICK HARD: " + " | ".join(hard), file=sys.stderr)
        return 1
    if holds:
        print("DESK-TICK HOLD (check green): " + " | ".join(holds), file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
