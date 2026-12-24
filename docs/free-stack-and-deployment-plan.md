# Free stack & deployment plan — Clinic Ops Copilot

> **Status:** plan only, written 2026-12-24. Nothing here has been signed up
> for, deployed, published, or spent on. Every step that creates an account,
> publishes a page, or connects a service needs Divya's approval first.
> **Hard rule that governs this whole document:** the free stack is for a
> **synthetic-data demo only. No real PHI on free tiers, ever.** A real clinic
> deployment is gated behind HIPAA/BAA review (see §3).

How to read this document: **[Fact]** = verified against the provider's
official page in December 2026 (URL cited). **[Estimate]** = our planning
assumption, not a provider promise. **[Decision]** = a choice proposed here
for Divya to approve or change. Free tiers change often — re-check every
cited limit on the day of signup.

Related: [05 Architecture](05-architecture.md) ·
[06 Production readiness](06-production-readiness.md) ·
[07 Security & compliance](07-security-and-compliance.md) ·
[10 Decisions](10-decisions.md) · [Overview / demo](overview.html)

---

## 1. The shape of the plan

Three stages, each with its own gate. We never skip a gate because a free
tier makes it technically possible.

| Stage | What exists | Data allowed | Cost target | Gate to enter |
|---|---|---|---|---|
| **A. Local (now)** | This repo: stdlib Python core, tests, evals, `docs/overview.html` landing/demo | Synthetic only | $0 | — (done) |
| **B. Public synthetic demo** | Landing page + interactive demo on a free static host; optional free API/DB/AI behind it | Synthetic only, labelled on every screen | $0, hard caps | Divya approves accounts + publishing |
| **C. Real clinic pilot** | Authenticated product a clinic actually uses | Real PHI | Paid, budgeted | **HIPAA/BAA gate (§3)** — signed BAAs, security review, clinic agreement |

**[Decision] Recommendation:** build Stage B on Cloudflare (Pages + Workers +
D1) because its free tier is the only one below that is simultaneously
generous, commercially usable, and hard-capped rather than surprise-billed.
Keep the demo fully functional with **no backend at all** first (the current
`overview.html` runs 100% in the browser), and add backend pieces only when
a feature truly needs shared state (saved demo cases, waitlist, feedback).

---

## 2. Verified free-tier facts (December 2026)

### 2.1 Landing page / static hosting

| Option | Verified free limits | Verdict |
|---|---|---|
| **Cloudflare Pages** | **[Fact]** 500 builds/month, 20,000 files per site, 25 MiB max file size, unlimited static requests/bandwidth on Free; Pages Functions billed as Workers (100k requests/day free). Sources: <https://developers.cloudflare.com/pages/platform/limits> · <https://developers.cloudflare.com/pages/functions/pricing> | ✅ **Recommended.** Commercial use allowed, no bandwidth cliff, functions included. |
| GitHub Pages | **[Fact]** Free for public repos; not intended for commercial SaaS / online-business use. Source: <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits> | ⚠️ Fine for a portfolio page; wrong home for a product we may charge for. Also forces the repo public. |
| Vercel Hobby | **[Fact]** Hobby plan is for non-commercial use. Source: <https://vercel.com/pricing> | ❌ A product demo with commercial intent does not fit Hobby terms. |
| Netlify Free | **[Fact]** Credit-based: 300 credits/month on Free, and usage is a hard stop when credits run out. Source: <https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/> | ⚠️ Workable, but builds + bandwidth + functions all draw one small credit pool; easier to hit the wall mid-demo. |
| Hugging Face Spaces | **[Fact]** Static Spaces are free; compute (CPU/GPU) Spaces are paid. Source: <https://huggingface.co/docs/hub/spaces-overview> | ⚠️ Good for an ML showcase mirror, not a product landing page. |

**[Estimate]** Our landing/demo is one self-contained HTML file (tens of KB,
no external assets), so every limit above is orders of magnitude away. The
binding constraint is **terms of use**, not capacity — which is why
Cloudflare wins.

### 2.2 API / compute

| Option | Verified free limits | Verdict |
|---|---|---|
| **Cloudflare Workers** | **[Fact]** 100,000 requests/day on Free, 10 ms CPU time per request. Source: <https://developers.cloudflare.com/workers/platform/limits/> | ✅ **Recommended** for a thin demo API (save synthetic case, waitlist signup, feedback). 10 ms CPU means: no heavy compute in the Worker — call out to an AI API or do it client-side. |
| Pages Functions | **[Fact]** Same Workers free allowance (100k/day). Source: <https://developers.cloudflare.com/pages/functions/pricing> | ✅ Same thing, co-located with the site; prefer this over a separate Worker for Stage B. |

