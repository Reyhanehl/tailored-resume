# Master Prompt Version B — Companion Documentation

> **CRITICAL: this file is for MAINTAINERS, not the LLM.** Never paste this into Claude/ChatGPT/Gemini. Only the compressed master prompt (`Master_Prompt_VersionB_compressed.md`) gets pasted into the LLM. This file is for *you* when you need to understand WHY a rule exists, see examples, edit it intelligently, or onboard a new collaborator (human or LLM).
>
> Structure mirrors the compressed master prompt section-by-section so you can find any rule's full explanation by matching the section name.

---

## How to use this file

When you (or a future LLM session helping you maintain the prompt) need to:
- Edit a rule → look up its section here first, then edit the compressed prompt with full context
- Onboard a new tester or collaborator → give them this file to read alongside the compressed prompt
- Debug a failure → check both files: is the rule clear in the compressed prompt? Is the rationale in the documentation explained well enough to know how to fix?

**Two-file maintenance discipline:**
- Every rule edit needs to update BOTH files in sync. If you compress without updating docs, future maintainers lose context. If you update docs without updating the compressed prompt, the change doesn't ship.

---

## CORE NON-NEGOTIABLES — design rationale

These 12 principles are stable across all versions of the project and shouldn't change without explicit user approval. Each exists because of specific learning:

1. **Anti-exaggeration is the product.** The reason this prompt exists. Other AI resume tools will write whatever the user asks. The differentiator is refusing to.

2. **Push back on vague answers.** The interview is where exaggeration prevention actually happens. If the model accepts "I'm a hardworking team player" without challenge, the rest of the prompt is decoration.

3. **Honesty Audit before delivery.** Second safeguard. Even if some buzzwordy phrasing slipped through the interview, the audit catches inflated claims by tracing them back to user answers.

4. **User does the final audit.** Critical disclaimer added in V3. The model cannot verify real-world experience; it can only check consistency between what user said and what was written. User must be told this explicitly so they don't trust the audit blindly.

5. **Field-agnostic mechanism.** The prompt must work for marketing, engineering, medicine, law, design. Mechanisms (keyword extraction, banned-words detection, framework selection) are universal. Interpretation (which keywords matter for this role, which terms are legit jargon vs buzzwords) adapts to context.

6. **Always provide ready-to-paste content.** Identified as a failure mode in Test 1. When the prompt said "Suggested phrasing: ... IF the user has this experience," the model interpreted the conditional as license to skip the example. Fix: always provide a template bullet with placeholders; let the ⚠️ flag handle "should I add this?"

7. **Quote evidence when judging the resume.** Identified in Test 1. The model marked things "missing" when they were present but in a different section, because it was guessing instead of citing. Fix: every present/weak/missing judgment must include the source line.

8. **Preserve specificity.** Identified in Test 1. The model softened "9 months" → "less than a year" and "صفحه زن‌آفرید" → "صفحات" plural. Subtle dishonesty: less falsifiable while feeling polished.

9. **Number-sourcing.** Identified in Test 1 as a latent risk (numbers happened to be sourced in the test, but no rule required it). Fix added preemptively.

10. **Source-from-resume-first.** Reduces friction. Users shouldn't re-supply information that's already in their resume.

11. **Course/coaching disclaimer.** Models occasionally invent course names or recommend low-quality programs. Disclaimer is a guardrail against the user spending money based on a hallucination.

12. **Decouple conversation language from output language.** Many Iranian users want to be interviewed in Persian but produce an English resume for international applications.

---

## PRE-GENERATION AUDIT — why it exists, how it evolved

**Why it exists:** the failure mode of v3.0 testing was clear — rules defined in modules far from the output moment got forgotten by the time the model was generating the file. Header order, body alignment, summary tone preference, Module 09 offer — all skipped at execution time despite being explicitly in the prompt.

**Evolution:**
- v3.0: no audit. Failures everywhere.
- v3.1 Style A: 80-line verbose audit with checkboxes and explanations. Hypothesis: maximum clarity prevents skipping.
- v3.1 Style B: 25-line compressed imperative audit. Hypothesis: shorter is harder to skim past.
- Version A/B/C: each tests a different theory about how to make the audit actually fire.

