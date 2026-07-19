# Roadmap

> **[🇮🇷 نسخه‌ی فارسی](ROADMAP.fa.md)**

A living document, not a promise. It shows the current direction of Tailored Resume. Items can change based on test feedback.

## Now (in progress)

- **Test 3, the first formal structured test round.** Validate the recommended prompts on real applications: does the calibrated feedback cut empty praise, does source separation stop the Summary fusing distinct experiences, does technical-term verification catch invented skill names, does the name-first header render correctly. See [`testing/test-3-protocol.md`](testing/test-3-protocol.md).
- **Native Persian review** of the newer Persian phrasings and the Natural Persian Prose guidance (Module 04B), currently written to the best of the author's understanding.

## Next

- **English two-column template** for direct-to-recruiter and LinkedIn use. The single-column, ATS-safe English template already ships in [`templates/`](templates/), alongside the Persian RTL template.
- **A visual before-and-after example** in [`docs/examples.md`](docs/examples.md): a real, anonymized resume shown before and after tailoring.
- **More languages.** The architecture is built for it; adding a language is a documented contribution, see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Parked (researched, waiting on test data)

- **Selective INLINE bold emphasis of posting keywords (mid-sentence).** Researched 2026-07-18: ATS systems strip formatting, so bolding has no parsing effect; restrained bolding of metrics and achievements is endorsed by resume professionals, but aggressive per-keyword bolding annoys part of recruiters and is becoming an AI-generated tell. A nuanced opt-in rule (structural bold by default; at most ~5 bolded achievement phrases resume-wide on request) is drafted conceptually but deliberately NOT added to the prompts until Test 3 shows how real recruiters and LLMs behave. Note: this parked item is about bolding words INSIDE bullet sentences. The bold lead-in bullet LABELS shipped as Edit AD (2026-07-19) are a different, structural pattern and are now standard.

## Shipped from this roadmap

- **Local dashboard v1 (2026-07-19).** A self-contained offline page, [`dashboard/index.html`](dashboard/index.html): paste the prompt's output, see the resume rendered in a real layout next to keyword coverage, remaining gaps, and interview talking points, with one-click print to PDF and Word (.doc) export, automatic Persian RTL rendering, and a bilingual UI. It also parses the `resume-data` block that v5.0.0+ prompts emit into deeper insight cards, including the honesty-audit flags and the gap snapshot. The Word and DOCX templates stay exactly as they are; the dashboard is an additional way to view results, not a replacement. Remaining ideas stay open below.

## Exploring (bigger ideas)

- **Dashboard v2.** Side-by-side comparison of two tailored versions of the same resume, and possibly a per-section strength card. (Parsing the honesty-audit flags and the gap snapshot already shipped with v1's `resume-data` insight cards.)

## Not planned

- Auto-submitting applications, or anything that produces content you cannot defend in an interview. The whole point of the project is a tailored resume the person behind it can fully back up, so the interview never catches them by surprise.

---

Have an idea? Open a [feature request](.github/ISSUE_TEMPLATE/feature_request.md) or start a discussion.