**[Estimate]** A demo doing even 1,000 page views/day with a handful of API
calls each stays far under 100k requests/day. If we ever approach it, that
is a success signal and an upgrade trigger (§9), not an emergency — the free
tier stops rather than bills.

### 2.3 Database

| Option | Verified free limits | Verdict |
|---|---|---|
| **Cloudflare D1** | **[Fact]** Free: 10 databases, 500 MB per database, 5 GB total storage. Source: <https://developers.cloudflare.com/d1/platform/limits/?cf_page=d1-control-plane%2F> | ✅ **Recommended** if Stage B needs persistence: synthetic demo cases, audit-mock entries, waitlist emails. SQLite-shaped, pairs with Workers/Pages Functions. |
| Supabase Free | **[Fact]** 500 MB database, 1 GB file storage, 5 GB egress, 50k monthly active users; free projects pause after inactivity; **no HIPAA claim on the free tier**. Source: <https://supabase.com/kb/faqs/platform/database-only-cost> | ⚠️ Excellent DX (Postgres + auth + storage in one), but pausing breaks a demo link someone opens after a quiet week, and it must never be mistaken for a PHI-ready backend. Viable alternative if we want Postgres + built-in auth for the synthetic demo. |

**[Decision]** Stage B starts with **no database** (browser-only demo, state
resets on reload — actually a feature for a synthetic demo). Add D1 only for
a named need: waitlist, saved synthetic cases, or demo analytics we control.
Never store anything a visitor types that could be PHI; see §6 input rules.

### 2.4 AI / LLM

| Option | Verified free limits | Verdict |
|---|---|---|
| **Mock / rules engine (current)** | **[Fact]** The repo's triage/extraction is deterministic stdlib Python; the browser demo mirrors it in JS. $0, offline, no key, no data leaves the device. | ✅ **Default.** The demo must always work with AI switched off. |
| Groq free tier | **[Fact]** Free access is rate-limited (per-model requests/tokens per minute and day). Source: <https://console.groq.com/docs/rate-limits> | ⚠️ Optional Stage B upgrade for a "live AI" synthetic demo: fast inference, but rate limits mean it can refuse mid-demo — so it sits **behind the mock as fallback**, synthetic prompts only, key server-side in the Worker (never in browser code). |

Rules for any AI call, free or paid:
- Synthetic text only; the same PII-pattern blocking as the core runs first.
- Every extracted field still needs a citation; missing = flagged, never invented.
- Evals before/after any model/prompt change ([08](08-evaluation-plan.md));
  a rate-limited free model is a demo aid, not a quality claim.
- No provider trains on or retains our prompts without Divya approving terms.

### 2.5 Auth, monitoring, analytics, email

| Need | Option | Verified free limits | Rules |
|---|---|---|---|
| Auth (Stage B, if needed) | Cloudflare Access / Supabase Auth | **[Estimate]** Free tiers cover a demo-scale user count; verify current limits at signup. | Demo accounts only; no clinic staff accounts, no PHI behind them. Real auth design is a Stage C decision. |
| Error monitoring | Sentry | **[Fact]** Free tier includes 5k errors/month. Source: <https://sentry.io/pricing/> | Scrub payloads: send error type + stack, **never** message text, case text, or anything user-typed. |
| Product analytics | PostHog | **[Fact]** Free tier includes 1M events/month. Source: <https://posthog.com/pricing> | Event names + counts only ("demo_triage_run"), **no PHI, no free-text properties**, no session replay of case text. Respect Do Not Track / add a plain-English notice. |
| Transactional email | Resend | **[Fact]** Free tier: 3,000 emails/month. Source: <https://resend.com/pricing> | Waitlist/demo notifications only. Never email case content. Sending domain + SPF/DKIM setup is a Monday decision (needs a domain we own). |

**[Estimate]** At demo scale we will use a small fraction of each free
allowance; the risk is not volume, it is accidentally sending sensitive
content to a third party. The scrubbing rules above are the control.

---

## 3. The HIPAA / BAA gate (Stage C — before any real clinic)

**[Fact, from the tiers above]** None of the free tiers in §2 comes with a
HIPAA business associate agreement (BAA) — Supabase's own FAQ makes no HIPAA
claim on free, and the same is true in substance for the others. Therefore:

> **No real PHI on free tiers. Not "a little", not "just for a pilot", not
> "the clinic said it's fine".** If a real clinic wants to try it with real
> data, we stop and clear this gate first.

Gate checklist (all required before Stage C data touches any system):
1. **BAAs signed** with every vendor that would store/process/transmit PHI
   (hosting, database, AI provider, email, monitoring) — which in practice
   means paid, HIPAA-eligible plans or a HIPAA-focused host.
2. **Security review** per [07](07-security-and-compliance.md): encryption in
   transit/at rest, access controls + least privilege, audit log retention,
   backups, incident response, vulnerability management.
