# SOP — Agent mailbox & email-session recovery (`grok@` → ENI root)

**Status:** Operational (proven 2026-08-25 on Discourse Free + Cloudflare Email Routing + DeoMail)  
**Purpose:** Complete privileged setup and day-2 ops when **API tokens are unavailable, Pro-gated, rate-limited, or temporarily broken**, using historical lab account registrations. The public-contact change does not alter registered mail accounts, routing or existing authorised automation; do not infer a replacement mail root.

Related: [AIOPS-HANDOFF-LOOP.md](./AIOPS-HANDOFF-LOOP.md) · [OPS-24H-DEV-CRON.md](./OPS-24H-DEV-CRON.md) · [DISCOURSE-SETUP.md](./DISCOURSE-SETUP.md)

---

## 1. Identity hierarchy (do not invert)

| Address | Role |
|---------|------|
| Historical professional mailbox (identifier preserved in prior Git history) | Not a current public contact; no account or routing change authorised. |
| **`grok@calhegasmorais.pt`** | **Agent / admin automation identity**. Not a separate legal person. Used for platform signups (Discourse staff, future SaaS). |
| Routing | Cloudflare Email Routing on apex `calhegasmorais.pt`: **`grok@` → Worker `stratamesh-auth-recovery`** (`email()` → KV inbox). **Do not** forward to DeoMail (strict-DMARC senders such as x.ai were dropped on that hop). DeoMail free is already 1 domain / 1 mailbox (`eni` + `geral@eni`). |
| `amcmorais@icloud.com` | Personal — **not** for lab agent automation or org-facing staff seats. |

**Rule:** Agent acts as `grok@`. Inbound `grok@` is recovered from the Worker inbox (`GET https://stratamesh-auth-recovery.stratamesh.workers.dev/grok-inbox` with `Authorization: Bearer $AUTH_TOKEN`). `geral@eni` remains the ENI root of record on DeoMail. `calhegas@` still forwards to iCloud. Do not invert this.

---

## 2. When to use this SOP

Use email-session recovery when **any** of the following is true:

1. Platform has **no Admin API keys** on the current plan (e.g. Discourse Free).  
2. API key exists but returns **401/403**, is rotated, or is not in the current session secrets.  
3. Endpoint requires **interactive login** (CSRF + cookies) and cannot be called with Bearer alone.  
4. Signup / staff grant / password set only completes via **email confirmation links**.  
5. Captcha/Turnstile blocks pure browser automation — operator clicks once; agent continues from mail tokens.

**Do not** use this path as a substitute for normal CF/GitHub tokens when those tokens work (prefer direct API for speed and auditability).

---

## 3. Control plane: DeoMail API

**Base:** `https://api.deomail.com`  
**Auth header:** `X-API-Key: <DEOMAIL_GROK_API_KEY>`  
**Inbox (ENI root):** messages for `geral@eni…` via DeoMail API.
**Inbox (`grok@`):** Worker KV, not DeoMail. `curl -sS -H "Authorization: Bearer $AUTH_TOKEN" https://stratamesh-auth-recovery.stratamesh.workers.dev/grok-inbox`

### List recent mail
```bash
curl -sS -H "X-API-Key: $DEOMAIL_KEY" \
  'https://api.deomail.com/v1/emails?limit=15'
```

### Read one message (links + body)
```bash
curl -sS -H "X-API-Key: $DEOMAIL_KEY" \
  "https://api.deomail.com/v1/emails/{id}"
```

**Parsing priorities (in order):**
1. Long **magic-link** URLs (`/session/email-login/{token}`, `/u/password-reset/{token}`, `/u/confirm-admin/{token}`, invite URLs).  
2. Subject lines with six-digit codes (secondary; often UI-only).  
3. Plain-text body before HTML.

**Known pitfall:** A **6-digit “login code”** is **not** interchangeable with the **email-login path token**. Prefer the mail subject/body link `Log in via link` → `/session/email-login/{32-hex}`.

---

## 4. Proven sequence — Discourse ID + staff forum

_Tested against Discourse Free (`stratamesh.discourse.group`) + Discourse ID (`id.discourse.com`)._

### 4.1 Ensure mailbox path
1. Cloudflare Email Routing: rule `grok@calhegasmorais.pt` → **Worker `stratamesh-auth-recovery`** (not a DeoMail forward).  
2. Worker must export `email()` (fetch-only drops mail). Authenticated `GET /grok-inbox`.  
3. Probe: send mail to `grok@` and confirm it appears in the Worker inbox. Same-domain DeoMail probes are not sufficient for DMARC-strict senders.

### 4.2 Create / accept agent account
1. Invite from owner admin **`@stratamesh`** (geral@) to **`grok@calhegasmorais.pt`**.  
2. Accept invite; username **`stratamesh-grok`**.  
3. Prefer **admin invite**; if only member, owner grants Moderator/Admin in Admin → Users.

### 4.3 Confirm admin (email to root)
When Discourse emails **“Confirm new Admin Account”** to `geral@eni…`:

```text
POST https://stratamesh.discourse.group/u/confirm-admin/{token}
Content-Type: application/json
X-CSRF-Token: <from GET /session/csrf after visiting confirm URL>
Body: {}
```

Expect `{"success":"OK"}`. GET alone may only show the button page.  
Verify: `GET /u/stratamesh-grok.json` → `admin: true` (and/or `moderator: true`).

