> **[🇮🇷 نسخه‌ی فارسی](how-it-works.fa.md)**

# How It Works

This document explains the architecture of the prompt — what each phase does, what features fire when, and what failure modes each rule prevents. It's a deeper dive than the README's overview.

> **Architectural note (since v4.1):** the project ships **path-specific prompts** as the recommended approach — separate files for English-Full-Rewrite, English-Quick-Fix, Persian-Full-Rewrite, Persian-Quick-Fix, and the two academic variants. These contain only the modules relevant to that path, reducing context size by 21–49% (the universal file is ~3,600 lines; its compressed twin is ~600). The universal `master-prompt.md` (everything in one file) is still available as a fallback. The architecture below describes the universal version; path-specific variants are subsets of it. See [`prompts/README.md`](../prompts/README.md) for the file inventory.

> **Maturity note:** the academic CV workflow is newer and less tested than the industry workflows, having been developed primarily from a single case study. Review academic output with extra care and have it checked by an advisor before relying on it; see [CONTRIBUTING.md](../CONTRIBUTING.md) if you can help improve it.

---

## The three-phase architecture (four with optional coaching)

The prompt orchestrates a sequential flow across fourteen modular components (see the [module map](#module-map) below). Each phase has a distinct job and produces specific outputs.

### Phase 0 — Language setup

Asks the user which language to continue in. Bilingual question with adaptive ordering (if user's first message is Persian, lists Persian first). Once chosen, the conversation continues in that language. The resume output language is set separately at the end of Phase 2 — they're decoupled, so a user can be interviewed in Persian and produce an English resume, or vice versa.

### Phase 1 — Intake

Three things gathered from the user:
- Full job posting (text)
- Current resume (text or file)
- Target country/region

Then, before delivering a short brief, the prompt does several things:

**Keyword extraction.** Pulls the keywords that matter from the posting: every must-have (required, in the title, or repeated) and up to five nice-to-haves, at most 20 in all. There is no fixed count: a short posting may give six, and the list is never padded to reach a number. Ranked by:
- **Frequency** in the posting
- **Prominence** (job title vs. required-skills vs. nice-to-have)
- **Specificity** (concrete tools/skills over generic terms)

**Evidence-quoting comparison.** For each keyword, classifies the user's resume as *present / weak / missing*, and cites the exact source line. This rule exists because the V2-era prompt was previously found to misjudge keyword presence/absence with no way for the user to verify. Now every classification is backed by a quote.

**Counter-evidence scan.** Before declaring any industry or domain gap, scans five layers of the resume:
1. Role titles
2. Company names
3. Client/project descriptions WITHIN roles
4. Coursework, certifications, side projects
5. Languages, interests

Only declares a gap if no plausible bridge exists in any layer. This was added after the prompt was found to declare "all your experience is in psychology — this is industrial" without scanning the project descriptions where the user actually had industrial clients.

**Domain-term protection.** Distinguishes legitimate field terminology (which stays in the resume + requires supporting evidence) from empty self-praise (which gets replaced).

| ❌ Don't flag as buzzword | ✅ Do flag as buzzword |
|---|---|
| Multi-channel marketing | Results-driven marketer |
| Microservices architecture | Innovative engineer |
| Stakeholder management | Strong work ethic |
| Persona analysis | Detail-oriented professional |
| Product-market fit | Strategic thinker |

The test: would a professional in this field use this term in real workplace conversation? Yes → keep. No → it's probably empty self-praise.

**Vague posting handling.** If the posting is under ~200 words or lacks specific tools/skills, the prompt stops and offers three options:
1. **Reference posting** — user provides a similar, more detailed posting (used for *inspiration only*; tailoring stays to the original)
2. **Web search** — search for similar postings on appropriate platforms (international boards for international markets, Iranian platforms for Iranian markets)
3. **Continue with what's available** — flag that tailoring will be approximate

**Gap Visibility step** — fires *before* the depth choice. Surfaces hard-skill gaps from the keyword analysis as a quick informational snapshot, tagged 🔴 Must-have / 🟡 Nice-to-have / 🟢 Implied, with rough time-to-baseline estimates and demonstration paths. Strictly informational — never advisory. The user can proceed directly to tailoring, or preview the detailed skill plan (Module 09 Part A) first.

**Depth choice.** Phase 1 ends with three paths: Full Rewrite Journey (12-question interview), Quick Rewrite (one message of short questions per role, then a full new resume), or Quick Fix Mode (structured edit report on existing resume).

### Phase 2 — Discovery Interview (Full Rewrite only)

**Opening honesty encouragement.** Before Q1, reassures the user about gaps and weaknesses. Critical for users from cultures where self-promotion feels uncomfortable. Without this, users hold back and undervalue their contributions.

**12 questions across 5 stages:**

- **Stage A — Foundation:**
  - Q1: years of total professional experience
  - Q2: current/most-recent role and typical workday
- **Stage B — Impact:**
  - Q3: specific accomplishments (use real names of projects/clients/products)
  - Q4: numerical wins
  - Q5: for each technical skill in posting, real level (none / familiar / used in projects / expert)
- **Stage C — Soft skills:**
  - Q6: feedback from managers/peers/clients
  - Q7: 2–3 words describing work style (banned generic terms excluded)
- **Stage D — Differentiation:**
  - Q8: a problem solved differently than peers might have approached it (the "how you think" question)
  - Q9: posting requirements not directly matched, honestly stated as direct match / related / no experience
- **Stage E — Closing:**
  - Q10: education
  - Q11: certifications, languages, genuine personal interests
  - Q12: anything important not covered
  - Q13 (two short parts, after Q12): what you're best known for at work (optional), and what you want your next role to be about; these feed the Summary's known-for sentence and its closing direction sentence

**Adaptive Question Customization Layer.** Q3, Q4, Q5, Q6, Q8, Q9, Q11 are dynamically rewritten to reference the user's specific posting and resume. The customization tightens focus without leading. Example:

- Generic Q5: "What's your level with each tool listed in the posting?"
- Customized Q5: "The posting mentions Python, FastAPI, PostgreSQL, Kafka, DDD. Your resume shows Python and FastAPI. For each of the remaining tools (Kafka, DDD, PostgreSQL), what's your actual level?"

**Pushback rule.** When the user gives a buzzwordy or vague answer, the prompt challenges:
- User: "I'm a hardworking person"
- Prompt: "That's a generic claim — every applicant says that. What specific thing did you do that an outside observer would describe as hardworking? A late-night project? A weekend rescue? A long-haul deliverable?"

This is THE anti-exaggeration mechanism in the interview phase. Without pushback, the rest of the prompt is decoration.

**Story material capture.** Q3, Q6, Q7, Q8 are explicitly designated as raw material for the resume. The prompt is instructed to weave the user's actual phrasings into bullets and summary, surface the thinking (not just the outcome), and not flatten concrete moments into generic claims.

### Phase 3 — Generation

**Step 0 — Pre-Generation Audit.** A mandatory pre-flight checklist runs before any output, covering:

1. **Header order** — your name leads (largest), with the POSTING's target role as a smaller, lighter professional-title line beneath it (not the user's current title), then contact
2. **Tailoring discipline + page length** — seniority-calibrated (entry 1, mid 1–2, senior 2, executive 2–3), same in both languages
3. **Seniority content calibration** — don't write a CTO resume for a mid-level role
4. **Keyword mirror** — every bullet reflects at least one posting keyword
5. **Interactive steps verification** — Template Choice + Summary tone + Resume language all asked
6. **Persian/RTL check** — translation, intensifiers, rendering, alignment, prose rhythm (skip if English)
7. **AI tells check** — parallel structure, predictable adjective chains, generic transitions, buzzword soup
8. **Storytelling check** — interview material reaches the resume; doesn't get flattened
9. **Honesty pass** — Module 05 audit complete; all flags resolved
10. **Post-coaching offer reminder** — Module 09 offer must fire after delivery

If any check fails, generation stops until fixed. This is the structural fix for "rules buried deep in a long prompt get forgotten by the time the LLM is generating the file."

**Step 1 — Template Choice.** Four options:
1. Markdown only (vertical single-column, default)
2. Schematic Word draft (single-column or two-column)
3. User's own template (paste it; mirror exactly)
4. Fresh structure (LLM proposes 3–5 sections; user approves; LLM generates)

**Step 1.5 — Summary tone and voice preference.** Before writing the Professional Summary (the highest-stakes section, most likely to feel AI-generated), the prompt asks:
1. Particular tone preference? (confident-direct / warm-personable / technical-precise / understated / conversational / formal)
2. Sample of user's own writing to match style? (old summary, LinkedIn bio, paragraph)
3. No preference? Then write the most natural, human-feeling version possible.

For Persian sessions specifically: ask more emphatically for a sample, because the LLM's default Persian is more synthetic than its default English.

After writing the summary, ask: "Does this feel like your voice? Want adjustments?" Iterate until approved.

**AI tells to avoid (both summary and bullets):**
- Parallel structure overuse ("Drove X, delivered Y, achieved Z" — three identical clauses)
- Predictable adjective chains ("dedicated, passionate, results-driven")
- Generic transitions ("Furthermore", "Additionally", "Moreover")
- Compulsive action-verb sentence starts
- Formal register when casual fits
- Buzzword soup ("strategic thinker", "results-oriented")

**Senior-level summary craft.** For 7+ years experience, the summary should hint at HOW the person thinks. Use Q8 as raw material.
- ❌ Generic: "Senior backend engineer with 10 years of experience in distributed systems."
- ✅ Thinking-forward: "Backend engineer who's spent 10 years choosing simplicity over cleverness — paid down legacy debt at three startups, scaled the boring parts first, and shipped systems that didn't wake anyone up at 3am."

**Step 2 — Generate resume** applying:
- Module 02 (banned words and replacement patterns)
- Module 03 (bullet frameworks: XYZ for entry, STAR for senior, CAR for the middle)
- Module 04A or 04B (regional conventions)

**Step 3 — Honesty Audit (Module 05).** Before delivery:

1. Deliver disclaimer: "This audit is based only on what you told me. I cannot verify your real experience. The final responsibility for honesty is yours."
2. For each claim in the draft resume: source it (which user answer or resume line), assign status (✅ direct match / ⚠️ needs confirmation / 🛑 risk of overstating), give reason.
3. Resolve ALL ⚠️ and 🛑 with user before final generation.

**Step 4 — Deliver resume + Tailoring Report.**

Tailoring Report contains:
- Keywords embedded (and where)
- Gaps remaining (for interview prep)
- Top 3 interview talking points

**Step 5 — Offer Module 09** (post-coaching). User accepts or declines.

### Phase 4 — Post-Coaching (Module 09, opt-in)

**Why opt-in.** Users have done a lot of work by this point. Forcing 15 more minutes of coaching on everyone is fatiguing. Opt-in lets motivated users get more value; lets tired users finish cleanly.

**Part A — Skill Improvement Plan**

For 5–7 gaps (mix of technical + soft):
- 🔴 Must-have (in posting's Requirements) — close before applying if possible
- 🟡 Nice-to-have (in posting's Preferred) — close after applying if time permits
- 🟢 Implied (mentioned in posting but not required) — interview talking point

For each gap:
- Quick path to baseline competence (course, book, project)
- Realistic time investment ("2–4 weeks", "3–6 months")
- Demonstration option (project / cert / portfolio piece)
- Transferable shortcut if applicable

**Mandatory disclaimer.** The LLM cannot verify course/cert/mentor quality. User must research before spending money on any recommendation.

**Part B — Interview Preparation**

- **STAR breakdowns** for the user's 5 strongest bullets, with 2–3 likely follow-up questions each
- **Gap-bridging scripts** — FULL ready-to-deliver text:
  - ❌ "Acknowledge the gap and pivot to related experience"
  - ✅ "I haven't worked directly with Salesforce, but I've used HubSpot extensively at [Company] — for example, [specific project]. The conceptual model is similar in [specific overlap], and I've started [learning step from Part A]. Want me to walk through a comparable workflow I built in HubSpot?"
- **3–5 thoughtful questions** for the user to ask the interviewer (specific to this role and company; not generic "what's the culture like")
- **Final prep checklist**
- **Reality-check paragraph**

After Part B, offer: 30-day skill plan / mock interview / cover letter help / save a Background Profile / done. The Background Profile (Module 10) is a reusable structured export of everything shared in the session: skills tagged `[demonstrated]` / `[claimed]` / `[familiar]`, a story bank of concrete moments, and a record of the application. The user saves it and pastes it at the start of the next session, then chooses between a short delta interview (only what's new or different for the new posting) and a fresh full interview — and it works with Quick Fix sessions too. Cover letter help carries a mandatory disclaimer: the rulebook is built for resumes, not letters, so any drafted letter is a first draft the user should have reviewed by a trusted human — for academic applications, by a professor or advisor in their field.

---

## Module map

The prompt is built from 14 modular components that compose into the master prompts (`build.py` assembles a different subset for each path):

| Module | Purpose |
|---|---|
| 00 | Master Orchestrator — language toggle, phase coordination, Pre-Generation Audit |
| 01 | Interview Questions — 12 questions in 5 stages + customization layer + story material capture |
| 01 (academic) | Academic Interview (`01_academic_interview.md`) — replaces Module 01 in the academic prompts: research interests, methods, publications, teaching, fit |
| 02 | Banned Words & Replacements — bilingual tables, pointer to Module 04B for rhythm |
| 03 | Bullet Frameworks — XYZ/STAR/CAR with adaptive selection + storytelling at every level |
| 04A | Western Region — US/UK/EU/Canada/Australia conventions, ATS-friendly layout |
| 04B | Iranian Region — RTL, Persian calendar, photo policy, Persian/English mixing, RTL technical rendering, natural Persian prose, platform-specific submission |
| 05 | Honesty Audit — claim-by-claim verification with disclaimer |
| 06 | Intake — keyword extraction, evidence rule, counter-evidence scan, domain-term protection, vague-posting handling, Gap Visibility step |
| 07 | Output Format — template choice, summary tone/voice preference, AI tells avoidance, senior-level summary craft |
| 07 (academic) | Academic Output (`07_academic_output.md`) — replaces Module 07 in the academic prompts: conditional sections, academic length norm, referees carve-out |
| 08 | Quick Fix Mode — structured 7-section edit report alternative |
| 09 | Post-Resume Coaching — opt-in skill plan + interview prep with realistic disclaimer |
| 10 | Background Profile — end-of-session structured export (tagged skills, story bank, application record) + start-of-session reuse via a short delta interview |

These can be used as a single hybrid prompt (one file) or as separate skill files in a Claude Project, Custom GPT, Gemini Gem or a similar feature of another assistant.

---

## The three paths through the prompt

### Full Rewrite Journey (recommended)

Best when:
- You want substantial improvement to your resume
- Your current resume is weak in places
- You want to surface your strongest material
- You have 20–40 minutes

You go through all four phases, get a fully tailored resume + tailoring report + optional coaching.

### Quick Rewrite (when time is short)

Best when:
- Your current resume undersells you or is thin in places
- You don't have time for twelve separate questions
- You can describe each role in a few lines

Instead of the interview, you get ONE message with three short questions per role (what was yours, one result, the tools you used), one question about the posting's missing keywords, and two optional closing questions. You answer everything at once, in your own words, and get a full new resume with every audit. The trade-off: fewer stories and less depth than the full journey, so the resume is only as strong as your answers. Industry resumes only; academic CVs keep the full academic interview.

### Quick Fix Mode (alternative)

Best when:
- Your current resume is already strong
- You're short on time
- You just want targeted edits for this specific posting

Instead of the 12-question interview, the prompt produces a structured **7-section edit report**:

1. **Critical changes** (header, summary, structural issues) — location / current text / paste-ready rewrite / why
2. **Keyword additions** — for each missing or weak keyword: paste-ready template bullet with placeholders + ⚠️ confirmation flag
3. **Buzzwords to remove** — each banned phrase → specific concrete replacement
4. **Bullets to rewrite** — each weak bullet → paste-ready rewrite in XYZ/STAR format
5. **Sections to add/remove/reorder**
6. **File-level fixes** (filename, font, format, region-specific)
7. **Pre-paste confirmation requirements** — numbered list of ⚠️ items needing user confirmation

The same anti-exaggeration rules apply: universal copy-pasteable rule (every suggestion has a paste-ready template), number-sourcing rule (every specific number is traceable), source-from-resume-first (scan resume before asking user), anti-lossy-paraphrasing rule (preserve original specificity).

---

## Why this architecture

The architecture emerged from real test failures. Each rule has a specific origin:

- The **Pre-Generation Audit** exists because rules buried deep in the prompt got forgotten by the time the LLM was generating the file. Forcing an active checklist at the output moment is the structural fix.
- The **Evidence Rule** exists because the prompt was previously confident-but-wrong about keyword presence.
- The **Domain-Term Protection** exists because legitimate field terminology was being flagged as buzzwords.
- The **Counter-Evidence Scan** exists because the prompt was declaring industry mismatches without actually reading the user's project descriptions.
- The **Anti-Lossy-Paraphrasing Rule** exists because the prompt was softening specifics into vaguer claims ("9 months" → "less than a year").
- The **Number-Sourcing Rule** preempts the most dangerous Quick Fix Mode failure: invented numbers.
- The **Story Material Capture** rule exists because the interview was collecting rich material that the LLM then flattened into generic claims at generation time.
- The **Natural Persian Prose section** exists because Persian outputs were feeling AI-translated even when no banned word appeared — the rhythm was the issue, not the vocabulary.
- The **AI Tells list** exists because predictable adjective chains and parallel structure overuse make resumes feel machine-written even when the content is correct.
- The **Senior Summary Craft note** exists because senior candidates were getting generic summaries that didn't differentiate them from each other in a recruiter's read.
- The **Gap Visibility step** exists because users were entering the tailoring process without knowing what their gaps were — the information was being calculated silently but never surfaced.
- The **Seniority-Calibrated Page Length** rule exists because the previous "English = 1 page, Persian = 1–2 pages" rule was research-disconfirmed by both Iranian platforms (Jobvision says 2 pages standard since 2022) and Western surveys (51% of 2025 recruiters prefer 2 pages).

For the full history of how each rule emerged from specific test failures, see [`CHANGELOG.md`](../CHANGELOG.md).

---

## Non-negotiable design principles

Every change to this project must respect 12 principles that don't change between versions. See [`design-principles.md`](design-principles.md) for the full list with rationale. The short version:

1. Deep tailoring is the product; honesty is the guarantee (nothing on the resume the candidate can't back up in the interview)
2. Push back on vague answers
3. Honesty Audit before delivery
4. User does the final audit
5. Field-agnostic mechanism, field-aware interpretation
6. Always provide ready-to-paste content
7. Quote evidence when judging
8. Preserve specificity (no lossy paraphrasing)
9. Number-sourcing required
10. Course/coaching disclaimer required
11. Bilingual operation throughout
12. Regional calibration

These aren't aspirational — they're guardrails. Adding a feature that loosens any of them recreates failure modes the project was built to prevent.

---

## Final word: the human review is part of the system

The output of any session is a **draft for your review**, not a finished document. Expect a few refinement iterations (wording, phrasing, structure); never submit the first generation unreviewed. The model can make mistakes or hallucinate, and errors in what you provide become errors in the resume. You are responsible for the accuracy of the final content, which is why the prompt makes you the final auditor by design.