3. **Clinic agreement**: scope, roles (who is the covered entity / business
   associate), data ownership, retention/deletion, breach notification.
4. **Clinical safety review**: urgent-escalation recall measured on a real
   eval set, human gate enforced in code, shadow-mode rollout plan
   ([06](06-production-readiness.md)).
5. **Legal/insurance check**: employer side-project policy confirmed,
   business entity + liability insurance considered, no employer IP/data.
6. **Budget approved by Divya**: Stage C is a spending decision, made with
   real quotes, not free-tier arithmetic.

Until then, every screen, doc, and demo says **"Synthetic data only — no
PHI"**, and the product refuses PII-pattern input rather than storing it.

---

## 4. Recommended Stage B architecture ($0)

```
Visitor browser
  └─ Cloudflare Pages (static)          ← docs/overview.html, one file,
       │                                   no external assets, works offline
       ├─ (optional) Pages Functions    ← thin API: waitlist, feedback,
       │    └─ Cloudflare D1            ←   saved synthetic cases only
       │    └─ Groq (synthetic only)    ← optional live-AI demo, mock fallback
       ├─ Sentry (scrubbed errors)      ← no user text, ever
       ├─ PostHog (counts only)         ← no PHI, no free-text properties
       └─ Resend (waitlist email)       ← no case content, ever
```

Why this shape:
- **Static-first:** the demo is fully interactive with zero backend, so it
  cannot break because a free database paused or an AI rate limit hit.
- **One vendor core** (Cloudflare) = one account, one dashboard, one set of
  limits to watch; everything else is optional and removable.
- **Hard caps, not surprise bills:** Pages/Workers/D1 free tiers stop at
  their limits instead of charging. (Still set the guardrails in §8.)
- **Portable:** a single HTML file + a thin API can move hosts in an
  afternoon; no lock-in at demo stage.

Alternatives kept on the table: Supabase instead of D1+Access if we want
Postgres/auth quickly for the synthetic demo; Netlify if Cloudflare signup
hits a snag; GitHub Pages only for a public portfolio mirror, never the
product home; Vercel only on a paid/commercial-appropriate plan.

---

## 5. What goes where (data rules)

| Data | Allowed in Stage B? | Where |
|---|---|---|
| Synthetic demo cases (ours, labelled) | ✅ | Browser, D1 |
| Visitor-typed text in the demo | ⚠️ Browser only; PII patterns blocked; never sent/stored unless a feature explicitly needs it and Divya approved it | Browser memory |
| Waitlist email addresses | ✅ with consent + plain-English notice | D1 / Resend |
| Analytics events (counts, no text) | ✅ | PostHog |
| Error reports (scrubbed) | ✅ | Sentry |
| Real patient/clinic data (PHI) | ❌ **Never in Stage B** | Nowhere — Stage C gate (§3) |
| Employer data/IP | ❌ Never | Nowhere |
| Secrets / API keys | Server-side env/vault only, never in browser code or git | Cloudflare env vars |

---

## 6. Demo input safety (already in the product, keep it everywhere)

- Synthetic presets are the primary path; free-text input is labelled
  "synthetic text only — do not paste real patient information".
- PII-pattern scan (SSN, phone, email, MRN-like numbers) blocks
  triage/export and explains why — mirroring `src/pacopilot/validation.py`.
- Approval gate: named reviewer + timestamp + complete checklist before any
  "export"; audit-mock entries record every action. No auto-submit, ever.
- The words "Synthetic demo — no PHI" appear in the hero, on the demo
  panels, and in the footer of `docs/overview.html`.

---

## 7. Auth & audit (Stage B vs Stage C)

- **Stage B:** no login needed for the public demo. If we add saved cases or
  an admin view, use the host's free auth (Cloudflare Access or Supabase
  Auth) with demo accounts only. The audit log in the demo is a **mock**
  (browser-side hash chain) that demonstrates the concept; it is not a
  compliance record and is labelled as such.
- **Stage C:** real identity (SSO/MFA), role-based access (front desk /
  nurse / reviewer / admin), server-side append-only audit with retention,
  and break-glass procedures — designed in [06](06-production-readiness.md)
  and [07](07-security-and-compliance.md), funded as part of the gate.

---

## 8. $0 guardrails (so "free" stays free)

1. **No card on file where avoidable;** if a provider requires one, Divya
   decides explicitly and we set billing alerts at $1 before anything else.
2. **Hard-cap services only** for anything usage-based (Pages/Workers/D1
   free tiers stop; avoid open-ended pay-as-you-go toggles).
3. **Usage check ritual:** monthly 5-minute look at Cloudflare / Sentry /
   PostHog / Resend usage vs. free limits; log it in
   [10 Decisions](10-decisions.md). **[Estimate]** demo traffic should sit
   under 10% of every limit; anything above that gets investigated, not
   auto-upgraded.
