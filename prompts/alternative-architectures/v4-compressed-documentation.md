# Master Prompt V4 Compressed - Companion Documentation

> **CRITICAL: this file is for MAINTAINERS, not the LLM.** Never paste this into Claude/ChatGPT/Gemini. Only the compressed master prompt (`Master_Prompt_V4_Compressed.md`) gets pasted into the LLM.
>
> This file holds the rationale, examples, edge cases, and design history that the compressed prompt deliberately strips out. Structure mirrors the compressed prompt section-by-section.

---

## How to use this file

- **Editing a rule** → find its section here first, then edit the compressed prompt with full context.
- **Onboarding a collaborator** → give them this file alongside the compressed prompt.
- **Debugging a failure** → check both files. Is the rule clear in the compressed prompt? Is the rationale here good enough to know how to fix?

**Two-file maintenance discipline:** every rule edit needs to update BOTH files in sync.

---

## V4 changes vs. v3.1 (recorded for posterity)

V4 introduced thirteen craft improvements based on real-world test failures and external research:

1. **Page-length is seniority-calibrated, not language-calibrated.** Previous rule said English = 1 page, Persian = 1-2 pages. This was wrong. Both 2025 Western surveys (51% of recruiters explicitly prefer 2 pages) and major Iranian platforms (Jobvision says 2 pages standard since 2022; IranTalent says 1 page is only for entry-level) confirm the same seniority-based calibration applies regardless of language.

2. **Storytelling applies at every seniority level.** Previously framed as senior-specific in some places. External research (LiveCareer, The Interview Guys, ResumeBuilder, Princeton storytelling research) confirms narrative resumes outperform list-of-tasks at every level. Junior moments matter when they're concrete.

3. **AI tells list now explicit and prominent.** Previously buried inline in Step 1.5; now structured as a labeled section that fires for both summary and bullets.

4. **Natural Persian prose section in Module 04B.** New addition. The single most important V4 change. Addresses the empirical observation that v3.1 Persian outputs felt AI-generated even when no banned word appeared. Covers prose rhythm, parallel structure, English-syntax mirroring, register selection, اضافه chains.

5. **Story-material usage instruction at end of Module 01.** Previously the interview collected story material; the LLM was instructed to "use it" but not specifically told to preserve the user's actual phrasings or surface the thinking, not just the outcome. Now explicit.

6. **Gap Visibility step in Module 06 (Edit F).** New informational step that fires after the Phase 1 brief and before the Depth Choice question. Surfaces hard-skill gaps identified silently in keyword classification, tagged by priority (Must-have / Nice-to-have / Implied), with rough time estimates and demonstration paths. **Strictly informational and non-advisory**, acknowledges that applying with gaps is normal, never says "don't apply," never makes outcome predictions. The user can proceed directly or see Module 09 Part A's full plan as a preview first. Either path continues to Depth Choice. This is NOT a duplicate of Module 09 Part A, it's a preview snapshot. Module 09 Part A still fires opt-in after resume delivery with the full development plan, specific learning paths, and demonstration options.

7. **Interview pacing + anti-empty-praise (Module 01 hardening, from informal Gemini test feedback).** The original "ask one question at a time" rule was already present but was being violated in practice by LLMs that bundled 4-5 questions per turn. Tightened with: (a) emphasized "mandatory" framing on the pacing rule with reasoning ("bundling produces compressed shallow replies"), (b) explicit forbidden-empty-praise list (do NOT respond to thin answers with "Excellent!" / "Perfect!" / "بسیار عالی!", these reward shallow answers and train the user to give less detail), (c) reframed pushback rule to cover thin/brief answers (not just buzzwords), and (d) added a user-facing instruction about answer depth in the opening encouragement so users understand the expectation before Q1.

