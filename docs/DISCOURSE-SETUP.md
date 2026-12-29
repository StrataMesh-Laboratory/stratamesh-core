# Discourse setup — stratamesh.discourse.group

**Plan:** Free (Discourse hosting) · **Auth:** Discourse ID · **API keys:** Pro only (not used)

## Accounts

| Username | Email | Role |
|----------|-------|------|
| `stratamesh` | Historical registration email (see Git history) | Owner admin; no registration reassignment |
| `stratamesh-grok` | grok@calhegasmorais.pt → DeoMail ENI | Admin + moderator (ops) |

Historical agent registration: `grok@calhegasmorais.pt`; former forwarding rule preserved in prior Git history, not a current contact or routing instruction.

## Site settings (applied)

- Title: StrataMesh Laboratory  
- Description: pre-testnet Fog/Edge lab · Subjects ≠ objects · GitHub + node links  
- Public contact: Casa Spencer-Morais: [+351 308 800 218](tel:+351308800218). Do not infer a replacement registered email.  
- FAQ URL: https://github.com/StrataMesh-Laboratory/stratamesh-core  
- ToS / Privacy URL: https://node.spencer-morais.pt/<br>
- Login required: false · Invite only: false · Must approve users: false  

## Categories

Announcements · Architecture · Network & Fog · Agents & SCA · Economy & PoC · Contributors · Meta  
(+ General, Staff, Site Feedback — defaults)

## Pinned topics

1. Welcome — StrataMesh Laboratory (pre-testnet) — global pin  
2. Guidelines  
3. Canonical channels — GitHub, node, fund  

## Cross-platform

| System | Integration |
|--------|-------------|
| GitHub | Links in About, welcome, COMMUNITY-CHANNELS.md |
| node.spencer-morais.pt | Forum URL on community / footer surfaces |
| DeoMail | OTP and admin mail for staff accounts |
| Fund | Contributors category + node.spencer-morais.pt/fund |

## Ops login (automation)

1. Password login on https://id.discourse.com (staff password in local ops secrets — not in git).  
2. SSO: GET https://stratamesh.discourse.group/auth/discourse_id  
3. Session cookies → `/admin` and write APIs (CSRF required).  

Free plan: **no Admin API keys**. Staff UI/session only.

## Free plan limits

- Max **10** categories (at capacity with current set).  
- **2** staff seats.  
- No API keys without Pro.

*Last applied: 2026-08-25 by @stratamesh-grok*

## Related ops

When Admin API keys are unavailable (Free plan) or UI automation fails, use **[OPS-EMAIL-AGENT-SOP.md](./OPS-EMAIL-AGENT-SOP.md)** (`grok@calhegasmorais.pt` → DeoMail magic-link / password session).

## Email-session recovery

Staff identity `stratamesh-grok` / `grok@calhegasmorais.pt` under ENI root: full procedure in [OPS-EMAIL-AGENT-SOP.md](./OPS-EMAIL-AGENT-SOP.md) (magic link, confirm-admin POST, password, SSO).