4. **Rate-limit our own API** (per-IP caps on Functions) so a bot cannot
   burn the 100k/day allowance or the Groq quota.
5. **No paid add-ons, domains, or plans** without Divya's approval; a custom
   domain is the one likely early purchase (~annual registration) and is a
   deliberate decision, not a checkout upsell.
6. **Kill switch:** know how to unpublish the Pages site and revoke API keys
   in under 5 minutes; write the steps down at setup time.

---

## 9. Upgrade / compliance triggers (when free stops being right)

| Trigger | Response |
|---|---|
| A real clinic wants a pilot with real data | **Stop. HIPAA/BAA gate (§3).** Paid, compliant stack; budget + legal first. |
| Demo traffic nears a free limit (builds, requests, DB size) | Celebrate, then decide: optimize, or upgrade that one service with Divya's approval. |
| Waitlist/feedback volume justifies email at scale | Resend paid tier or a proper mailing-list tool; still no case content in email. |
| AI demo quality/rate limits frustrate visitors | Evaluate a paid AI tier **for synthetic demo traffic only**, with evals before/after. |
| We start charging money | Commercial terms everywhere (hosting, AI, email), business entity, tax/insurance review. GitHub Pages / Vercel Hobby were never eligible for this — another reason for Cloudflare. |
| Any vendor changes free terms or limits | Re-check §2 citations; the static-first design means we can move hosts quickly. |

---

## 10. Monday steps (week of 2026-12-28, with Divya — nothing before)

Ordered; each step needs Divya's go-ahead in the session. Times are
**[Estimates]** for planning, not commitments.

1. **Decide** (15 min): approve Cloudflare as Stage B home, or pick an
   alternative from §2; decide custom domain now vs. `*.pages.dev` first.
2. **Accounts** (20 min): create Cloudflare account with the project email;
   enable MFA; confirm no card / billing alert if a card is required.
3. **Publish the demo** (20 min): deploy `docs/overview.html` to Cloudflare
   Pages (direct upload or Git integration — decide repo visibility first;
   the repo is private, so direct upload or a deploy-only public mirror).
   Verify: page loads, demo works, "Synthetic — no PHI" labels visible,
   mobile layout OK.
4. **Guardrails** (15 min): usage alerts where available, API rate limits if
   Functions are enabled, kill-switch steps written into
   [10 Decisions](10-decisions.md).
5. **Optional, only if wanted** (30–60 min): waitlist form → D1 + Resend;
   Sentry + PostHog with the scrubbing rules in §2.5; Groq key server-side
   with mock fallback. Each is separable — none blocks the demo.
6. **Record** (10 min): log decisions, account names (never passwords/keys),
   URLs, and re-check dates for §2 limits in [10 Decisions](10-decisions.md)
   and the CHANGELOG.
7. **Share deliberately**: demo link goes to named people first (interview
   targets from [03](03-user-personas-and-interview-guide.md)), with the
   synthetic-data framing, before any public posting.

Explicitly **not** on Monday: real clinic data, PHI of any kind, paid plans,
auto-submit of anything, employer systems, or publishing claims we cannot
back with evals.

---

## 11. Open decisions for Divya

- Cloudflare Pages vs. alternative host (§2.1); custom domain now or later?
- Public demo link immediately, or named-people-only first?
- Waitlist/feedback collection in Stage B, or demo-only?
- Live-AI (Groq) demo toggle, or rules-mock only until evals are stronger?
- Analytics/monitoring on from day one, or add when traffic exists?
- Who besides Divya gets account access (recovery, bus-factor)?

---

## Sources (official pages, verified December 2026)

- Cloudflare Pages limits — <https://developers.cloudflare.com/pages/platform/limits>
- Cloudflare Pages Functions pricing — <https://developers.cloudflare.com/pages/functions/pricing>
- Cloudflare Workers limits — <https://developers.cloudflare.com/workers/platform/limits/>
- Cloudflare D1 limits — <https://developers.cloudflare.com/d1/platform/limits/?cf_page=d1-control-plane%2F>
- GitHub Pages limits — <https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits>
- Vercel pricing (Hobby = non-commercial) — <https://vercel.com/pricing>
- Netlify credits — <https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/>
- Supabase free-tier FAQ — <https://supabase.com/kb/faqs/platform/database-only-cost>
- Groq rate limits — <https://console.groq.com/docs/rate-limits>
- Sentry pricing — <https://sentry.io/pricing/>
- PostHog pricing — <https://posthog.com/pricing>
- Resend pricing — <https://resend.com/pricing>
- Hugging Face Spaces overview — <https://huggingface.co/docs/hub/spaces-overview>

*Free tiers change. Re-verify every limit above on the day of signup, and
update this file with the new date.*