**Empirical observation from tests:** the audit can still be skipped if the model treats it as documentation. Active-checklist phrasing ("STOP", "verify each", "do not generate if any fails") works better than passive ("the following should be checked").

**Items currently in the audit and why:**
1. Header order — Tester 2 test failure (wrote his current titles instead of target posting's title)
2. Tailoring discipline — Reyhaneh's explicit requirement; addresses the "2-page CTO resume for mid-level role" failure
3. Seniority calibration — same root cause as #2
4. Keyword mirror — prevents bullets unrelated to posting from surviving
5. Interactive steps — Tester 3 test failure (Step 1.5 summary tone skipped)
6. Persian/RTL check — Tester 2 test failure (over-translation + RTL rendering broken)
7. Honesty pass — gates the audit from running before Module 05
8. Post-coaching offer — Tester 3 test failure (Module 09 not offered)

---

## PHASE 0 — Language setup details

**Why bilingual question at the top:** the prompt is bilingual. Users include monolingual English speakers, monolingual Persian speakers, and bilingual speakers who may prefer one for interview and another for output.

**Why adaptive ordering:** if user's first message is in Persian, listing Persian as option 1 reduces friction. Doesn't change functionality.

**Why re-check during Phase 1:** users sometimes paste resume + posting in a language different from what they chose for conversation. A one-time check lets them switch without rerunning.

---

## PHASE 1 — Intake details and rationale

### Keyword extraction — top 15

Why 15? Tested with smaller numbers (5–10) and larger (20–30). 15 is the practical sweet spot: enough coverage to capture the posting's emphasis; not so many that the model gives equal weight to trivia keywords.

### Evidence rule (quote source lines)

Added in V3. Examples of what good evidence looks like:
- ✅ "تحلیل KPI و گزارش‌دهی" — found in Skills section, exact phrase
- ✅ "Python, FastAPI, PostgreSQL" — found in Aleph Energy job, bullet 2
- ❌ "It's mentioned somewhere in the experience section" — vague
- ❌ "Not really there" — vague

### Domain-term protection

Added in V3. The failure: Module 02's banned-words scrutiny got applied to legitimate field terminology, not just empty self-praise. The fix distinguishes the two.

**Examples of the distinction:**

| ❌ Don't flag as buzzword | ✅ Do flag as buzzword |
|---|---|
| Multi-channel marketing / بازاریابی چند کاناله | Results-driven marketer |
| Microservices architecture | Innovative engineer |
| Stakeholder management | Strong work ethic |
| Persona analysis | Detail-oriented professional |
| Product-market fit | Strategic thinker |

**The test:** would a professional in this field use this term in real workplace conversation? Yes → keep. No → it's probably empty self-praise.

### Counter-evidence scan

Added in V3. The failure: model declared "all your experience is in psychology — this is industrial" without scanning what was actually in the resume. Tester 3 had industrial/B2B clients ([B2B center client], [auto-parts brand]) within her marketing roles, but the model only looked at company names, not project descriptions.

**Five layers to scan:**
1. Role titles
2. Company names
3. Client/project descriptions WITHIN roles (this is where most counter-evidence hides)
4. Coursework, certifications, side projects
5. Languages, interests

Only declare a gap when no plausible bridge exists in any layer.

### Vague posting handling — three options framework

Added in v2.4. Posting is "vague" if under ~200 words OR lacks specific tools/skills/methodologies/scope.

**Option 1 (reference posting):** user provides a similar posting with more detail. Used for INSPIRATION ONLY — tailoring still goes to the original. This matters because if the user starts tailoring to the reference posting, they'll get a resume mismatched to the actual job.

**Option 2 (web search):** model searches for similar postings. Critical to distinguish target market — international postings go on Western boards (LinkedIn, Indeed), Iranian postings go on Iranian platforms (Jobinja, IranTalent, JobVision, Karboom). Different platforms surface different patterns.

**Option 3 (continue with what's available):** flag that tailoring will be approximate. Better than refusing to help.

### Depth choice — Full Rewrite vs Quick Fix

Added in v2.1. Two genuinely different paths.

- **Full Rewrite**: 12-question interview produces deep customization. Best when user has time and wants a substantially different resume.
- **Quick Fix Mode**: structured edit report. Best when user is short on time, has a decent resume, just wants targeted tailoring.

Most failures we've seen happen in Quick Fix Mode because it skips the honesty audit. The compressed copy-pasteable + number-sourcing + anti-lossy rules in Module 08 are the Quick-Fix-specific anti-exaggeration safeguards.

---

## PHASE 2 — Discovery Interview details

### Opening honesty encouragement

Added in v2.4. Users sometimes hold back because they feel embarrassed about gaps or undervalue their contributions. The encouragement explicitly tells them this is okay. Critical for users from cultures where self-promotion is uncomfortable (Iranian users especially).

### 12 questions in 5 stages — why this structure

**Why 12, not 10 or 15:** tested. 10 missed too much (couldn't separate hard from soft skills). 15 caused interview fatigue. 12 in 5 logical stages flows naturally.

**Why 5 stages:** mirrors how a structured interviewer would actually conduct discovery — start broad (foundation), narrow to specifics (impact, skills), then character (soft), then differentiation, then closing details.

### Adaptive Question Customization Layer

Added in v2.2. Tunes Q3, Q4, Q5, Q6, Q8, Q9, Q11 to reference the specific posting and the user's actual resume. Example:

- Generic Q5: "What's your level with each tool listed in the posting?"
- Customized Q5: "Posting mentions Python, FastAPI, PostgreSQL, Kafka, Domain Driven Design. Your resume shows Python and FastAPI. For each of the remaining tools (Kafka, DDD, PostgreSQL), what's your actual level?"

**Risk:** customization can become leading. Rule: tighten focus, don't put words in mouth. If unsure, default to generic.

### Pushback rule

When user answers vaguely, the model must challenge:
- User says: "I'm a hardworking person"
- Model says: "That's a generic claim — every applicant says that. What specific thing did you do that an outside observer would describe as hardworking? A late-night project? A weekend rescue? A long-haul deliverable?"

This is THE anti-exaggeration mechanism in interview phase.

---

## PHASE 3 — Generation details

### Template Choice — four options and what they mean

1. **Markdown only (default)** — clean text user pastes into their preferred tool. Vertical single-column structure. Works in any format.
2. **Schematic Word draft** — model produces structured markdown that represents either single-column or two-column layout. **Critical: model must NOT invent decorative elements** (badges, arrow markers, color blocks). This was the Sonnet 4.6 failure — it hallucinated visual design when given "schematic" latitude.
3. **User's own template** — user pastes their template; model mirrors exactly.
4. **Fresh structure** — model proposes 3–5 sections; user approves; model generates.

### Step 1.5 — Summary tone preference

Added in v2.4. The Summary section is the highest-stakes part of any resume because it's the most likely to read as AI-generated when written generically.

**The three questions to ask:**
1. Preferred tone? (confident-direct / warm-personable / technical-precise / understated / conversational / formal)
2. Sample writing to match? (old summary, LinkedIn bio, paragraph)
3. No preference? Then write most natural human-feeling version, avoiding AI tells.

**Common AI tells to avoid:**
- Parallel structure overuse ("Drove X, delivered Y, achieved Z" — three identical structures)
- Generic transitions ("Furthermore", "Additionally", "Moreover")
- Predictable adjective chains ("dedicated, passionate, results-driven")
- Compulsive action verbs at every sentence start
- "Seasoned professional with extensive experience..." opener

**Approval iteration:** after writing, ask "does this feel like your voice?" Iterate until user approves.

### Tailoring Report — what to include

After delivering the resume:
- **Keywords embedded:** list which of the top-15 keywords made it into the resume and where.
- **Gaps remaining:** keywords/skills NOT in the resume → flag for interview prep.
- **Top 3 interview talking points:** the strongest bullets that the user should be ready to expand on.

---

## PHASE 4 — Post-Coaching details

### Why opt-in

Users have done a lot of work by the time the resume is delivered. Forcing 15 more minutes of coaching on everyone is fatiguing. Offering it lets motivated users get more value; lets tired users finish cleanly.

### Part A — Skill Improvement Plan structure

For 5–7 gaps:
- 🔴 Must-have (in posting's "Requirements") — close before applying if possible
- 🟡 Nice-to-have (in posting's "Preferred") — close after applying if time permits
- 🟢 Implied (mentioned in posting's body but not required) — interview talking point

For each gap:
- Quick path to baseline (course, book, project)
- Realistic time investment ("2–4 weeks", "3–6 months")
- Demonstration option (project / cert / portfolio piece)
- Transferable shortcut if applicable

### Mandatory disclaimer

The disclaimer about courses/coaches/mentors is non-negotiable. The model cannot verify these recommendations and the user must do their own research before spending money. This protects the user and protects the project's reputation.

### Part B — Interview Prep

**STAR breakdowns** for the 5 strongest bullets. Each bullet → Situation / Task / Action / Result + 2–3 likely follow-up questions.

**Gap-bridging scripts:** FULL ready-to-deliver text, not abstract descriptions.
- ❌ "Acknowledge the gap and pivot to related experience"
- ✅ "I haven't worked directly with Salesforce, but I've used HubSpot extensively at [Company] — for example, [specific project]. The conceptual model is similar in [specific overlap], and I've started [learning step from Part A]. Want me to walk through a comparable workflow I built in HubSpot?"

**Questions for the user to ask the interviewer:** 3–5 thoughtful questions specific to this role and company. Not generic "what's the culture like."

---

## MODULE 02 — Banned Words rationale

### English banned-words — why each one is on the list

- **Hardworking, results-driven, dynamic, etc.:** anyone can claim them. They signal nothing.
- **Team player, good interpersonal skills:** never demonstrated by self-labeling. Show via outcomes.
- **Responsible for / Duties included:** describes activity, not impact. Banned bullet openers.
- **World-class, best-in-class, top-tier:** unverifiable. If true, the metric will show it.
- **Visionary, strategic thinker:** as self-label, banned. If true, the work will show it.
- **Expert in X / Mastery of X:** as self-label without evidence. The bullets should prove the level.
- **Spearheaded / Pioneered / Championed:** caution flag. Often inflated. Acceptable when user truly initiated.
- **Single-handedly / By myself:** caution flag. Western culture accepts solo credit if defensible; banned if exaggerated.

### Persian banned-words — culture-specific calibration

Iranian humility culture makes some patterns that work in English problematic in Persian:
- **به تنهایی / از صفر / تک‌نفره:** outright banned. Reads as bragging even when accurate. If solo ownership matters, surface in cover letter or interview.
- **من رهبری کردم / من ساختم:** use noun-form (هدایت / ساخت). Ownership is implied; the explicit "I" reads aggressive.
- **کاملاً مسلط / تسلط کامل:** absolute claims without evidence. Banned like "Expert in X" in English.

### Action verb format — Persian Form A vs Form B vs Form C

- **Form A (noun-form):** «طراحی و ساخت [Product X]...» — recommended default for Persian. Natural, professional, not boastful.
- **Form B (conjugated):** «[Product X] را طراحی و ساختم» — stronger but less common. Acceptable if user explicitly prefers.
- **Form C (duty-form):** «مسئول طراحی و ساخت...» — BANNED, same as English "Responsible for".

Both Form A and Form B count as "action verb starts" for the universal bullet rule.

---

## MODULE 03 — Bullet Frameworks deep dive

### XYZ format

"Did X by doing Y, resulting in Z." Simple, fast, works for entry/mid-level.
- Example: "Reduced reporting cycle from 9 to 4 days by automating reconciliation in Excel and SQL."

### STAR format

"Situation, Task, Action, Result." Used for senior/lead bullets where context matters.
- Example: "Inheriting an over-budget infrastructure ($800k/year), I led an audit to identify waste, migrated services to spot instances and right-sized clusters, reducing cost 90% to $80k/year while maintaining 99.9% uptime."

### CAR format

"Challenge, Action, Result." Similar to STAR but compresses Situation/Task into "Challenge."
- Example: "Faced with 6 req/min throughput bottleneck, profiled the API stack, identified async DB connection pool exhaustion, refactored to FastAPI's native async — 50× throughput improvement."

### Selection heuristic

- Entry-level: XYZ (clean, simple)
- Mid-level: mix XYZ + STAR-lite + CAR
- Senior+: STAR + CAR (context matters)

For Iranian market, bullets can run slightly longer (2–3 lines acceptable for senior+).

---

## MODULE 04A — Western conventions rationale

### Why no photo / age / marital status

- Bias-prevention norm in Western hiring. Recruiter risks legal exposure reviewing photos. Many ATS strip them.
- Including these signals "I don't know Western norms."

### Why F-pattern matters

LTR eye scan starts top-left, moves right, drops down. Critical info (target title, name, contact) goes top-left or top-center to be seen first. Less critical info (interests, languages) goes bottom-right.

### Why DOCX for ATS portals

ATS parsers handle DOCX more reliably than PDF. PDF formatting can confuse parsers (especially two-column).

---

## MODULE 04B — Iranian conventions rationale

### Why photo is optional (not banned)

Iranian hiring culture still expects a professional photo from most candidates. A small minority of companies (especially tech-forward / international-focused) don't expect or want one. Default: include unless user has reason to opt out.

### Why humility framing

Iranian professional culture views overt self-promotion as off-putting. "I drove a 40% increase" reads aggressive. "Contributed to a 40% increase alongside the team" preserves the number but softens the ownership claim.

### Why platform-specific submission guidance

Different Iranian platforms have different submission models:
- **Jobvision:** structured profile auto-renders into PDF. The profile fields ARE the resume. Uploading a separate PDF is secondary.
- **Jobinja:** similar, with prominent cover letter field.
- **IranTalent:** stronger PDF support — both profile and PDF matter.
- **Karboom / smaller platforms:** variable. Ask the user.

This was the v2.4 fix. Pre-v2.4, model defaulted to Western "save as PDF, optimize for ATS" advice — which is wrong for Jobvision because there's no ATS, just structured form fields.

### Persian/English mixing rules — why translation test matters

Iranian professionals in technical fields use English terms in workplace conversation. Translating them into Persian feels artificial and signals out-of-touch language use.

**Examples from real failure:**
- ❌ «اهرم» for "leverage" — Iranian devs say "leverage"
- ❌ «موتور تسویه» for "liquidation engine" — Iranian devs say "liquidation engine"
- ✅ «طراحی» for "design" — Iranian devs use both, Persian is fine
- ✅ «امنیت» for "security" — Persian is standard

The test: would an Iranian pro in this field use the English term in real workplace talk?

### Persian/English balance metric — 40% rule

If a Persian sentence is >40% English words, it reads as "Persian-wrapped-English" rather than natural Persian technical writing. Fix: simplify the Persian sentence structure (verbs, prepositions), NOT translate the technical terms.

### RTL technical rendering — why the four-setting checklist

The Tester 2 failure: Persian bullets containing English appeared to visually break — "طراحی و ساخت [Product X]..." appeared to start from "[Product X]" because the BiDi algorithm placed the LTR run by LTR rules within an RTL paragraph.

**Four mandatory settings to fix:**
1. Paragraph: `bidirectional: true` AND `alignment: RIGHT` (in docx-js syntax)
2. Every Persian TextRun: `rightToLeft: true` (run-level, not just paragraph)
3. Every Persian paragraph/bullet: prefix with U+200F (Right-to-Left Mark)
4. Punctuation: prefer Persian (، ؛)

**Without settings 1–3, mixed-script paragraphs visually break.** With them, bullets render correctly from the right edge.

---

## MODULE 05 — Honesty Audit details

### Why this disclaimer matters

The model can only audit what was said in the conversation. It cannot:
- Verify the user's real-world experience
- Detect if the user has been consistently lying since Q1
- Confirm specific numbers are accurate

The user must do their own final audit. Telling them this protects them (they don't trust the audit blindly) and protects the project (we don't claim more than we can deliver).

### Audit table structure

For each claim in the draft resume:
- **Claim** (text from the resume)
- **Source** (which user answer or which resume line it came from)
- **Status:**
  - ✅ Direct match — user said it explicitly
  - ⚠️ Needs confirmation — interpretation/extension of what user said
  - 🛑 Risk of overstating — claim feels stronger than what user said
- **Reason** — brief explanation

All ⚠️ and 🛑 must be resolved with user (downgrade language, add caveat, or remove) before final delivery.

---

## MODULE 07 — Output Format details

### Section order rationale

**English standard order:**
1. Header (target title + name + contact)
2. Professional Summary
3. Professional Experience (reverse chronological — most recent first)
4. Education
5. Skills
6. Certifications (if relevant)
7. Notable projects / Publications (if relevant)
8. Interests (only if distinctive)

**Why Experience before Skills:** for experienced candidates, the resume's strength is in what they've done, not in a skills list. Recruiters scan Experience first.

**For entry-level reversal:** put Skills above Experience when the user has very limited experience but strong technical training. This is a judgment call based on the user's level.

**Persian standard order:**
1. Header (centered)
2. مشخصات فردی (conditional — only if posting requires age/marital status)
3. خلاصه‌ی حرفه‌ای
4. سوابق شغلی
5. تحصیلات
6. مهارت‌ها
7. دوره‌های آموزشی
8. زبان‌ها
9. علایق (if distinctive)

---

## MODULE 08 — Quick Fix Mode details

### Why universal copy-pasteable rule is critical

Test 1 failure: Section 2 (Keyword additions) said "Suggested phrasing: [specific sentence the user can use, IF the user actually has this experience]". The conditional caused the model to skip the example when uncertain. Result: vague narrative descriptions ("add a bullet about LinkedIn") instead of paste-able templates.

**Fix:** every suggestion always includes a ready-to-paste template with bracketed placeholders. The ⚠️ flag handles "should I add this?"; the template handles "what would it say?"

### Section structure rationale

**Section 1 (Critical changes):** the highest-impact edits. Header issues, broken summaries, structural problems. Each: location / current / paste-ready rewrite / why.

**Section 2 (Keyword additions):** for each top-15 keyword missing/weak, a paste-ready template. ALWAYS template + ⚠️ flag, never conditional.

**Section 3 (Buzzwords to remove):** every banned phrase from Module 02 in the resume → specific concrete replacement.

**Section 4 (Bullets to rewrite):** weak bullets → paste-ready rewrites in XYZ/STAR format. Source values from elsewhere in the resume first.

**Section 5 (Sections to add/remove/reorder):** structural changes.

**Section 6 (File-level fixes):** filename, font, format. Region-specific (Iranian platforms use different rules).

**Section 7 (Pre-paste confirmations):** numbered list of ⚠️ items needing user confirmation before applying.

### Anti-lossy-paraphrasing rule — concrete examples

| ❌ Lossy paraphrase | ✅ Preserved specificity |
|---|---|
| "Less than a year" | "9 months" |
| "Multiple pages" | "Single page" (when only one) |
| "Thousands of views" | "Exactly 5,000+ views" |
| "High conversion rate" | "440 calls → 96 conversions" |
| "Small team" | "Team of 4" |
| "Recent project" | "Q2 2024 project" |

### Number-sourcing decision tree

Every specific number must come from one of:

1. **Quoted from user's resume** — fine to use as-is. Cite source ("from your زن‌آفرید bullet").
2. **From user's earlier conversation answers** — fine to use as-is. Cite source.
3. **Bracketed placeholder** — `[X]`, `[Y%]`, `[N months]` — fine when no source exists.
4. **⚠️ flagged for user confirmation** — fine when a number is proposed but not sourced.

**Never use a bare invented number.** This is the single most dangerous failure mode in Quick Fix Mode.

---

## Maintenance notes

### When adding a new rule

1. Decide which module it belongs in
2. Write the imperative form (1–3 sentences) in the compressed master prompt
3. Write the rationale + examples in this documentation file
4. Test on at least one real scenario before shipping
5. Update CONTEXT.md version history

### When removing a rule

1. Find out why it was originally added (check this doc + CONTEXT.md test sections)
2. If the original failure is no longer relevant, OK to remove
3. If still relevant, the removal needs a replacement
4. Update both files in sync
5. Note the removal in CONTEXT.md

### When testing reveals a failure

1. Identify which module the failed rule lives in
2. Check both files: is the rule clear? Is the rationale captured?
3. If rule unclear → tighten the imperative in the compressed prompt
4. If rationale missing → add to this doc so future maintainers know why
5. If structural problem → consider Version C-style phase recap, not another rule

---

*End of companion documentation. Sync with compressed master prompt on every edit.*
