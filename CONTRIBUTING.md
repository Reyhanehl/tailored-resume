# Contributing

> **[🇮🇷 نسخه‌ی فارسی](CONTRIBUTING.fa.md)**

Thank you for considering contributing to Tailored Resume. This document covers how to help productively.

---

## The most valuable contribution: real-world testing

This project improves through real usage. The single most useful thing you can do is **test the prompt on a real job application** and share what worked and what didn't.

### How to submit test feedback

1. Use the prompt on a real or representative job posting
2. Note any failure modes (skipped steps, wrong outputs, awkward phrasing, regional missteps)
3. Share what you found, through either channel:
   - **Option 1 — the tester survey** (fastest): a structured 15-question form, about 5–10 minutes — [Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA) for English, [Porsline](https://survey.porsline.ir/s/fThG3cXG) for Persian
   - **Option 2 — a [Test Feedback issue](.github/ISSUE_TEMPLATE/test_feedback.md)** (public and discussable on GitHub)
4. Include: which LLM and plan, which language, which path (Full Rewrite or Quick Fix), and what specifically went wrong (or right)

Don't worry about "bothering" the maintainers with feedback. Repeated independent failure reports are the cheapest, most reliable way to find structural problems.

---

## Help improve the academic path

The academic CV workflow (the `*-academic` prompts) is the least-tested part of the project, developed so far from a single case study. It needs input from people who know academic hiring: if you have used it for a real PhD, postdoc, or faculty application, or you know the CV conventions of a specific field or country, please help. You can open an [Issue](.github/ISSUE_TEMPLATE/bug_report.md) describing what was off, [suggest an improvement](.github/ISSUE_TEMPLATE/feature_request.md), or submit a pull request. Field-specific and country-specific corrections are exactly what will make this path trustworthy. (Follow the same PR flow described below.)

---

## Translations

The prompt currently supports English and Persian. Adding a new language is a major contribution. Here's what's involved:

1. **Translate the master prompt** preserving structure and rules
2. **Adapt cultural calibration** for the target market (humility framing, photo norms, date format, etc.)
3. **Add a regional conventions module** equivalent to `04A_region_western.md` or `04B_region_iran.md`
4. **Document local job platform conventions** (equivalent to the Iranian platform guidance for Jobvision/Jobinja)
5. **Add region-specific banned-words list** (cultural buzzwords vary)

If you'd like to add a language, open an issue first to discuss scope and approach.

---

## Bug reports

Use the [Bug Report template](.github/ISSUE_TEMPLATE/bug_report.md). Include:

- Which LLM and plan you used (Claude, ChatGPT, Gemini or another; free or paid)
- Which version of the prompt
- Steps to reproduce
- What you expected
- What actually happened
- Screenshots if relevant

---

## Feature requests

Use the [Feature Request template](.github/ISSUE_TEMPLATE/feature_request.md). Be specific about:

- The problem you're trying to solve (not just the feature you want)
- Real-world cases where this feature would have mattered
- Whether you'd be willing to test a prototype

---

## Pull requests

This project is licensed under CC BY-NC-ND 4.0 — the "NoDerivatives" clause means you can't publicly distribute your own modified version of the prompt. **But pull requests against this repo are explicitly welcomed**, because contributions accepted into the main repo become part of the canonical version (not a separate derivative).

If you want to submit a prompt change directly:

1. Fork the repo (forking for the purpose of contributing back is fine — you just can't publish your fork as a competing version)
2. Create a branch (`git checkout -b feature/your-feature-name`)
3. Make changes, keeping the changelog updated
4. Commit with a clear message
5. Push to your fork
6. Open a pull request against the main branch with a description of what changed and why

Pull requests that touch the master prompt are especially welcome — but please open an issue first to discuss the change, since prompt changes have non-obvious interaction effects.

**By submitting a pull request, you agree that your contribution will be licensed under the same CC BY-NC-ND 4.0 terms as the rest of the project.**

If you want to build something substantially different and distribute it as a separate project, see [CONTACT.md](CONTACT.md) to discuss a separate license arrangement.

---

## Design principles

When contributing, keep the project's non-negotiable principles in mind:

1. **Deep tailoring is the product; honesty is the guarantee.** The resume is tailored to one specific posting, and every claim stays inside the candidate's real experience so they can back it up in the interview. Don't add features that loosen either half.
2. **Field-agnostic mechanism, field-aware interpretation.** Don't lock the prompt to specific industries.
3. **Always provide ready-to-paste content** — never narrative instructions.
4. **Quote evidence** when judging the user's resume.
5. **Preserve specificity** — no lossy paraphrasing.
6. **Bilingual throughout** — features that work in English must have a Persian equivalent.

The full principle list is in [`docs/design-principles.md`](docs/design-principles.md).

---

## Code of conduct

We follow standard open-source community norms. Be respectful, assume good intent, and remember that the maintainers are volunteers. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## Questions?

For general questions, open a [discussion](https://github.com/Reyhanehl/tailored-resume/discussions) rather than an issue. Issues are for actionable bugs and feature requests.
