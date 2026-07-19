# Examples

> **[🇮🇷 نسخه‌ی فارسی](examples.fa.md)**

This document shows what the prompt looks like in real use. Examples are sanitized — personal details removed, content representative of real test sessions.

> 🚧 *Examples are being added as tests complete. Want to contribute one? See [CONTRIBUTING.md](../CONTRIBUTING.md).*

---

## Example 1 — Backend developer applying to a European role

**Scenario:** Senior backend engineer (10+ years, Iranian) applying to a mid-level backend role in Italy. Persian conversation language, English resume output.

**What worked:**
- Adaptive customization tuned Q5 to ask specifically about Domain Driven Design, Kafka, PostgreSQL — the exact stack in the posting
- Down-calibration trimmed CTO-flavored claims to match the 3–4 year mid-level role
- Honesty Audit flagged "Kafka experience" — user only had one project; resume softened to "Familiarity with Kafka"

**What the rewrite captured (and didn't):**

✅ **Kept** — Python expertise, FastAPI, PostgreSQL, RESTful API design, real production deployment metrics

✅ **Adjusted** — "Built single-handedly from scratch" softened to "Designed and developed" (the verb implies the action without bragging)

❌ **Cut** — DeFi/leverage/FIX 4.4 detail (irrelevant to generic backend role)

❌ **Cut** — Team leadership scope detail (posting was individual contributor)

---

## Example 2 — Social media manager applying to a fashion brand

**Scenario:** Social media manager (5 years, Iranian) applying to a fashion brand position. Persian throughout.

**What worked:**
- Counter-Evidence Scan caught that user had B2B/industrial client experience within marketing roles (initial reaction would have been "all your work is in psychology, this is fashion")
- Adaptive customization asked about brand/persona alignment specifically because the role emphasized brand storytelling

**What the rewrite captured:**

✅ Real, sourced organic-growth numbers (roughly 5x follower growth in under a year)
✅ Multi-project management framing
✅ Photography/film direction experience for the creative team management requirement

❌ **Honest gaps acknowledged** — no prior fashion/lifestyle brand experience (flagged for interview prep, not hidden)

---

## Example 3 — Quick Fix Mode for a marketing role

**Scenario:** User has a decent resume, applying to a Jobvision posting. Just wants targeted edits.

**Output structure:**
- Section 1 (Critical changes) — 3 items
- Section 2 (Keyword additions) — 4 missing keywords, each with ready-to-paste template bullet + ⚠️ flag
- Section 3 (Buzzwords to remove) — 5 phrases with concrete replacements
- Section 4 (Bullets to rewrite) — 6 weak bullets converted to XYZ/STAR format
- Section 7 (Pre-paste confirmations) — 8 items needing user confirmation

---

## What to contribute as an example

If you'd like to share a test session as a public example:

1. Sanitize all personal information (real name, phone, email, specific employers)
2. Either keep the job posting industry-agnostic or describe it generally
3. Include: what the LLM did well, what it did poorly, what surprised you
4. Open a PR adding your example to this file

The most useful examples are the ones where the prompt *fails* in interesting ways — those teach more than the successes.