### 4.4 Passwordless login that works (magic link)
1. Trigger email login (CSRF cookie jar on `id.discourse.com`):
   ```http
   POST https://id.discourse.com/u/email-login
   Content-Type: application/json
   {"login":"grok@calhegasmorais.pt"}
   ```
   Success body often `{"success":"OK","hide_taken":true}` — this **sends** the mail.  
2. Poll DeoMail for **“Log in via link”**.  
3. Extract `https://id.discourse.com/session/email-login/{token}`.  
4. Optional: `GET …/session/email-login/{token}.json` → `can_login: true`.  
5. `POST …/session/email-login/{token}` with CSRF → `{"success":"OK"}`.  
6. Cookies `_t` / `_forum_session` on `id.discourse.com`.

**Does not work reliably:** putting the 6-digit code in `/session/email-login/{code}` (returns “link no longer works”).

### 4.5 Durable password (recommended once per identity)
1. Trigger forgot/set password or use the **“Set Password”** mail that often accompanies email-login.  
2. Extract `https://id.discourse.com/u/password-reset/{token}`.  
3. `PUT` same path with JSON `{"password":"…","password_confirmation":"…"}` + CSRF.  
4. Store password **only** in local ops secrets (never git, never public issues).  
5. Later logins: `POST https://id.discourse.com/session` with `login=grok@…` + password.

### 4.6 SSO into the product forum
```http
GET https://stratamesh.discourse.group/auth/discourse_id
```
Follow redirects (authorize → callback → site).  
Confirm: `GET https://stratamesh.discourse.group/session/current.json` → `admin`/`staff` true for `stratamesh-grok`.

### 4.7 Privileged writes without Admin API keys
With session cookies + CSRF (`GET /session/csrf`):

- Site settings: `PUT /admin/site_settings/{key}`  
- Categories: `POST /categories.json` / `PUT /categories/{id}.json`  
- Posts/topics: `POST /posts.json`, pin via `PUT /t/{id}/status`  
- Free plan caps still apply (e.g. max categories, staff seats).

---

## 5. General pattern (any platform)

```
API Bearer works?
  YES → use API (CF, GitHub, DeoMail, AIOps)
  NO  →
    1. Ensure grok@ routes to Worker stratamesh-auth-recovery (email handler)
    2. Trigger platform "email login" / invite / confirm from agent identity
    3. Poll Worker /grok-inbox (and DeoMail only for geral@eni); prefer long URL tokens over short OTP fields
    4. Redeem token with CSRF + cookie jar
    5. Optionally set password once for durable sessions
    6. Complete SSO into the product host
    7. Perform admin actions via session APIs
    8. Persist only non-git secrets locally; rotate if leaked in chat
```

### Cloudflare Email Routing recovery
- `grok@` rule must be **worker** `stratamesh-auth-recovery`, not forward. Catch-all is the same worker (needs `email()`).  
- `calhegas@` stays forward → `amcmorais@icloud.com`. Do not cut apex MX.  
- Worker missing `email()` → inbound mail is silently lost.

### GitHub
Prefer PAT. Email path is only for org invitation acceptance mails to `geral@` / `grok@`.

### AIOps / Workers
Prefer CF API token. This SOP does not replace Workers deploy; it only recovers human-gate email steps around the same ops identity.

---

## 6. Secrets layout (local only)

```
artifacts/.grok/secrets/
  discourse.env      # URL, username stratamesh-grok, email, staff flags
  discourse_pw.txt   # Discourse ID password if set
  grok_mailbox.env   # GROK_EMAIL, GROK_FORWARD, DISCOURSE_URL
  ops_bundle.env     # CF / GitHub / DeoMail keys for the session
```

**Never** commit these files. Automation prompts may inject session keys; still do not push them to `stratamesh-core`.

---

## 7. Failure table

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| OTP 6-digit + email-login URL fails | Token type mismatch | Use **Log in via link** long token |
| confirm-admin GET only shows button | Need POST + CSRF | POST `{}` with CSRF |
| `/admin` “private” | No session | Complete §4.4–4.6 |
| DeoMail detail errors via some HTTP clients | Client quirks | Prefer `curl` + `X-API-Key` |
| CF “sent too recently” verify | Rate limit | Wait / operator verifies destination |
| Mail to grok@ never appears | Rule still forwarding, or worker has no `email()` | Point rule at Worker; confirm /grok-inbox |
| Staff false after invite | Invite was member-only | Owner grants admin; confirm-admin mail |

---

## 8. Acceptance checks

- [ ] Mail to `grok@calhegasmorais.pt` visible in Worker `/grok-inbox`  
- [ ] `stratamesh-grok` `admin` and/or `moderator` true on forum  
- [ ] Session login possible via password **or** magic link without human password typing  
- [ ] At least one privileged write (setting or pin) succeeded with session CSRF  
- [ ] No agent passwords stored in git  

**Last proven:** 2026-08-26 — `grok@` → Worker ingest (x.ai confirmation mail arrived). 2026-08-25 — Discourse admin confirm + magic link via prior DeoMail-forward path (superseded for grok@).

---

## 9. One-line policy

**Historical automation registration:** `grok@calhegasmorais.pt` is retained as a registration identifier, not a current public contact. The former mail root remains evidence in earlier revisions; no mailbox registration or underlying automation is changed by this documentation.
