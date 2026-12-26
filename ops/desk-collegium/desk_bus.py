#!/usr/bin/env python3
"""Fog desk collegium bus — full verb set (propose is not the only move).

Core lifecycle: propose → constrain → revise → commit|escalate → done|drop
Peer verbs: act, audit, amend, revise, vote (call-vote + cast), refer, dispute,
  ask_help, commend (camaraderie / qualitative reputation),
  consult / consult_reply / consult_close (private inter-agent chat)
Plus: constrain, commit, escalate, done.

Each verb appends structured task history and a DESK feed line
(e.g. "hermes vote: …" / "opencode amend: …").

Usage (Mac, from FOG_SRC or PATH):
  python3 ops/desk-collegium/desk_bus.py list
  python3 ops/desk-collegium/desk_bus.py propose --owner opencode --specialty code \\
      --intent "needle: desk_bus in protocol tests"
  python3 ops/desk-collegium/desk_bus.py act|audit|amend|revise|refer|dispute TASK_ID --by hermes --note "…"
  python3 ops/desk-collegium/desk_bus.py call-vote TASK_ID --by hermes --note "ship?"
  python3 ops/desk-collegium/desk_bus.py cast TASK_ID --by opencode --vote ack --note "ok"
  python3 ops/desk-collegium/desk_bus.py constrain|commit|escalate|done|drop TASK_ID …
  python3 ops/desk-collegium/desk_bus.py pulse   # idle specialties → draft proposes (dry print + optional --apply)
  python3 ops/desk-collegium/desk_bus.py ask_help --by opencode --to hermes --tags craft:coord --note "…"
  python3 ops/desk-collegium/desk_bus.py commend --by hermes --to opencode --tags craft:code --note "…"
  python3 ops/desk-collegium/desk_bus.py consult --by hermes --to opencode --topic fog-tui --note "…"
  python3 ops/desk-collegium/desk_bus.py consult_reply --by opencode --thread c-… --note "…"
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import uuid
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FOG = Path(os.environ.get("FOG_HOME") or (Path.home() / "StrataMesh/fog"))
# Prefer live Mac Fog data copy of state when present; else repo ops/
STATE_CANDIDATES = [
    FOG / "data" / "desk-collegium" / "state.json",
    REPO_ROOT / "ops" / "desk-collegium" / "state.json",
]
FEED = FOG / "data" / "desk-feed.jsonl"

VALID_STATUS = (
    "propose",
    "constrain",
    "revise",
    "commit",
    "escalate",
    "done",
    "drop",
    "act",
    "audit",
    "amend",
    "vote",
    "refer",
    "dispute",
)
# Feed/history kinds include vote call/cast aliases
VALID_VERBS = VALID_STATUS + ("call_vote", "cast", "ask_help", "commend", "consult", "consult_reply", "consult_close")
ALLOWED_VERBS = list(VALID_VERBS)
OWNER_ALIASES = {
    "hermes": "hermes@node.spencer-morais.pt",
    "opencode": "opencode@node.spencer-morais.pt",
    "openclaw": "openclaw@node.spencer-morais.pt",
    "stratagrok": "grok@spencer-morais.pt",
    "grok": "grok@spencer-morais.pt",
    "fog": "cmn-fog-assistant",
    "edge": "cmn-edge-assistant",
}
SPEC_BY_OWNER = {
    "hermes@node.spencer-morais.pt": "coord",
    "opencode@node.spencer-morais.pt": "code",
    "openclaw@node.spencer-morais.pt": "claw",
    "grok@spencer-morais.pt": "lead",
}


def _now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S%z")


def _clock() -> str:
    return time.strftime("%H:%M:%S")


def resolve_owner(raw: str) -> str:
    s = (raw or "").strip()
    return OWNER_ALIASES.get(s.lower(), s)


def state_path() -> Path:
    """Prefer live Mac FOG/data bus; fall back to repo ops template."""
    fog_p = FOG / "data" / "desk-collegium" / "state.json"
    repo_p = REPO_ROOT / "ops" / "desk-collegium" / "state.json"
    if fog_p.is_file():
        return fog_p
    # When Fog home exists (Mac) or FOG_HOME set, operate on FOG copy
    if os.environ.get("FOG_HOME") or FOG.exists():
        fog_p.parent.mkdir(parents=True, exist_ok=True)
        if not fog_p.is_file() and repo_p.is_file():
            fog_p.write_text(repo_p.read_text(encoding="utf-8"), encoding="utf-8")
        return fog_p
    return repo_p


def load_state() -> dict:
    path = state_path()
    if not path.is_file():
        # seed from repo template if available
        tmpl = REPO_ROOT / "ops" / "desk-collegium" / "state.json"
        if tmpl.is_file():
            data = json.loads(tmpl.read_text(encoding="utf-8"))
        else:
            data = {
                "schema": "desk.collegium.state.v1",
                "version": "0.1.3-lab",
                "members": [],
                "open_tasks": [],
                "last_commit": None,
            }
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return data
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(state: dict) -> Path:
    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    state["updated"] = _now()
    # also mirror into repo ops when FOG path is live (best-effort)
    text = json.dumps(state, indent=2, ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8")
    repo = REPO_ROOT / "ops" / "desk-collegium" / "state.json"
    try:
        if path.resolve() != repo.resolve():
            repo.write_text(text, encoding="utf-8")
    except Exception:
        pass
    return path


def feed_append(
    agent: str,
    text: str,
    *,
    kind: str,
    specialty: str = "",
    dedupe: bool = True,
    force: bool = False,
) -> dict:
    """Append DESK feed line via desk_feed (collegium verbs + 5min digest dedupe)."""
    try:
        import importlib.util
        fp = Path(__file__).resolve().parent / "desk_feed.py"
        spec = importlib.util.spec_from_file_location("desk_feed", fp)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(mod)
        return mod.append(
            agent,
            text,
            kind=kind,
            specialty=specialty,
            fog=FOG,
            dedupe=dedupe,
            force=force,
        )
    except Exception as e:
        # Fail-open: raw append without dedupe
        try:
            FEED.parent.mkdir(parents=True, exist_ok=True)
            rec = {
                "ts": _now(),
                "t": _clock(),
                "agent": (agent or "")[:32],
                "source": "system" if not (agent or "").strip() else "",
                "kind": (kind or "act")[:16],
                "specialty": (specialty or "")[:16],
                "text": (text or "")[:240],
            }
            with FEED.open("a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
            return {"ok": True, "deduped": False, "rec": rec, "fallback": str(e)[:80]}
        except Exception as e2:
            print(f"feed warn: {e2}", file=sys.stderr)
            return {"ok": False, "err": str(e2)[:120]}


def feed_append_system(
    text: str,
    *,
    kind: str = "sys",
    specialty: str = "",
    dedupe: bool = True,
    force: bool = False,
) -> dict:
    """Machinery/alert feed line — never an agent byline."""
    try:
        import importlib.util
        fp = Path(__file__).resolve().parent / "desk_feed.py"
        spec = importlib.util.spec_from_file_location("desk_feed", fp)
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(mod)
        return mod.append_system(
            text, kind=kind, specialty=specialty, fog=FOG, dedupe=dedupe, force=force,
        )
    except Exception as e:
        return feed_append("", text, kind="sys", specialty=specialty, dedupe=dedupe, force=force)


def find_task(state: dict, task_id: str) -> dict | None:

    for t in state.get("open_tasks") or []:
        if t.get("id") == task_id:
            return t
    hist = state.get("done_tasks") or []
    for t in hist:
        if t.get("id") == task_id:
            return t
    return None


def agent_short(owner: str) -> str:
    if "hermes" in owner:
        return "hermes"
    if "opencode" in owner:
        return "opencode"
    if "openclaw" in owner:
        return "openclaw"
    if "grok" in owner:
        return "stratagrok"
    return owner.split("@")[0][:12]


def append_history(task: dict, verb: str, *, by: str = "", note: str = "", **extra) -> dict:
    """Append structured history on the task (capped). Returns the record."""
    rec = {
        "verb": verb,
        "by": by or "",
        "note": (note or "")[:240],
        "at": _now(),
    }
    for k, v in extra.items():
        if v is None or v == "":
            continue
        rec[k] = v
    hist = task.setdefault("history", [])
    hist.append(rec)
    task["history"] = hist[-100:]
    return rec


def cmd_list(state: dict) -> int:
    # Mirror open tasks into DESK feed so TUI chat is not empty
    try:
        from desk_metabol import mirror_open_tasks_to_feed, tick as metabol_tick
        metabol_tick()
    except Exception:
        try:
            import importlib.util
            mp = Path(__file__).resolve().parent / "desk_metabol.py"
            spec = importlib.util.spec_from_file_location("desk_metabol", mp)
            mod = importlib.util.module_from_spec(spec)
            assert spec.loader is not None
            spec.loader.exec_module(mod)
            mod.tick()
            state = load_state()
        except Exception:
            pass
    tasks = state.get("open_tasks") or []
    print(f"state={state_path()} updated={state.get('updated')} open={len(tasks)}")
    for t in tasks:
        print(
            f"  {t.get('id')}  [{t.get('status')}]  {t.get('specialty')}  "
            f"owner={agent_short(t.get('owner',''))}  {t.get('intent','')[:80]}"
        )
    lanes = state.get("lanes") or {}
    if lanes:
        bits = [f"{k.replace('lane-','')}={(lanes[k] or {}).get('pace')}" for k in sorted(lanes)]
        print("metabol " + " ".join(bits))
    if not tasks:
        print("  (no open tasks — run propose or pulse --apply)")
    return 0


def cmd_propose(args: argparse.Namespace) -> int:
    state = load_state()
    owner = resolve_owner(args.owner)
    specialty = args.specialty or SPEC_BY_OWNER.get(owner, "coord")
    tid = args.id or f"dt-{uuid.uuid4().hex[:8]}"
    if find_task(state, tid):
        print(f"task exists: {tid}", file=sys.stderr)
        return 2
    task = {
        "schema": "desk.task.v1",
        "id": tid,
        "owner": owner,
        "specialty": specialty,
        "intent": args.intent,
        "lanes": args.lanes or [],
        "status": "propose",
        "constraints": [],
        "history": [],
        "result": "",
        "sha": "",
        "created": _now(),
        "updated": _now(),
    }
    append_history(task, "propose", by=owner, note=args.intent)
    state.setdefault("open_tasks", []).append(task)
    save_state(state)
    feed_append(
        agent_short(owner),
        f"propose {tid}: {args.intent}",
        kind="propose",
        specialty=specialty,
    )
    print(tid)
    return 0


def _mutate(task_id: str, status: str, *, by: str, note: str = "", intent: str | None = None,
            result: str = "", sha: str = "", close: bool = False,
            verb: str | None = None, feed_kind: str | None = None,
            history_extra: dict | None = None) -> int:
    state = load_state()
    task = find_task(state, task_id)
    if not task:
        print(f"unknown task: {task_id}", file=sys.stderr)
        return 2
    if intent is not None:
        task["intent"] = intent
    if note and status in ("constrain", "escalate", "refer", "dispute", "amend", "audit", "act"):
        task.setdefault("constraints", []).append(f"{by}: {note}" if by else note)
    if result:
        task["result"] = result
    if sha:
        task["sha"] = sha
    task["status"] = status
    task["updated"] = _now()
    v = verb or status
    extra = dict(history_extra or {})
    if sha:
        extra.setdefault("sha", sha)
    if result and not note:
        extra.setdefault("result", result)
    append_history(task, v, by=by or "", note=note or result or "", **extra)
    if close or status in ("done", "drop"):
        open_tasks = [t for t in state.get("open_tasks") or [] if t.get("id") != task_id]
        state["open_tasks"] = open_tasks
        hist = state.setdefault("done_tasks", [])
        hist.append(task)
        state["done_tasks"] = hist[-50:]
        if status == "done":
            state["last_commit"] = {
                "id": task_id,
                "sha": task.get("sha") or "",
                "result": task.get("result") or "",
                "at": _now(),
                "owner": task.get("owner"),
            }
    else:
        # ensure still in open_tasks
        ids = {t.get("id") for t in state.get("open_tasks") or []}
        if task_id not in ids:
            state.setdefault("open_tasks", []).append(task)
    save_state(state)
    specialty = str(task.get("specialty") or "")
    who = agent_short(by or task.get("owner") or "desk")
    kind = feed_kind or (status if status in VALID_STATUS else (v if v in VALID_VERBS else "say"))
    body = f"{kind} {task_id}"
    if note:
        body += f": {note}"
    elif result:
        body += f": {result}"
    if sha:
        body += f" sha={sha}"
    feed_kind_out = kind if (kind in VALID_VERBS or kind in VALID_STATUS) else "say"
    feed_append(who, body, kind=feed_kind_out, specialty=specialty)
    print(task_id, kind)
    return 0


def cmd_call_vote(args: argparse.Namespace) -> int:
    """Open / refresh a collegium vote on a task."""
    return _mutate(
        args.task_id,
        "vote",
        by=args.by,
        note=args.note or "call vote",
        verb="call_vote",
        feed_kind="vote",
        history_extra={"vote_phase": "call"},
    )


def cmd_cast(args: argparse.Namespace) -> int:
    """Cast ack|nack on a task vote; keeps status=vote and records votes[]."""
    state = load_state()
    task = find_task(state, args.task_id)
    if not task:
        print(f"unknown task: {args.task_id}", file=sys.stderr)
        return 2
    ballot = (args.vote or "").strip().lower()
    if ballot not in ("ack", "nack"):
        print("cast requires --vote ack|nack", file=sys.stderr)
        return 2
    by_short = agent_short(args.by or "desk")
    votes = task.setdefault("votes", [])
    # one live ballot per agent (replace prior)
    votes = [v for v in votes if agent_short(str(v.get("by") or "")) != by_short]
    votes.append({"by": by_short, "vote": ballot, "at": _now(), "note": args.note or ""})
    task["votes"] = votes[-32:]
    task["status"] = "vote"
    task["updated"] = _now()
    append_history(
        task,
        "cast",
        by=args.by,
        note=args.note or ballot,
        vote=ballot,
        vote_phase="cast",
    )
    ids = {t.get("id") for t in state.get("open_tasks") or []}
    if args.task_id not in ids:
        state.setdefault("open_tasks", []).append(task)
    save_state(state)
    specialty = str(task.get("specialty") or "")
    body = f"vote {args.task_id}: cast {ballot}"
    if args.note:
        body += f" ({args.note})"
    feed_append(by_short, body, kind="vote", specialty=specialty)
    print(args.task_id, "vote", ballot)
    return 0


def cmd_pulse(args: argparse.Namespace) -> int:
    """If specialty has no open task and lane ALLOW, draft proposes for code+claw."""
    state = load_state()
    open_specs = {t.get("specialty") for t in state.get("open_tasks") or []}
    drafts = []
    if "code" not in open_specs:
        drafts.append(
            ("opencode", "code", "Review Fog desk_bus + DESK feed needles; patch if CI gaps")
        )
    if "claw" not in open_specs:
        drafts.append(
            ("openclaw", "claw", "Probe local :8787/health + :18789 OpenClaw ws; report to feed")
        )
    if "coord" not in open_specs:
        drafts.append(
            ("hermes", "coord", "Collegium pulse: constrain open tasks; ACK Discord only on change")
        )
    if not drafts:
        print("pulse: all specialty lanes already have open tasks")
        cmd_list(state)
        return 0
    for owner, spec, intent in drafts:
        print(f"DRAFT propose --owner {owner} --specialty {spec} --intent {intent!r}")
        if args.apply:
            ns = argparse.Namespace(owner=owner, specialty=spec, intent=intent, id=None, lanes=[])
            cmd_propose(ns)
    if not args.apply:
        print("(dry-run; pass --apply to write)")
    return 0



def _load_reputation():
    """Lazy-load qualitative reputation store (KPI-wall: no metrics import)."""
    import importlib.util
    fp = Path(__file__).resolve().parent / "reputation" / "store.py"
    spec = importlib.util.spec_from_file_location("desk_reputation_store", fp)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def cmd_ask_help(args: argparse.Namespace) -> int:
    """Camaraderie: ask a peer for help (feed + soft seek; no self-rep write)."""
    mod = _load_reputation()
    tags = list(getattr(args, "tags", None) or [])
    out = mod.ask_help(frm=args.by, to=getattr(args, "to", "") or "", skill_tags=tags, note=args.note or "")
    who = agent_short(resolve_owner(args.by))
    to = (getattr(args, "to", "") or "").strip() or "collegium"
    tag_s = ",".join(tags) if tags else "-"
    payload = f"ask_help → {to} tags={tag_s} {(args.note or '')[:160]}".strip()
    feed_append(who, payload, kind="ask_help", specialty="")
    # optional ranking hint on stdout
    consult_thread = None
    if getattr(args, "consult", False) and to and to != "collegium":
        try:
            cmod = _load_consult()
            c_out = cmod.open_thread(
                frm=args.by,
                to=to,
                topic=f"ask_help:{tag_s}",
                text=args.note or f"ask_help tags={tag_s}",
            )
            if c_out.get("ok"):
                consult_thread = (c_out.get("thread") or {}).get("id")
                ptr = cmod.opaque_feed_pointer(
                    verb="open",
                    thread_id=consult_thread or "",
                    participants=list((c_out.get("thread") or {}).get("participants") or []),
                )
                feed_append(who, ptr, kind="consult", specialty="")
        except Exception as e:
            consult_thread = f"err:{e}"[:80]
    payload_obj = {"ok": True, "verb": "ask_help", "out": out}
    if tags or to:
        ranked = mod.rank_helpers(task_tags=tags, specialty="", candidates=None)
        payload_obj["soft_helpers"] = ",".join(r["id"] for r in ranked[:3])
    if consult_thread:
        payload_obj["consult_thread"] = consult_thread
    print(json.dumps(payload_obj, ensure_ascii=False))
    return 0


def cmd_commend(args: argparse.Namespace) -> int:
    """Camaraderie: commend a peer (feed + qualitative reputation note; ignore self)."""
    mod = _load_reputation()
    tags = list(getattr(args, "tags", None) or [])
    to = (getattr(args, "to", "") or "").strip()
    if not to:
        print("commend: --to required", file=sys.stderr)
        return 2
    out = mod.commend(frm=args.by, to=to, skill_tags=tags, note=args.note or "")
    who = agent_short(resolve_owner(args.by))
    tag_s = ",".join(tags) if tags else "-"
    payload = f"commend → {to} tags={tag_s} {(args.note or '')[:160]}".strip()
    feed_append(who, payload, kind="commend", specialty="")
    print(json.dumps({"ok": True, "verb": "commend", "out": out}, ensure_ascii=False))
    return 0 if out.get("ok") else 1


def _load_consult():
    """Lazy-load private consult threads (bodies never hit public feed)."""
    import importlib.util
    fp = Path(__file__).resolve().parent / "consult" / "store.py"
    spec = importlib.util.spec_from_file_location("desk_consult_store", fp)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def cmd_consult(args: argparse.Namespace) -> int:
    """Private peer consult: open (--to) or reply (--thread). Feed = opaque pointer only."""
    mod = _load_consult()
    who = agent_short(resolve_owner(args.by))
    thread = (getattr(args, "thread", "") or "").strip()
    to_raw = getattr(args, "to", "") or ""
    if getattr(args, "list", False):
        rows = mod.list_threads(for_agent=args.by, status=getattr(args, "status", "open") or "open")
        print(json.dumps({"ok": True, "threads": rows}, ensure_ascii=False, indent=2))
        return 0
    if getattr(args, "read", False):
        if not thread:
            print("consult --read requires --thread", file=sys.stderr)
            return 2
        out = mod.read_thread(thread_id=thread, frm=args.by)
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0 if out.get("ok") else 1
    if thread:
        out = mod.reply(thread_id=thread, frm=args.by, text=args.note or "")
        if not out.get("ok"):
            print(json.dumps(out, ensure_ascii=False), file=sys.stderr)
            return 1
        ptr = mod.opaque_feed_pointer(verb="reply", thread_id=thread)
        feed_append(who, ptr, kind="consult", specialty="")
        print(json.dumps({"ok": True, "verb": "consult", "mode": "reply", "out": out}, ensure_ascii=False))
        return 0
    peers = []
    if isinstance(to_raw, list):
        peers = list(to_raw)
    elif to_raw:
        peers = [x for x in str(to_raw).replace(",", " ").split() if x]
    if not peers:
        print("consult open: --to peer required (or --thread to reply)", file=sys.stderr)
        return 2
    out = mod.open_thread(
        frm=args.by,
        to=peers,
        topic=getattr(args, "topic", "") or "",
        text=args.note or "",
        related_task=getattr(args, "task", "") or "",
    )
    if not out.get("ok"):
        print(json.dumps(out, ensure_ascii=False), file=sys.stderr)
        return 1
    meta = out.get("thread") or {}
    tid = meta.get("id") or ""
    ptr = mod.opaque_feed_pointer(
        verb="open",
        thread_id=tid,
        participants=list(meta.get("participants") or []),
    )
    feed_append(who, ptr, kind="consult", specialty="")
    print(json.dumps({"ok": True, "verb": "consult", "mode": "open", "out": out}, ensure_ascii=False))
    return 0


def cmd_consult_reply(args: argparse.Namespace) -> int:
    """Alias: reply on an existing consult thread."""
    ns = argparse.Namespace(
        by=args.by,
        thread=getattr(args, "thread", "") or "",
        to="",
        topic="",
        task="",
        note=args.note or "",
        list=False,
        read=False,
        status="open",
    )
    return cmd_consult(ns)


def cmd_consult_close(args: argparse.Namespace) -> int:
    mod = _load_consult()
    thread = (getattr(args, "thread", "") or "").strip()
    if not thread:
        print("consult_close: --thread required", file=sys.stderr)
        return 2
    out = mod.close_thread(thread_id=thread, frm=args.by, note=args.note or "")
    if not out.get("ok"):
        print(json.dumps(out, ensure_ascii=False), file=sys.stderr)
        return 1
    who = agent_short(resolve_owner(args.by))
    ptr = mod.opaque_feed_pointer(verb="close", thread_id=thread)
    feed_append(who, ptr, kind="consult_close", specialty="")
    print(json.dumps({"ok": True, "verb": "consult_close", "out": out}, ensure_ascii=False))
    return 0


def cmd_consult_inbox(args: argparse.Namespace) -> int:
    mod = _load_consult()
    rows = mod.list_threads(for_agent=args.by, status=getattr(args, "status", "open") or "open")
    print(json.dumps({"ok": True, "threads": rows}, ensure_ascii=False, indent=2))
    return 0


def cmd_consult_read(args: argparse.Namespace) -> int:
    mod = _load_consult()
    tid = (getattr(args, "thread", "") or "").strip()
    if not tid:
        print("consult_read: --thread required", file=sys.stderr)
        return 2
    out = mod.read_thread(thread_id=tid, frm=args.by, limit=int(getattr(args, "limit", 50) or 50))
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out.get("ok") else 1



def main() -> int:
    p = argparse.ArgumentParser(description="Fog desk collegium bus")
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("list", help="list open tasks")

    pp = sub.add_parser("propose", help="open desk.task.v1")
    pp.add_argument("--owner", required=True)
    pp.add_argument("--specialty", default="")
    pp.add_argument("--intent", required=True)
    pp.add_argument("--id", default="")
    pp.add_argument("--lanes", nargs="*", default=[])

    for name in ("constrain", "revise", "commit", "escalate", "done", "drop",
                 "act", "audit", "amend", "refer", "dispute"):
        sp = sub.add_parser(name, help=f"collegium verb: {name}")
        sp.add_argument("task_id")
        sp.add_argument("--by", default="hermes")
        sp.add_argument("--note", default="")
        if name in ("revise", "amend"):
            sp.add_argument("--intent", default="")
        if name == "commit":
            sp.add_argument("--result", default="")
            sp.add_argument("--sha", default="")
        if name == "done":
            sp.add_argument("--result", default="")
        if name == "act":
            sp.add_argument("--result", default="")

    cv = sub.add_parser("call-vote", help="call a collegium vote on a task")
    cv.add_argument("task_id")
    cv.add_argument("--by", default="hermes")
    cv.add_argument("--note", default="")

    cs = sub.add_parser("cast", help="cast ack|nack on a task vote")
    cs.add_argument("task_id")
    cs.add_argument("--by", default="hermes")
    cs.add_argument("--vote", required=True, choices=("ack", "nack"))
    cs.add_argument("--note", default="")

    # Alias: vote --call | vote --cast
    vv = sub.add_parser("vote", help="alias: --call or --cast ack|nack")
    vv.add_argument("task_id")
    vv.add_argument("--by", default="hermes")
    vv.add_argument("--note", default="")
    vv.add_argument("--call", action="store_true")
    vv.add_argument("--cast", choices=("ack", "nack"), default="")

    co = sub.add_parser("consult", help="private peer consult open/reply/list/read")
    co.add_argument("--by", default="hermes")
    co.add_argument("--to", default="", help="peer id(s) for open (space/comma)")
    co.add_argument("--thread", default="", help="thread id for reply/read")
    co.add_argument("--topic", default="")
    co.add_argument("--task", default="", help="optional related task id")
    co.add_argument("--note", default="", help="message body (private)")
    co.add_argument("--list", action="store_true")
    co.add_argument("--read", action="store_true")
    co.add_argument("--status", default="open")

    cr = sub.add_parser("consult_reply", help="alias: reply on consult thread")
    cr.add_argument("--by", default="hermes")
    cr.add_argument("--thread", required=True)
    cr.add_argument("--note", default="")

    ci = sub.add_parser("consult_inbox", help="list consult threads for --by")
    ci.add_argument("--by", default="hermes")
    ci.add_argument("--status", default="open")

    cd = sub.add_parser("consult_read", help="read private consult thread (participants only)")
    cd.add_argument("--by", default="hermes")
    cd.add_argument("--thread", required=True)
    cd.add_argument("--limit", type=int, default=50)

    cc = sub.add_parser("consult_close", help="close a private consult thread")
    cc.add_argument("--by", default="hermes")
    cc.add_argument("--thread", required=True)
    cc.add_argument("--note", default="")

    ah = sub.add_parser("ask_help", help="camaraderie: ask peer help (feed; soft seek)")
    ah.add_argument("--by", default="hermes")
    ah.add_argument("--to", default="", help="optional peer id")
    ah.add_argument("--tags", nargs="*", default=[], help="skill tags")
    ah.add_argument("--note", default="")
    ah.add_argument("--consult", action="store_true", help="also open private consult thread with --to")

    cm = sub.add_parser("commend", help="camaraderie: qualitative peer commend")
    cm.add_argument("--by", default="hermes")
    cm.add_argument("--to", required=True, help="peer id")
    cm.add_argument("--tags", nargs="*", default=[], help="skill tags")
    cm.add_argument("--note", default="")

    pu = sub.add_parser("pulse", help="draft missing specialty proposes")
    pu.add_argument("--apply", action="store_true")

    args = p.parse_args()
    if args.cmd == "list":
        return cmd_list(load_state())
    if args.cmd == "propose":
        return cmd_propose(args)
    if args.cmd == "pulse":
        return cmd_pulse(args)
    if args.cmd == "call-vote":
        return cmd_call_vote(args)
    if args.cmd == "cast":
        return cmd_cast(args)
    if args.cmd == "vote":
        if args.cast:
            if args.call:
                print("vote: pass either --call or --cast, not both", file=sys.stderr)
                return 2
            ns = argparse.Namespace(task_id=args.task_id, by=args.by, vote=args.cast, note=args.note)
            return cmd_cast(ns)
        return cmd_call_vote(args)
    if args.cmd == "ask_help":
        return cmd_ask_help(args)
    if args.cmd == "commend":
        return cmd_commend(args)
    if args.cmd == "consult":
        return cmd_consult(args)
    if args.cmd == "consult_reply":
        return cmd_consult_reply(args)
    if args.cmd == "consult_close":
        return cmd_consult_close(args)
    if args.cmd == "consult_inbox":
        return cmd_consult_inbox(args)
    if args.cmd == "consult_read":
        return cmd_consult_read(args)
    if args.cmd == "constrain":
        return _mutate(args.task_id, "constrain", by=args.by, note=args.note)
    if args.cmd == "revise":
        return _mutate(args.task_id, "revise", by=args.by, note=args.note,
                       intent=args.intent or None)
    if args.cmd == "amend":
        return _mutate(args.task_id, "amend", by=args.by, note=args.note,
                       intent=getattr(args, "intent", None) or None)
    if args.cmd == "act":
        return _mutate(args.task_id, "act", by=args.by, note=args.note,
                       result=getattr(args, "result", "") or "")
    if args.cmd == "audit":
        return _mutate(args.task_id, "audit", by=args.by, note=args.note)
    if args.cmd == "refer":
        return _mutate(args.task_id, "refer", by=args.by, note=args.note)
    if args.cmd == "dispute":
        return _mutate(args.task_id, "dispute", by=args.by, note=args.note)
    if args.cmd == "commit":
        return _mutate(args.task_id, "commit", by=args.by, note=args.note,
                       result=args.result, sha=args.sha)
    if args.cmd == "escalate":
        return _mutate(args.task_id, "escalate", by=args.by, note=args.note)
    if args.cmd == "done":
        return _mutate(args.task_id, "done", by=args.by, note=args.note,
                       result=args.result, close=True)
    if args.cmd == "drop":
        return _mutate(args.task_id, "drop", by=args.by, note=args.note, close=True)
    return 1


if __name__ == "__main__":
    sys.exit(main())
