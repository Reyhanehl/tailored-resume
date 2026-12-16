# Testing Status

> **[🇮🇷 نسخه‌ی فارسی](testing-status.fa.md)**

This document tracks the current state of testing.

---

## Current state

**Active version:** v5.0.0. The recommended prompts are the module-built path-specific and universal files; they carry every current edit and the dedicated academic path.
**Next test round:** Test 3 (formal, structured), see [`../testing/test-3-protocol.md`](../testing/test-3-protocol.md). No variant has been through a formal structured test yet.
**Alternative architectures (retained, not the default):** V4-Lean / V4-Compressed / V4-Restated, three single-file packagings for users whose LLM struggles holding a long prompt. See [`../prompts/README.md`](../prompts/README.md).

---

## V4 craft improvements (all three variants share these)

V4 incorporates six research-backed improvements over v3.1:

1. **Page length is seniority-calibrated.** Validated against Iranian platforms (Jobvision, IranTalent) and 2025 Western surveys (51% explicitly prefer 2 pages). Entry-level = 1 page, mid = 1–2, senior = 2 typical, executive = 2–3. Avoid 1.5 pages.
2. **Storytelling applies at every level** (universal principle in Module 03).
3. **Explicit AI-tells list** in Module 07 Step 1.5.
4. **Senior-level summary craft note** — hint at HOW the person thinks, not just what they delivered.
5. **Story material usage** — interview answers must reach the resume as concrete moments, not flattened claims.
6. **Natural Persian prose section in Module 04B** — addresses AI-translation feel.

---

## The three V4 variants

### V4-Lean

**File:** [`prompts/alternative-architectures/v4-lean.md`](../prompts/alternative-architectures/v4-lean.md)
**Length:** ~2,800 lines
**Hypothesis:** "Less is more on the audit specifically" — full V4 content plus the compressed Style B Pre-Generation Audit (~25 lines of imperative checks) instead of the verbose Style A audit (~80 lines). ("Style B" names this short audit style; it lives inside `v4-lean.md` itself. The separate styleB module pair that once mirrored it was retired in 5.1.0.)
**Best for:** capable models where verbose audits might read as documentation; comparing against V4-Restated on the same scenario.
**Known risk:** the compressed audit may miss edge cases that the verbose version catches.

### V4-Compressed

**Files:**
- Prompt (paste into LLM): [`prompts/alternative-architectures/v4-compressed.md`](../prompts/alternative-architectures/v4-compressed.md)
- Documentation (for maintainers only): [`prompts/alternative-architectures/v4-compressed-documentation.md`](../prompts/alternative-architectures/v4-compressed-documentation.md)

**Length:** ~550 lines (prompt) + ~480 lines (separate documentation)
**Hypothesis:** "Actions only beats verbose" — long prompts fail partly because LLMs treat verbose sections as reference material. An imperative-only prompt should execute more reliably.
**Best for:** free-tier / smaller-model testing; confirming what's essential vs. what was padding.
**Known risk:** compressed phrasing may be ambiguous to less-capable models. Judgment-based rules (domain-term protection, counter-evidence scan) lose worked examples and may misfire.

### V4-Restated

**File:** [`prompts/alternative-architectures/v4-restated.md`](../prompts/alternative-architectures/v4-restated.md)
**Length:** ~2,900 lines
**Hypothesis:** "Redundancy at the right moment" — the rules aren't the problem; the distance between rule and execution is. Restating critical rules at phase boundaries should reduce skipped steps.
**Best for:** testers who would likely hit Module 09-skipped or Step 1.5-skipped failures; capable models that can handle longer context.
**Known risk:** longest of the three. If salience decay scales with raw length, this may underperform V4-Lean despite having more guardrails.

---

## How testers can help