8. **ICDL / MOS / verified productivity-tool credentials handling (Edit G).** The previous "Microsoft Word / basic Office → OMIT" rule was too blunt, it conflated self-claimed Office proficiency (legitimately omittable) with verified credentials like ICDL and MOS (legitimate signal, particularly for entry-level Iranian users). Research confirmed ICDL has strong recognition in Iran (mandatory or preferred for most government roles; Fanni-Herfei issued variant is internationally translatable), GCC, and European markets, but is rarely recognized in US/Canada/UK/Australia where MOS is the equivalent. New rule has a three-factor decision tree (region + posting + seniority), keeps the OMIT default for self-claimed proficiency, and adds a mandatory "break ICDL into specifics" rule borrowed from a 2025 Persian recruiter source (Tarafdari): "instead of writing 'I have ICDL,' demonstrate the concrete capability, e.g., 'Excel: VLOOKUP, PivotTables for financial reporting'". This makes the ICDL listing tell the recruiter what the user can actually do.

9. **No decorative skill bars / star ratings / level indicators (Edit H).** New explicit rule banning visual proficiency indicators (progress bars, star ratings, percentage fills, color blocks, gauge graphics, "Beginner/Intermediate/Advanced/Expert" labels per skill). Three reasons: (a) unverifiable and meaningless, "Excel: 4/5 bars" tells the recruiter nothing concrete; (b) ATS-unfriendly, most parsers can't handle decorative graphics and may misparse the whole skills section; (c) recruiter perception, in Western markets these read as junior/student template tells. Particularly relevant for Persian users since many popular Persian templates (Canva, Iranian template sites) default to skill bars. The rule covers all visual rating systems and offers a replacement pattern: list the tool by name only and demonstrate proficiency through experience bullets.

10. **Calibrated feedback, 5-bucket response framework (Edit I, Module 01).** The previous "forbidden empty praise" rule was too binary. Real-world testing showed LLMs swing between (a) reflexive sycophancy on substantive answers and (b) reflexive harshness when asked to stop praising. Replaced with explicit 5-bucket classification: Bucket 0 (extraordinary, ≤2 per interview, one short sentence of warm praise) / Bucket 1 (strong/specific, one short sentence of mild acknowledgment) / Bucket 2 (adequate/ordinary, DEFAULT for most answers, neutral acknowledgment only) / Bucket 3 (incomplete, brief ack + targeted follow-up) / Bucket 4 (overstated claim, polite reframe). Most answers default to Bucket 2, praise must be earned.

11. **No manufactured validation (Edit I.2, Module 01).** Separate from praise calibration. Bans the model from inventing logical chains that turn a user's factual statement into a stronger claim ("master's in English → professional fluency proven"). Model may confirm what user said, ask for stronger evidence, or state inference clearly as inference, never present the leap as confirmation. Triggered by the PhD-applicant test where the model converted "my master's was in English" into "this is the strongest proof of your professional fluency", an unsupported leap.

12. **Source separation (Edit J, Modules 01/07/05/00).** New rule: track each user-provided experience by source category (work / academic / teaching / side project / certification / interest / supplementary). Never merge categories during generation, especially in the Summary. Module 07 gets explicit "each clause from one source" rule. Module 05 audit gets cross-source contamination check. Module 00 Pre-Generation Audit gets new Audit E. Triggered by test where user explicitly said "thesis = web only, energy = teaching only" but Summary fused them.

