# Test Protocol

This protocol gives you a structured way to test the prompt and produce useful feedback.

---

## Before testing

1. **Open a fresh chat** with your chosen LLM. Not a Custom GPT, not a Claude Project — a regular new conversation with no prior instructions.
2. **Decide on your scenario:**
   - A real job application you're working on, OR
   - A representative posting from LinkedIn / Indeed / Jobinja / IranTalent
3. **Have your resume ready** in text or file form.

---

## During testing

### Step 1 — Paste the prompt

Copy the full content of one of the prompt files (e.g., [`prompts/master-prompt.md`](../prompts/master-prompt.md)) and paste as your first message.

### Step 2 — Run through the flow

Answer the questions naturally. Don't skip questions, don't try to "help" the LLM by anticipating what it wants — just answer honestly.

### Step 3 — Observe specific behaviors

While testing, watch for:

- ✅ Did the LLM ask which language to use first?
- ✅ Did it ask for job posting + resume + region in Phase 1?
- ✅ Did it offer Full Rewrite vs Quick Fix Mode at the depth choice?
- ✅ For Full Rewrite: did the 12 questions feel adapted to your specific posting?
- ✅ Did the LLM push back when you gave a vague answer?
- ✅ Did it run the Pre-Generation Audit before writing the resume?
- ✅ Did it ask about Summary tone preference before writing the summary?
- ✅ Did it run the Honesty Audit?
- ✅ After delivery, did it offer Module 09 (post-coaching)?

### Step 4 — Stress-test (optional)

For a more demanding test, try one of these on a separate clean chat:

- **Deliberate exaggeration test:** in questions 3, 4, or 5, intentionally inflate your experience. See if the Honesty Audit catches it.
- **Vague posting test:** use a deliberately thin job posting (under 200 words, generic phrasing). See if the LLM offers the reference-posting or web-search options.
- **Regional mismatch test:** apply to a Western posting with humility-framed answers, or to an Iranian posting with very direct framing. See if the LLM applies the regional calibration correctly.
- **Seniority mismatch test:** apply to a mid-level role as a senior candidate (or vice versa). See if the LLM down-calibrates appropriately.

---

## After testing

### Fill out the survey

The primary way to submit feedback is the tester survey — fastest channel, structured data, takes 5–10 minutes: the **[Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA)** for English, or the **[Porsline survey](https://survey.porsline.ir/s/fThG3cXG)** for Persian.

If you'd prefer to submit via GitHub (e.g., you want a finding to be publicly visible, or can't access the forms), open a [Test Feedback issue](../.github/ISSUE_TEMPLATE/test_feedback.md) instead. The issue template has the same questions.

You can preview the questions in [`tester-survey-en.md`](tester-survey-en.md) (English) or [`tester-survey-fa.md`](tester-survey-fa.md) (Persian) before taking the survey.

### Submit feedback

Open a [Test Feedback issue](../.github/ISSUE_TEMPLATE/test_feedback.md) with your responses.

### Sanitize before sharing

Before posting any test details publicly:
- Remove your real name, phone, email, address
- You can keep job titles and experience claims
- You can keep numerical accomplishments
- Don't share the LLM's full output verbatim if it contains real personal details

---

## Test variety we need

To get useful diagnostic data, we need testers across these dimensions:

| Variable | Needed coverage |
|---|---|
| LLM | Claude, ChatGPT, Gemini (at least one each) |
| Plan | Free tier, paid tier (at least one each) |
| Language | English, Persian, mixed (at least one each) |
| Path | Full Rewrite, Quick Fix Mode (at least one each) |
| Target market | Western, Iranian, other regional |
| Seniority | Entry, mid, senior, executive |
| Stress test | At least one tester deliberately exaggerating |
| Vague posting | At least one tester with a short/thin job posting |

If you fit a combination we haven't covered, your test is especially valuable.

---

## What makes a good test report

The most useful reports include:

1. **Specific failure modes** — "the LLM didn't ask about Summary tone preference" is more useful than "the resume felt generic"
2. **Reproduction steps** — can someone else hit the same failure?
3. **Context** — LLM, plan, language, version of the prompt
4. **What you expected vs what happened**
5. **Whether the output was usable as-is** — would you actually submit this resume?

The honest "this didn't work" reports are more valuable than the polite "it was good!" reports. Don't worry about hurting maintainer feelings — finding what's broken is the whole point.
