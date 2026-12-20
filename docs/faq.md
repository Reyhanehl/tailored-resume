# FAQ

> **[🇮🇷 نسخه‌ی فارسی](faq.fa.md)**

## General

### Which prompt file should I use?
The project ships **path-specific prompts** as the recommended approach:

| Your situation | Use |
|---|---|
| English resume + full guided rewrite | `master-prompt-en-full.md` |
| English resume + quick edits | `master-prompt-en-quickfix.md` |
| Persian resume + full guided rewrite | `master-prompt-fa-full.md` |
| Persian resume + quick edits | `master-prompt-fa-quickfix.md` |
| PhD / postdoc / faculty application, CV in English | `master-prompt-en-academic.md` |
| PhD / postdoc / faculty application, CV in Persian | `master-prompt-fa-academic.md` |
| Not sure / want everything in one file | `master-prompt.md` (universal) |

Path-specific files are 21–49% smaller than the universal version and reduce the risk of LLMs hitting context limits mid-conversation (a real problem on free tiers and even some Pro plans). They're built from the same modules — just trimmed to what your path needs.

### Why are there path-specific prompts instead of one universal one?
Real-world testing showed that free-tier Gemini and even Gemini Pro / Claude Pro can hit context limits with the long universal prompt, especially during the 12-question interview when each turn adds context. Path-specific files exclude content irrelevant to your specific use case (e.g., the English variants swap the ~320-line Iranian-market module — RTL rendering, the Jalali calendar, Persian prose rhythm, humility calibration, and Iranian job-platform guidance — for the much shorter Western-market one, about 230 lines lighter; Quick Fix variants drop the interview script). The universal version is still available if you want everything in one file or your situation crosses paths.

### Do I need to pay for anything?
No. The prompt is free. You'll need access to an AI chat assistant (Claude, ChatGPT, Gemini, Copilot, Grok, DeepSeek or another), and a free tier usually works, though paid tiers tend to follow long prompts more reliably.

### Which LLM works best?
We test primarily on Claude (claude.ai), but the prompt is designed to work on any modern LLM. Paid models (Claude Opus or the Fable tier, paid ChatGPT, paid Gemini) generally hold these long prompts more reliably and write noticeably better prose — especially for the Persian/RTL rendering and the multi-step audit. On a free model: use a path-specific prompt rather than the universal one, prefer the standard version over the compressed twin, and fall back to the compressed twin only for the universal prompt, context-window limits, or when the standard version starts forgetting rules.

### Why do I need a "fresh chat"?
Custom GPTs, Claude Projects, Gemini Gems, and any "custom instructions" feature add system-level rules that interfere with this prompt's phase flow. The prompt assumes a clean LLM with no prior instructions. Always start in a regular new chat.

### How long does the full process take?
Full Rewrite Journey: 20–40 minutes (15–30 for the discovery interview + 5–10 for generation, summary iteration, honesty audit). Quick Rewrite: about 10 to 20 minutes. Quick Fix Mode: 5–10 minutes.

### Does it work with PDF resumes?
You can upload a PDF resume if your LLM supports file uploads (most major assistants do, Claude, ChatGPT and Gemini among them). Or paste the text directly. Both work.

### Can I run the prompt as a Claude Project / Custom GPT / Gemini Gem?
Yes. On Claude, the simplest way is the ready-made skill in [`skills/tailored-resume/`](../skills/tailored-resume/); the README explains how to install it. For other platforms, the modular files in [`modules/`](../modules/) are made for this. Each full module is self-contained and opens with a short header holding its own name and description field, the same kind of header Agent Skills use. They are flat files, not packaged skill folders, so upload them as knowledge or instruction files. Some platforms load relevant modules dynamically based on conversation context. This doesn't contradict the "fresh chat" rule above: that warning is about environments with **other** rules active (a general-purpose Project or GPT with its own custom instructions), which interfere with the prompt's phase flow. A **dedicated** Project/GPT/Gem containing only this prompt and nothing else is fine.

---

## The interview phase

### What's the discovery interview, and why 12 questions?
After you paste the job posting and your resume, the prompt runs a 12-question interview in 5 stages: Foundation → Impact → Soft skills → Differentiation → Closing. The questions are adapted to your specific posting and resume (not generic templates) so the answers it gets are usable raw material for the rewrite. 12 was the empirical sweet spot — 10 missed too much, 15 caused interview fatigue.