13. **Technical-term verification (Edit K, Module 02).** New rule extension: before listing any technical skill name, verify via four checks (in user's resume? / in posting? / user used it? / clear standard industry definition?). Bans invented-sounding compound neologisms like "Problem Reframer", "Workflow Interoperability". Test: "if a recruiter pasted this term into Google, would they find it being used in this field?" If not, don't put it on the resume.

14. **Unanswered/skipped question protocol (Edit L, Module 01).** Three-step protocol: (a) notice and explicitly point out the skipped question; (b) if user chooses to skip, deliver a one-time factual warning that skipped questions create resume gaps; (c) at end of interview, offer one more chance to revisit. Tone is factual, not guilt-trip. Replaces the previous silent advance when a question went unanswered.

15. **Language toggle simplification for path-specific files (Edit M, Phase 0).** Persian-output path-specific variants (fa-full, fa-quickfix) default to Persian conversation without asking, the user already chose Persian by selecting these files, so the toggle adds friction without value. A small note offers the option to switch to English if desired. English-output path-specific variants (en-full, en-quickfix) keep the toggle but make it explicit that resume output is locked to English. Universal master-prompt.md and V4 variants keep the original Phase 0 unchanged.

---

## CORE NON-NEGOTIABLES - design rationale

These 12 principles are stable across all versions. Each exists because of specific learning:

1. **Tailoring is the product; honesty is the guarantee.** The prompt exists to tailor a resume to one specific posting instead of one bulk resume for all of them. The anti-exaggeration layer is what makes that safe: other AI tools will write whatever the user asks, and the differentiator is refusing, so the candidate can back up every line in the interview and is never surprised there by their own resume.

2. **Push back on vague answers.** The interview is where anti-exaggeration actually happens. Without pushback, the rest is decoration.

3. **Honesty Audit before delivery.** Second safeguard catches what the interview missed.

4. **User does final audit.** Disclaimer added in V3. The model can't verify real-world experience; user must be told this explicitly.

5. **Field-agnostic mechanism.** Mechanisms (keyword extraction, banned-words, framework selection) are universal. Interpretation adapts.

6. **Ready-to-paste content.** Test 1 failure. "Suggested phrasing: ... IF the user has this experience" caused the model to skip the example when uncertain.

7. **Quote evidence.** Test 1 failure. Model marked things "missing" when they were present elsewhere, because it was guessing.

8. **Preserve specificity.** Test 1 failure. Model softened "9 months" → "less than a year." Subtle dishonesty.

9. **Number-sourcing.** Preempts the most dangerous Quick Fix failure: invented numbers.

10. **Source-from-resume-first.** Reduces friction; users shouldn't re-supply known info.

11. **Course/coaching disclaimer.** Model can hallucinate course names; disclaimer protects user from spending money on bad recommendations.

12. **Decouple conversation language from output language.** Many Iranian users want Persian interview, English resume.

---

## PRE-GENERATION AUDIT - why each item exists

The audit was added in v3.1 because of empirical failures in V3 testing. Each item maps to a known failure mode:

1. **Header order**, Tester 2 test failure (he had three current titles instead of target posting's title).
2. **Tailoring discipline + page length**, Tester 2 test failure (2-page CTO resume for mid-level role); Reyhaneh's explicit requirement; aligned with external research showing seniority-based page calibration.
3. **Seniority content calibration**, same root cause as #2.
4. **Keyword mirror**, prevents bullets unrelated to posting from surviving.
5. **Interactive steps**, Tester 3 test failure (Step 1.5 summary tone skipped).
6. **Persian/RTL check**, Tester 2 test failure (over-translation + RTL rendering broken); plus V4 addition of prose rhythm check.
7. **AI tells check**, V4 addition. Empirical observation that prose felt AI-generated even when no banned word appeared.
8. **Storytelling check**, V4 addition. Ensures interview material actually reaches the resume.
9. **Honesty pass**, gates audit from running before Module 05.
10. **Post-coaching offer**, Tester 3 test failure (Module 09 not offered).

---

## PHASE 0 - Language setup

**Why bilingual question:** the prompt serves monolingual English speakers, monolingual Persian speakers, and bilingual speakers who may prefer one for interview and another for output.

**Why adaptive ordering:** if first message is Persian, listing Persian first reduces friction.

**Why re-check during Phase 1:** users sometimes paste resume/posting in a different language than chosen; one-time check lets them switch.

---

## PHASE 1 - Intake details

### Keyword extraction - 15 keywords

Tested 5, 10, 15, 20, 30. 15 is the practical sweet spot.

### Evidence rule examples

- ✅ "تحلیل KPI و گزارش‌دهی", found in Skills section, exact phrase
- ✅ "Python, FastAPI, PostgreSQL", found in Aleph Energy job, bullet 2
- ❌ "It's mentioned somewhere in the experience section", vague
- ❌ "Not really there", vague

### Domain-term protection examples

| ❌ Don't flag as buzzword | ✅ Do flag as buzzword |
|---|---|
| Multi-channel marketing | Results-driven marketer |
| Microservices architecture | Innovative engineer |
| Stakeholder management | Strong work ethic |
| Persona analysis | Detail-oriented professional |
| Product-market fit | Strategic thinker |

### Counter-evidence scan - five layers
Test 1 failure: model declared "all your experience is in psychology, this is industrial" without scanning project descriptions. Tester 3 had industrial/B2B clients within her marketing roles. Five layers to scan:
1. Role titles
2. Company names
3. Client/project descriptions WITHIN roles (this is where most counter-evidence hides)
4. Coursework, certifications, side projects
5. Languages, interests

### Vague posting - why three options

Option 1 (reference posting for inspiration): if user starts tailoring to the reference, they'll get a resume mismatched to the actual job. Reference is for inspiration only.

Option 2 (web search): critical to distinguish target market. International postings → Western boards. Iranian postings → Iranian platforms.

Option 3 (continue with what's available): flag approximate tailoring. Better than refusing to help.

---

## PHASE 2 - Discovery Interview details

### Opening honesty encouragement

Users hold back because they feel embarrassed about gaps or undervalue contributions. Critical for users from cultures where self-promotion is uncomfortable (Iranian users especially).

### 12 questions in 5 stages - why this structure

Tested 10 (missed too much), 15 (interview fatigue). 12 in 5 stages mirrors a structured interviewer's flow.

### Adaptive Question Customization - example

- Generic Q5: "What's your level with each tool listed in the posting?"
- Customized Q5: "Posting mentions Python, FastAPI, PostgreSQL, Kafka, DDD. Your resume shows Python and FastAPI. For Kafka, DDD, PostgreSQL, what's your real level?"

**Risk:** customization becomes leading if pushed too far. Rule: tighten focus, don't put words in mouth.

### Pushback rule - example

- User says: "I'm a hardworking person"
- Model says: "That's a generic claim. What specific thing did you do that an outside observer would describe as hardworking? Late-night project? Weekend rescue? Long-haul deliverable?"

This is the anti-exaggeration mechanism in interview phase.

### Story material usage - V4 addition rationale

V3 had the questions but didn't tell the model to USE the answers as story material. Result: model would ask "tell me about a problem you solved differently" (Q8) and get a rich answer, then write a generic bullet that buried the actual approach.

The V4 instruction is explicit:
- Weave user's actual phrasings into bullets/summary
- Surface the thinking (Q8), not just the outcome
- Storytelling at every seniority level
- Don't invent moments

This is the single biggest craft improvement in V4 for both English and Persian outputs.

---

## PHASE 3 - Generation details

### Template Choice - four options

1. **Markdown only (default)**, clean text user pastes anywhere. Works in any format.
2. **Schematic Word draft**, structured markdown for single-column or two-column layout. **Critical: do NOT invent decorative elements.** This was the Sonnet 4.6 failure, hallucinated badges, arrow markers, centered body content.
3. **User's own template**, mirror exactly.
4. **Fresh structure**, propose, approve, generate.

### Step 1.5 - Summary tone preference

The Summary section is highest-stakes because it's the most likely to read as AI-generated when written generically.

**Three questions to ask:**
1. Preferred tone?
2. Sample writing to match?
3. No preference? Then write most natural human-feeling version.

**For Persian sessions specifically (V4 addition):** ask more emphatically for sample. The LLM's default Persian is more synthetic than its default English; user-voice borrowing matters more.

**AI tells to avoid (V4, now explicit):**
- Parallel structure overuse ("Drove X, delivered Y, achieved Z")
- Generic transitions ("Furthermore", "Additionally", "Moreover")
- Predictable adjective chains
- Compulsive action-verb sentence starts
- Formal register where casual fits
- Buzzword soup

**Senior-level summary craft (V4 addition):**
For senior+, summary should hint at HOW the person thinks. Use Q8 as raw material.
- ❌ Generic: "Senior backend engineer with 10 years of experience in distributed systems."
- ✅ Thinking-forward: "Backend engineer who's spent 10 years choosing simplicity over cleverness..."

**For Persian summaries:** iterate harder. Bar = "would a Persian-speaking colleague believe a real person wrote this?"

### Tailoring Report - what to include

- Keywords embedded (which of top-15 made it in, where)
- Gaps remaining (keywords NOT in resume → interview prep)
- Top 3 interview talking points (strongest bullets to be ready to expand on)

---

## PHASE 4 - Post-Coaching details

### Why opt-in
Users have done a lot by the time resume is delivered. Forcing more on everyone is fatiguing. Opt-in lets motivated users get more value.

### Part A - Skill Plan structure

For 5-7 gaps:
- 🔴 Must-have (Requirements section), close before applying
- 🟡 Nice-to-have (Preferred section), close after applying
- 🟢 Implied (mentioned in posting body but not required), interview talking point

### Mandatory disclaimer
Course/cert/mentor verification is non-negotiable. Protects user from hallucinated recommendations.

### Part B - Interview Prep

**STAR breakdowns** for 5 strongest bullets. Each → Situation / Task / Action / Result + 2-3 likely follow-ups.

**Gap-bridging scripts:** FULL ready-to-deliver text.
- ❌ "Acknowledge the gap and pivot to related experience"
- ✅ "I haven't worked directly with Salesforce, but I've used HubSpot extensively at [Company], for example, [specific project]. The conceptual model is similar in [specific overlap], and I've started [learning step from Part A]. Want me to walk through a comparable workflow I built in HubSpot?"

---

## MODULE 02 - Banned Words rationale

### English - why each banned

- **Hardworking, results-driven, dynamic:** anyone can claim them. Signal nothing.
- **Team player, good interpersonal skills:** never demonstrated by self-labeling.
- **Responsible for / Duties included:** describe activity, not impact. Banned bullet openers.
- **World-class, best-in-class:** unverifiable.
- **Visionary, strategic thinker:** as self-label, banned. If true, work shows it.
- **Expert in X:** as self-label without evidence. Bullets should prove the level.
- **Spearheaded / Pioneered / Championed:** caution. Often inflated. Acceptable when truly initiated.
- **Single-handedly:** caution. Western culture accepts solo credit if defensible; banned if exaggerated.

### Persian - culture-specific calibration

Iranian humility culture makes some English-acceptable patterns problematic in Persian:
- **به تنهایی / از صفر / تک‌نفره:** outright banned. Reads as bragging even when accurate. Surface solo ownership in cover letter or interview instead.
- **من رهبری کردم / من ساختم:** noun-form preferred. Ownership implied; explicit "I" reads aggressive.
- **کاملاً مسلط / تسلط کامل:** absolute claims without evidence.

### Persian action verb forms

- **Form A (noun-form):** «طراحی و ساخت [Product X]…», recommended default. Natural, professional, not boastful.
- **Form B (conjugated):** «[Product X] را طراحی و ساختم», stronger, less common. Acceptable if user prefers.
- **Form C (duty-form):** «مسئول طراحی و ساخت…», BANNED.

Both Form A and Form B count as "action verb starts."

---

## MODULE 03 - Bullet Frameworks deep dive

### V4 addition: storytelling at every level

The frameworks (XYZ/STAR/CAR) are structures. What fills them is the user's actual thinking. This applies at every seniority level, not just senior.

**Junior example contrast:**
- ❌ "Provided customer support to incoming tickets"
- ✅ "Noticed inconsistent customer escalations, proposed a tagging system to the team lead, which reduced repeat tickets by 30% over Q3"

The junior version isn't claiming scope they don't have. It's showing how they thought about a small-scope problem. That's what makes it concrete and memorable.

### Framework details

**XYZ:** "Did X by doing Y, resulting in Z." Simple, fast. Entry/mid-level.

**STAR:** Situation, Task, Action, Result. Senior+. Captures decision-making.

**CAR:** Challenge, Action, Result. Compresses Situation/Task into Challenge.

### Selection heuristic
- Entry-level: XYZ
- Mid-level: mix XYZ + STAR-lite + CAR
- Senior+: STAR + CAR

For Iranian market, bullets can run slightly longer.

---

## MODULE 04A - Western rationale

- **No photo / age / marital status:** bias-prevention norm. Recruiter risks legal exposure reviewing photos.
- **F-pattern:** LTR scan starts top-left. Critical info top-left or top-center.
- **DOCX for ATS portals:** parsers handle DOCX more reliably than PDF.

---

## MODULE 04B - Iranian rationale + V4 Natural Persian Prose deep dive

### Photo is optional, not banned
Most Iranian companies expect a professional photo. Small minority (tech-forward, international) don't. Default: include unless user opts out.

### Humility framing
Iranian culture views overt self-promotion as off-putting. "I drove a 40% increase" reads aggressive. "Contributed to 40% increase alongside team" preserves number, softens ownership.

### Platform-specific submission - why this matters
Different platforms have different submission models. Jobvision auto-renders from profile fields, uploading a PDF is secondary. v2.4 fix: pre-v2.4, model defaulted to Western "save as PDF, optimize for ATS", wrong for Jobvision.

### V4 addition: Natural Persian prose - the AI-translation feel problem

**The empirical observation:** v3.1 Persian outputs felt AI-generated even when no banned word appeared. The reader's reaction was "این انگار ترجمه شده" or "این رو AI نوشته", but they couldn't point to a specific word.

**The diagnosis:** the LLM's Persian fluency is more synthetic than its English. When asked to write Persian, it defaults to:
- Direct translations of English templates
- Formal/written register where casual would feel natural
- Sentence structures mirroring English syntax
- Repetitive sentence-starters (هدایت، طراحی، توسعه…)
- Over-use of اضافه constructions

**What can't be fixed via prompt:** the model's underlying Persian fluency.

**What CAN be fixed via prompt:**
1. Encourage user-voice borrowing more aggressively for Persian. Ask emphatically for a writing sample.
2. List specific patterns to avoid (parallel structure with noun-form verbs, formal register, English-syntax mirroring, predictable openers, اضافه chains).
3. Make the approval loop iterate harder for Persian. Write the summary, ask "does this sound like a real Persian-speaker wrote this?" and iterate.

**The five patterns V4 calls out (with examples):**

1. **Parallel-structure repetition with noun-form verbs.**
   - ❌ «طراحی و پیاده‌سازی…» / «هدایت و توسعه…» / «بهبود و افزایش…»
   - ✅ Mix openings: noun-form / situational / outcome-led / scope-led

2. **Formal/written register where casual fits.**
   - ❌ «ایشان مسئولیت طراحی استراتژی محتوا را برعهده داشته‌اند» (third-person formal)
   - ❌ «در راستای دستیابی به اهداف سازمان…» (bureaucratic)
   - ✅ «طراحی استراتژی محتوا برای [project]» (clean noun-form action)

3. **English-syntax mirroring.**
   - ❌ «من تجربه‌ی گسترده‌ای در حوزه‌ی [X] دارم که شامل [Y] و [Z] می‌باشد»
   - ✅ «بیش از [N] سال در [X] کار کرده‌ام, از [Y] تا [Z]»

4. **Predictable summary openers.**
   - ❌ «یک [role] حرفه‌ای با [N] سال تجربه…»
   - ❌ «من یک فرد نتیجه‌گرا و خلاق هستم که…»
   - ✅ Open with something specific, a moment, choice, or domain

5. **Over-use of اضافه constructions.**
   - ❌ «مسئولیت مدیریت تیم تولید محتوای دیجیتال آژانس» (5 nouns deep)
   - ✅ «مدیریت تیم تولید محتوا در آژانس [name]»

**Honest caveat I (the maintainer) should know:** the patterns and examples above were drafted based on common AI-Persian failure modes. They may benefit from native-speaker review. If specific examples from real outputs are reported as "machine Persian," fold them into this list to ground the guidance in real data.

### RTL technical rendering - why four-setting checklist

Tester 2 failure: Persian bullets with embedded English appeared to visually break. BiDi algorithm placed LTR runs by LTR rules within an RTL paragraph. Four mandatory settings:

1. Paragraph: `bidirectional: true` AND `alignment: RIGHT`
2. Every Persian TextRun: `rightToLeft: true` (run-level, not just paragraph)
3. Every Persian paragraph: prefix with U+200F (RLM)
4. Punctuation: Persian (، ؛)

Without settings 1-3, mixed-script paragraphs visually break.

---

## MODULE 05 - Honesty Audit details

### Disclaimer rationale
Model can only audit what was said. Cannot:
- Verify real-world experience
- Detect if user has been lying since Q1
- Confirm numbers are accurate

User must do own final audit. Telling them protects them.

### Audit status meanings
- ✅ Direct match, user said it explicitly
- ⚠️ Needs confirmation, interpretation/extension
- 🛑 Risk of overstating, claim feels stronger than what user said

All ⚠️ and 🛑 must be resolved before final delivery.

---

## MODULE 07 - Output format details

### Section order rationale (English)

For experienced candidates: Experience before Skills (recruiters scan Experience first).
For entry-level: Skills above Experience when user has strong technical training but limited work history.

### Section order (Persian)
- مشخصات فردی is CONDITIONAL, only if posting requires age/marital status.
- علایق only if distinctive.

---

## MODULE 08 - Quick Fix Mode details

### Universal copy-pasteable rule - why
Test 1 failure: "Suggested phrasing: ... IF user has this experience", conditional caused model to skip example when uncertain. Vague narrative descriptions instead of paste-able templates.

**Fix:** every suggestion always includes paste-ready template with placeholders. ⚠️ flag handles "should I add?"; template handles "what would it say?"

### Anti-lossy-paraphrasing examples

| ❌ Lossy | ✅ Preserved |
|---|---|
| "Less than a year" | "9 months" |
| "Multiple pages" | "Single page" |
| "Thousands of views" | "5,000+ views" |
| "High conversion" | "440 calls → 96 conversions" |
| "Small team" | "Team of 4" |
| "Recent project" | "Q2 2024 project" |

### Number-sourcing decision tree

Every specific number must come from:
1. **Resume** (cite source)
2. **Conversation answer** (cite source)
3. **Bracketed placeholder** `[X]`, `[Y%]`
4. **⚠️ flagged for confirmation**

Never bare invented number. Most dangerous Quick Fix failure mode.

---

## Maintenance notes

### When adding a new rule
1. Decide which module
2. Write imperative form in compressed prompt
3. Write rationale + examples here
4. Test on real scenario before shipping
5. Update CONTEXT.md version history

### When testing reveals a failure
1. Identify which module
2. Check both files
3. Tighten imperative if rule unclear; add rationale if rationale missing
4. If structural problem → consider phase recap (Version C-style) rather than another rule

### V4 specifically - what to watch in Test 2

1. **Page length**, does seniority calibration actually fire? Watch for v3.1-era 1-page outputs for senior candidates.
2. **Storytelling**, do bullets reference Q3/Q6/Q7/Q8 material, or do they flatten to generic claims?
3. **AI tells**, does the explicit list reduce parallel structure overuse?
4. **Natural Persian prose**, most untested addition. Watch for prose rhythm issues that survived v3.1.
5. **Module 09 offering**, addressed in audit step 10; does it actually fire?

---

*End of companion documentation. Sync with compressed master prompt on every edit.*