Follow the structured protocol in [`../testing/test-3-protocol.md`](../testing/test-3-protocol.md). Run a real (or representative) application with one of the current v5 prompts — any of the 7 recommended path-specific/universal files — or, for the architecture-comparison track, one of the three V4 variants. Submit findings via the tester survey ([Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA) for English, [Porsline](https://survey.porsline.ir/s/fThG3cXG) for Persian) or the [Test Feedback issue template](../.github/ISSUE_TEMPLATE/test_feedback.md).

The most useful comparisons:
1. **Same scenario, different prompt files** — same posting and resume run through a path-specific prompt, the universal prompt, or a V4 variant.
2. **Same file, different LLMs** — does a compressed prompt work better on Gemini Free than on ChatGPT Plus?
3. **Craft validation** — do the calibrated feedback, source separation, technical-term verification, name-first header, and Natural Persian prose rules actually fire? (The per-edit scorecard in the Test 3 protocol covers each one.)
4. **Edge case stress testing** — vague postings, mismatched seniority, regional misfit, bilingual mixing.

---

## What we'll do with results

Test 3 results feed two open decisions, then this document gets updated:
1. **The parked inline-bold rule** (see [`../ROADMAP.md`](../ROADMAP.md)) — whether selective mid-sentence bolding of posting keywords helps recruiters or reads as an AI tell.
2. **V4-variant convergence** — converge on the winning V4 architecture, retire the other two, and fold the winner's lesson back into the recommended prompts.

---

## Past test rounds

### Test 1 — initial formal test
- **LLM:** Claude.ai
- **Mode:** Quick Fix on a Jobvision posting
- **Findings:** 8 distinct failure modes leading to V3 fixes (evidence rule, domain-term protection, counter-evidence scan, universal copy-pasteable rule, number-sourcing, source-from-resume-first, anti-lossy-paraphrasing, Iranian platform guidance)

### Informal — backend developer test (Persian)
- **LLM:** Claude.ai
- **Mode:** Full Rewrite on a backend developer posting
- **Findings:** Header order ignored, Persian over-translation, RTL rendering broken, no down-calibration, bragging intensifiers in Persian → led to v3.1 fixes (Pre-Generation Audit, Persian/English mixing rules, RTL technical rendering rules, action verb format note, expanded banned-words)

### Informal — fashion brand test (Persian)
- **LLM:** Claude.ai
- **Mode:** Full Rewrite
- **Findings:** Module 07 Step 1.5 (Summary tone preference) skipped; Module 09 (post-coaching) not offered → emerging pattern of long-prompt salience decay → led to A/B/C architectural test and then to V4

### Informal — Sonnet 4.6 visual hallucination
- **LLM:** Claude.ai (Sonnet 4.6)
- **Mode:** Full Rewrite, Schematic Word Draft option
- **Findings:** LLM invented decorative visual elements (badges, arrow markers, centered body content); violated Module 04B body-alignment rules → contributed to A/B/C architectural test decision

### Informal — Gemini test, V4-Compressed (Persian-conversation, English-resume)
- **LLM:** Gemini (one paid run on Pro, one free-tier run with V4 Compressed)
- **Mode:** Full Rewrite (cross-disciplinary candidate)
- **Findings:**
  1. **Token-burn on paid Pro with the long V4 variants** — the user hit Gemini's context/message limits quickly with V4 Lean or V4 Restated. Suggests longer variants are too heavy for Gemini's free-or-Pro context handling.
  2. **Bundled interview questions** — the LLM asked multiple questions per turn (5 at once for Stages A+B, then 4 at once for Stages C+D), which is technically not forbidden by the prompt but contributed to thin answers.
  3. **Short-answer compliance with no pushback** — the user gave very brief responses (sometimes just numbers, like "3 years, 2 months"), and the LLM responded with empty praise ("Excellent", "Exactly what we needed") and moved on. The pushback rule was not enforced.
  4. **No user-facing instruction about answer depth** — the opening honesty encouragement told the user to be honest about gaps but did NOT tell them detailed answers produce a better resume.

  **Led to V4 craft fixes:**
  - Strengthened Module 01 pushback rule with explicit forbidden empty-praise list
  - Added user-facing "answer depth" instruction in opening honesty encouragement
  - Soft guidance to LLM about pacing the interview (one or two questions per turn, not five)

### External research — recruiter consultations + web research
- **Findings:** v3.1 page-length rule (English=1, Persian=1-2) was incorrect. Iranian recruiters confirmed seniority-based calibration is standard. Web research validated this across Jobvision blog, IranTalent blog, multiple Western 2025 sources. Also validated the "show how you think" / storytelling principle as universal craft, not seniority-specific. → led to V4 craft improvements

### Informal — Tester 5, EngD application (English Full Rewrite)
- **LLM:** the run used a path-specific industry prompt (English Full Rewrite)
- **Mode:** Full Rewrite, applied to an academic [EngD / doctoral-engineering posting]
- **Context:** the tester applied an industry resume prompt to an academic application. The session surfaced that academic applications are a genuinely different document type and need their own path.
- **Findings (9 model failures, anonymized):**
  1. Long-dash (em-dash) used throughout the output, an AI-generated tell.
  2. Source contamination in the Summary, distinct experiences fused into one claim.
  3. Two separate skills sections instead of one. *(Historical note: the rule at the time was a single merged Skills section; Edit AE later made the Professional/Technical split the standard, so this item reads inverted today.)*
  4. The pre-flight checklist was not printed/enforced.
  5. Photo handling not surfaced for the Western market.
  6. Education section pushed above Experience too aggressively from a mis-read of the credential-gated rule.
  7. Thesis and graduate research placed under Professional Experience, misleading on a Western CV.
  8. Project-based academic work written with multi-year "expert/led" framing (scope dishonesty).
  9. An entire current role dropped during relevance-trimming, creating a timeline gap.

  **Led to:**
  - Edits P–X (visible pre-flight checklist, scope labels, em-dash ban, section order, etc.) in earlier rounds.
  - **Academic CV mode** (this round): dedicated `master-prompt-en-academic.md` / `master-prompt-fa-academic.md`, the `07_academic_output.md` and `01_academic_interview.md` modules, conditional sections, the academic length norm, and the referees carve-out.
  - §5.11 relevance-trim rule, trim off-posting bullets before dropping whole roles, with a timeline-gap check.
  - §5.5 soft-skill mapping, map posting soft-skills to genuine evidence in bullets, never a self-praise list, never faked.
  - §5.8 batched-answer handling, accept multi-question answers but still run the Confirmation Gate and Honesty Audit.
- **Note:** the tester's name and the specific posting/employer are intentionally not recorded. Logged as Tester 5 per the project anonymization rule.
