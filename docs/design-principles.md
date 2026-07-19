# Design Principles

> **[🇮🇷 نسخه‌ی فارسی](design-principles.fa.md)**

These are the non-negotiable principles that govern every change to this project. If a proposed feature or rule violates any of them, it doesn't ship.

---

## 1. Deep tailoring is the product; honesty is the guarantee that makes it safe

The product is a resume tailored to one specific job posting — not one bulk resume sent to every posting in a field. The anti-exaggeration layer is what makes that tailoring trustworthy: every claim stays inside the candidate's real experience and capability, so nothing lands on the resume that the candidate can't back up in the interview. A tailored resume that collapses under the first probing question was never tailored — it was a trap the candidate set for themselves. Skills, metrics, employers, scope, dates, certifications, course names — never invented. Every other AI resume tool will write whatever you ask; this one refuses, so the person behind the resume walks into the interview ready, not surprised.

## 2. Push back on vagueness

When a user answers "I'm a hardworking team player" or "I have excellent communication skills," the prompt challenges them for specifics. Without pushback, the interview becomes a vanity exercise.

## 3. Honesty Audit before delivery

In the Full Rewrite path, every claim in the draft resume is traced back to a user answer before final delivery. Anything uncertain gets flagged for user confirmation.

## 4. The user does the FINAL audit themselves

The LLM cannot verify real-world experience. It can only check consistency between what the user told it and what was written. The user must be told this explicitly so they don't trust the audit blindly.

## 5. Field-agnostic mechanism, field-aware interpretation

The structure (12-question interview, banned-words rules, framework selection) doesn't change per industry. The interpretation (which keywords matter for THIS role, which terms are legit jargon vs. buzzwords) adapts to context. No industry hardcoding.

## 6. Always provide ready-to-paste content

Especially in Quick Fix Mode — never just say "add a bullet about X" without giving the actual bullet text with placeholders. Narrative instructions are a failure mode, not a feature.

## 7. Quote evidence when judging the user's resume

If the prompt says a keyword is "present," "weak," or "missing," it must cite the exact line from the resume. No vague judgments.

## 8. Preserve specificity — no lossy paraphrasing

"9 months" doesn't become "less than a year." Single named projects don't become generic plurals. Exact numbers don't become "thousands of." Lossy paraphrasing is subtly dishonest and the prompt actively refuses to do it.

## 9. Number-sourcing rule

Every specific number in a suggested rewrite must trace to:
- The user's resume, OR
- The user's earlier answers in this conversation, OR
- A bracketed placeholder like `[X]` or `[Y%]`, OR
- A ⚠️ confirmation flag

No bare invented numbers, ever.

## 10. Strong disclaimer for course/coaching recommendations

The LLM cannot verify a course/cert/mentor is current, reputable, or worth the cost. Users must do their own research before spending money on any recommendation.

## 11. Bilingual operation throughout

English + Persian conversation language; English + Persian resume output. The two are decoupled — a user can be interviewed in Persian and produce an English resume, or vice versa.

## 12. Regional calibration

Western markets: direct tone, no photo, F-pattern, single-column ATS-safe, no personal details.

Iranian market: humility framing (keeps numbers, softens ownership), mirrored F-pattern (RTL), optional photo, conditional personal details only if posting requires, Persian/Jalali calendar, platform-aware submission guidance for Jobvision/Jobinja/IranTalent/Karboom.

---

## Why these principles matter

Each was learned the hard way from real test failures. The "Quote evidence" rule, for example, exists because earlier versions of the prompt would confidently declare keywords missing when they were actually present in a different section of the user's resume. The "Anti-lossy paraphrasing" rule exists because earlier versions softened "9 months" to "less than a year" in a way that quietly weakened the user's claim while feeling polished.

These principles are not aspirational. They are guardrails. Adding a feature that loosens any of them — even with good intentions — recreates the failure modes the project was built to prevent.
