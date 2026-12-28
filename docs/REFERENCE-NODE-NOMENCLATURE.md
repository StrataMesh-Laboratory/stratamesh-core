# Spencer-Morais Node — reference naming and transition

Canonical public designation: **Spencer-Morais Node (SMN)**.

- Public node: <https://node.spencer-morais.pt/>
- Reference registry: <https://github.com/StrataMesh-Laboratory/spencer-morais-node>
- Canonical reference identifier for public documentation: `FOG-NODE-PT-SM-001` (`PT-SM-001`).
- Legacy designation: Calhegas Morais Node (CMN), with historical identifiers `FOG-NODE-PT-CM-001` and `PT-CM-001`.

The declared public name is **not** an automatic migration of protocol identities, persistent data, keys, signatures, proofs, account names, origin/Cloudflare routing, or the operator's legal identity (AMCM ENI). Preserve old identifiers where used in exact historical evidence, compatibility data, quotations or prior release specifications. New public-facing material must use the canonical designation. Historical references should be explicitly labelled, not silently rewritten as new evidence.

## Documented target routes

The existing rebranding proposal maps Node services to paths under `https://node.spencer-morais.pt/` (including `/fog/`, `/status/`, `/edge/`, `/edge/api/`, `/gossip/`, `/academy/`, `/origin/`, `/aiops/`, `/sandbox/` and `/fund/`). These are documentation targets; the publication of this note is not a test of live HTTP routing or confirmation of 301 redirects. Confirm service-specific routes and the independently maintained ENI/payment/security-contact destinations before migrating runtime configuration. Do not equate older health snapshots with current health.

## Configured public ingress (28 December 2026, 23:17 UTC)

Administrative readback confirms configured routes for `https://node.spencer-morais.pt/`, `https://node.spencer-morais.pt/edge/` and `https://node.spencer-morais.pt/fund/`. The general host route serves the independent Pages node site; the `/edge/health` and `/edge/agent-catalog.json` paths have explicit service adapters. The navigation adapters intentionally retain legacy Edge and Fund service origins behind their public entry points. This confirms configuration, **not** service health or complete endpoint parity. Existing service origins, OAuth audiences, CORS allowlists, signed identifiers and legacy aliases remain unchanged until each corresponding migration is independently validated.

The first documentation changes were integrated directly on the current main base, preserving the existing PR branches. Implementation changes, workflow edits and deployment remain separate gated work. See the [node registry](https://github.com/StrataMesh-Laboratory/spencer-morais-node) for the public entry point.
