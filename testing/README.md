# Testing

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

This folder contains everything you need to help test the prompt and submit structured feedback.

## How to submit feedback

**Primary channel: the tester survey**

We collect test feedback through a structured survey — the fastest way to share your experience and the most useful data for us:

- 🇬🇧 **English:** [Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA)
- 🇮🇷 **Persian:** [Porsline survey](https://survey.porsline.ir/s/fThG3cXG)

Either takes about 5–10 minutes after you finish testing.

If you prefer GitHub (e.g., you want public discussion of a specific finding, or you can't access the forms), you can open a [Test Feedback issue](../.github/ISSUE_TEMPLATE/test_feedback.md) instead. The issue template covers the same essential questions.

## Files in this folder

| File | Purpose |
|---|---|
| `test-protocol.md` | Step-by-step testing protocol with variety guidelines (start here) |
| `test-3-protocol.md` | Structured Test 3 protocol: adversarial scenarios that validate Edits I–Y and Academic mode, with a per-edit scorecard |
| `tester-survey-en.md` | English survey questions (reference copy — primary form is the Google Form) |
| `tester-survey-fa.md` | Persian survey questions (reference copy — primary form is on Porsline) |

## How to test

1. Read [`test-protocol.md`](test-protocol.md) for the recommended approach
2. Pick a prompt from [`../prompts/`](../prompts/) — the current recommended files are the 7 path-specific and universal prompts (see the [decision guide](../prompts/README.md#quick-decision-guide)); the historical V4 variants (`v4-lean.md`, `v4-compressed.md`, `v4-restated.md`) live in [`../prompts/alternative-architectures/`](../prompts/alternative-architectures/) and are tested as a separate architecture-comparison track
3. Open a **fresh chat** with your chosen LLM (Claude, ChatGPT, Gemini or any other)
4. Paste the prompt
5. Run through the flow with a real or representative job posting
6. **Take the survey** — [Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA) (English) or [Porsline](https://survey.porsline.ir/s/fThG3cXG) (Persian) — or open a [GitHub issue](../.github/ISSUE_TEMPLATE/test_feedback.md) if you prefer

## What we look for

- **Phase order:** did the LLM run all phases in order?
- **Interview pacing:** did the LLM ask one question at a time, or bundle multiple together?
- **Interview pushback:** when your answers were brief or vague, did the LLM push back for more detail — or just compliment them and move on?
- **Regional match:** did the output match your selected market?
- **Honesty Audit:** did it catch deliberate exaggerations? (Bonus: test with intentional inflation in 1–2 answers.)
- **Language naturalness:** did Persian/English feel natural — or AI-translated?
- **Persian-specific:** did the prose rhythm feel like a real Persian-speaker wrote it, or like translated English?
- **Voice match:** did the resume sound like *you*, or like a generic AI output?
- **Story material:** did bullets reference your specific moments and phrasings from the interview, or did they get flattened to generic claims?
- **Page length:** did the page length match your seniority level?
- **Gap Visibility step:** did it fire? Was it informational and non-advisory (or did it feel discouraging)?
- **Step completion:** did Module 07 Step 1.5 (Summary tone) and Module 09 (Post-coaching) actually fire?
- **Background Profile:** was the Module 10 export offered at session end? If you paste a saved profile into a new session, does it offer the delta-interview vs fresh-interview choice?