### What if the interview pushes back on my answer?
That's intentional. When you give a vague or buzzword-y answer ("I'm a hardworking team player"), the prompt challenges you for a specific moment that demonstrates it. This is the main anti-exaggeration mechanism — vagueness is where exaggerated claims sneak in.

### Why does it ask if I have a sample of my own writing?
The Professional Summary is the section most likely to feel AI-generated. If you share a sample of your own writing (LinkedIn bio, old summary, even a paragraph), the prompt mirrors your voice — sentence rhythm, vocabulary level, distinctive turns of phrase. The result is a summary that sounds like you, not like a template.

### Can I skip the interview and just get edits to my current resume?
Yes — choose Quick Fix Mode at the depth-choice question. The prompt produces a structured 7-section edit report with paste-ready replacements for each suggestion. Same anti-exaggeration rules, faster path. Best when your current resume is already strong and you just want targeted edits for this posting.

Short on time but your current resume undersells you? Choose **Quick Rewrite** instead: one message with a few short questions per role, answered all at once, then a full new resume under the same honesty rules.

### Do I have to redo the whole interview for every posting?
No. At the end of a session, the prompt offers to save a **Background Profile** — a structured export of your skills (tagged `[demonstrated]` / `[claimed]` / `[familiar]`), your story bank, and a record of the application. Save it, and paste it at the start of your next session: the prompt then offers a choice between a short **delta interview** (only what's new or different for the new posting) and a fresh full interview. It's your call each time, and it works with Quick Fix sessions too.

---

## The anti-exaggeration angle

### What if I genuinely have impressive experience I want to highlight?
The prompt won't suppress real achievements. It refuses to *invent* or *inflate*. If you led a team of 10, it'll say "led a team of 10." If you led a team of 2, it won't write "led a team of 10" — even if you ask. The pushback only fires when claims aren't supported by what you actually said.

### What is the Honesty Audit?
Before delivering the final resume, the prompt builds an audit table: every claim in the draft is traced back to either something you said in the interview or a line in your existing resume. Anything that feels stronger than what you said gets flagged as ⚠️ "needs confirmation" or 🛑 "risk of overstating" — and resolved with you before delivery. You see exactly where each claim came from.

### What if the LLM still lets exaggerated claims through?
File a [bug report](../.github/ISSUE_TEMPLATE/bug_report.md). The Honesty Audit is the second safeguard (the interview pushback is the first), but we know neither is perfect. Real-world failure reports are how this gets better.

### Why do I "do the final audit myself"?
The LLM can only check consistency between what you told it and what was written. It cannot verify your real-world experience, detect if you've been consistently inflating since Q1, or confirm specific numbers are accurate. The explicit disclaimer protects you from trusting the audit blindly.

### Is the first generated resume ready to submit?
No. Always review the final output yourself, and expect a few back-and-forth iterations to refine wording, fix awkward phrasing, and correct mistakes. Any AI model can make mistakes or hallucinate, and inaccurate or incomplete information you provide will produce errors in the resume. The Honesty Audit checks consistency between what you said and what was written; it cannot verify real-world truth. You are responsible for the accuracy of what you send.

### Can I use this to write something other than a resume — like a cover letter?
Module 09 (post-coaching, opt-in) includes optional cover letter help with the same anti-exaggeration rules — but with an important caveat the prompt will also tell you directly: this system's rulebook is built for resumes, and it has no dedicated rules for letter structure. Treat any letter it drafts as a first draft, and have it reviewed by a trusted human before sending. **For academic applications (PhD, postdoc, faculty), this is crucial: have your cover letter, research statement, and all other application documents checked by a professor, advisor, or trusted expert in your field.** Academic conventions vary by field and country, and no prompt can verify them for your case. For other use cases (LinkedIn bio, personal statement) the prompt isn't designed for those, but you can adapt the principles.

### I have an ICDL (or MOS) certificate. Will the prompt include it?
Depends on three factors:
- **Region:** ICDL has strong recognition in Iran, GCC, and European markets — particularly the Fanni-Herfei (فنی‌حرفه‌ای) issued variant. In US/Canada/UK/Australia, ICDL is rarely known; MOS (Microsoft Office Specialist) is the recognized equivalent.
- **Posting:** if the posting explicitly mentions ICDL/MOS or computer literacy certifications, it gets included under Certifications.
- **Seniority:** for entry-level users (<2 years), ICDL/MOS is legitimate signal even without the posting explicitly asking. For mid-level/senior users with stronger credentials, it's usually omitted because it doesn't add signal alongside real domain experience.

When the certificate is included, the prompt breaks it down into concrete capabilities ("Excel: VLOOKUP, PivotTables for financial reporting") rather than just listing "ICDL certified" — because the recruiter needs to see what you can actually do, not just that you passed an exam.

### My current resume has skill bars / star ratings for each skill — will the prompt keep them?
No — the prompt removes decorative skill bars, star ratings (★★★★☆), percentage fills, filled-dot scales, color blocks, gauge graphics, and per-skill "Beginner/Intermediate/Advanced/Expert" labels. Three reasons:
1. **Unverifiable.** "Excel: 4/5 bars" doesn't mean anything specific. It's a self-claim dressed up as data.
2. **ATS-unfriendly.** Most parsers can't handle decorative graphics; some misparse the whole skills section.
3. **Recruiter perception.** Especially in Western markets, skill bars signal "junior/student template."

Instead, the prompt lists tools by name and demonstrates proficiency through experience bullets. This applies to both English and Persian resumes — many popular Persian templates default to skill bars, but substantive Iranian recruiters increasingly prefer concrete demonstration.

---

## Bilingual / Persian / Regional

### How does the Persian support work?
The entire prompt is bilingual. When you choose Persian at the start, the conversation continues in Persian. The resume output language is set separately (you can be interviewed in Persian and produce an English resume, or any combination). Persian outputs apply:

- Mirrored F-pattern (RTL) layout
- Tahoma / Vazirmatn / IRANSans fonts
- Persian/Jalali calendar (فروردین ۱۴۰۲ تا شهریور ۱۴۰۳)
- Humility framing (preserves numbers, softens ownership)
- Optional photo (most companies expect; default is to include unless you opt out)
- Conditional personal details (only if posting requires age/marital status)
- Platform-specific submission guidance for Jobvision, Jobinja, IranTalent, Karboom

### Can I be interviewed in Persian and produce an English resume?
Yes. Conversation language and resume output language are decoupled. This is a common pattern — Iranian professionals applying to international roles often want to think through their experience in Persian and produce the final resume in English.

### My Persian resume from another AI felt translated. Why?
That's the "AI-translation feel" — and yes, it's a real and known problem. Most AI tools default to translating English templates into Persian, which produces grammatically correct but rhythmically wrong text. This prompt has a dedicated section in Module 04B addressing five specific patterns: parallel-structure repetition with noun-form verbs, formal/written register where casual fits, English-syntax mirroring, predictable summary openers, and over-use of اضافه constructions. The prompt also iterates harder on Persian summaries — it asks "does this sound like a real Persian-speaker wrote this, or does it feel translated?" before accepting the draft.

### Why are technical terms not translated in Persian resumes?
Because Iranian tech professionals use English terms in their actual workplace conversations. Translating "leverage" → «اهرم» or "liquidation engine" → «موتور تسویه» sounds artificial and signals out-of-touch language use. The prompt protects these terms with a "translation test": if Iranian professionals would use the English term in real workplace conversation, keep it in English.

### Does it know about Iranian job platforms?
Yes — each major Iranian platform has its own submission model and the prompt adapts:
- **Jobvision:** profile fields ARE the resume (auto-rendered PDF). Optimizes for the structured form.
- **Jobinja:** structured profile primary, cover letter field prominent.
- **IranTalent:** both profile and PDF need tailoring.
- **Karboom / E-Estekhdam / smaller:** asks which platform, adapts.
- **Direct to company:** polished Persian RTL DOCX or PDF.

### Does it support languages other than English and Persian?
Not yet. Adding a language is a substantial contribution — see [CONTRIBUTING.md](../CONTRIBUTING.md#translations) for what's involved.

---

## Technical / Practical

### How long should my resume be? I've heard 1 page only.
The 1-page rule is outdated. Both Iranian platforms (Jobvision says 2 pages standard since 2022) and 2025 Western surveys (51% of recruiters explicitly prefer 2 pages) confirm seniority-calibrated length:

- **Entry-level (<2 years):** 1 page
- **Mid-level (2–7 years):** 1–2 pages
- **Senior (7–15 years):** 2 pages typical
- **Lead / Manager / Executive (15+):** 2–3 pages acceptable

Same rule applies to both English and Persian. The prompt avoids 1.5 pages specifically — multiple sources flag it as the worst length (looks padded).

### My resume came out at the wrong length. Why?
Two possibilities. (1) The prompt down-calibrated the content to the *posting's* seniority level, not your level — so a CTO applying to a mid-level role gets a 1–2 page mid-level-flavored resume, not a 3-page CTO resume. (2) If the length truly seems wrong, tell the LLM: "the seniority calibration is off — adjust to [target level]." Or report it as a bug if you can reproduce the wrong calibration.

### The Persian text rendering is broken in Word
Persian RTL with embedded English terms is technically tricky. The prompt includes specific RTL technical settings the LLM should apply (paragraph `bidirectional: true` + run-level `rightToLeft: true` + U+200F (RLM) prefix on every Persian paragraph). If the docx still renders incorrectly, copy the markdown output into a fresh Word document and apply the RTL settings manually, or open a bug report with the broken file attached.

### What's the Gap Visibility step?
After analyzing your resume against the posting (silently, during Phase 1) and before asking you about Full Rewrite vs. Quick Fix, the prompt surfaces hard-skill gaps as a quick informational table: skill / priority (🔴 Must-have / 🟡 Nice-to-have / 🟢 Implied) / time to baseline / demonstration path. This is **strictly informational** — never advisory. It never says "don't apply" or "you're not ready." You can proceed to tailoring directly, or preview the detailed skill plan (Module 09 Part A) first. Either path continues to the resume.

### What's the difference between Gap Visibility and the post-resume skill plan?
Gap Visibility (Module 06 Step 3.5) is a *preview snapshot* — short table, priority tags, rough estimates. Fires before you choose Full Rewrite vs. Quick Fix.

Module 09 Part A (post-resume coaching) is the *full development plan* — specific learning paths, demonstration projects, realistic time investments, transferable shortcuts, and a verification disclaimer. Fires opt-in after resume delivery. They don't duplicate; they serve different moments in the conversation.

### What are the V4 files (V4-Lean / V4-Compressed / V4-Restated)?
They are three alternative single-file packagings of the prompt, kept as a secondary option, not the default. Most people should use the recommended path-specific prompts (or the universal `master-prompt.md`), which are always current and include the academic path. The V4 files help mainly when your LLM keeps dropping rules partway through a long chat: `v4-lean` trims the audit, `v4-compressed` is imperative-only and short, and `v4-restated` repeats the critical rules right before each phase. See [`../prompts/README.md`](../prompts/README.md) for a description of each, and [`testing-status.md`](testing-status.md) for test status.

---

## Privacy / Safety

### Does this share my data with anyone?
The prompt itself doesn't transmit anything. Whatever you paste into your chosen LLM goes to that LLM's provider (Anthropic / OpenAI / Google). Read their privacy policies. None of this is sent to the project maintainers.

### Can the LLM hallucinate fake jobs, schools, or certifications?
The prompt is designed to prevent this through multiple layers: interview pushback, Honesty Audit, source-from-resume-first rule, number-sourcing rule, anti-lossy-paraphrasing rule. If you ever see invented content slip through, it's a bug — please report it.

### Is my resume safe to use as a tester feedback example?
Yes, but **redact personal information** before sharing in a public GitHub issue. Remove your real name, phone number, address, and email. Keep job titles and experience as they were so the report is reproducible.

---

## Contributing

### I tested the prompt — how do I share feedback?
The fastest channel is the tester survey we developed — a structured 15-question form, about 5–10 minutes: the **[Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA)** for English, or the **[Porsline version](https://survey.porsline.ir/s/fThG3cXG)** for Persian. If you prefer GitHub (public, discussable), open a [Test Feedback issue](../.github/ISSUE_TEMPLATE/test_feedback.md) instead; it covers the same questions.

### My LLM produced something weird — is this a bug?
Probably yes. LLMs are stochastic so occasional weirdness is expected, but patterns of weirdness are bugs. Open a [bug report](../.github/ISSUE_TEMPLATE/bug_report.md) with reproduction steps.

### Can I fork this and build my own version?
The CC BY-NC-ND license means you can't publicly distribute a modified version. But pull requests are welcome — contributions accepted into the main repo become part of the canonical version. If you want to build something substantially different and distribute separately, see [CONTACT.md](../CONTACT.md) to discuss a licensing arrangement.

### Where do I ask general questions?
Open a [Discussion](https://github.com/Reyhanehl/tailored-resume/discussions). If it's a concrete, actionable bug or feature request, open an [issue](https://github.com/Reyhanehl/tailored-resume/issues) instead — issues are reserved for those.
