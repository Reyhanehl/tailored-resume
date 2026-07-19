# Alternative architectures

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

Three **single-file** packagings of the prompt, from an A/B/C experiment on which packaging an LLM follows most reliably over a long conversation. They are a **secondary option, not the default**, for most people the recommended prompts in [`../`](../) are the better choice; start with the decision guide in [`../README.md`](../README.md).

**When you might reach for one:** your LLM keeps dropping rules partway through a long chat and you want a packaging built to fight that, or you simply prefer one complete file over choosing a path-specific prompt.

| File | What it is | Reach for it when |
|---|---|---|
| `v4-lean.md` | Full content, with a trimmed imperative pre-flight audit instead of the long checklist. | Your LLM seems to treat the long audit as reference text and skips it. |
| `v4-restated.md` | Full content, and it repeats the most critical rules right before each phase (`PHASE BOUNDARY RECAP`). | Your LLM forgets earlier rules by the time it writes the resume. |
| `v4-compressed.md` | Imperative-only, ~550 lines. Shortest complete prompt. | Weak or free models, or a very tight context window. |
| `v4-compressed-documentation.md` | A maintainer reference that explains `v4-compressed.md`. **Not a prompt.** | Never paste it into an LLM; it is for people editing the compressed file. |

**One honest caveat (applies to all three prompts):** they predate the module build system, so they are frozen snapshots. Their header order and section order were synced with the current prompts on 2026-07-18, but they carry only a **light academic branch, not the full dedicated academic path** (for a serious PhD/postdoc application use `../master-prompt-en-academic.md`, `../master-prompt-fa-academic.md`, or the universal `../master-prompt.md`), and they may be behind on a few of the newest fine edits.

**A second honest caveat, about the dashboard:** the V4 variants do not include Module 10 (Background Profile export and reuse) and do not emit the `resume-data` code block after the Tailoring Report. The project's offline dashboard ([`../../dashboard/index.html`](../../dashboard/index.html)) reads that block to build its insight cards, so for V4 output the coverage donut, priority gaps, honesty counts, and label map will not appear; the standard report cards still render. This absence is documented on purpose rather than patched in, the variants stay frozen snapshots; if you want the profile export or the full dashboard cards, use the current prompts in [`../`](../).

> **For maintainers:** these files are **not** built by `build.py`. They are standalone and hand-maintained; changes must be applied by hand.
