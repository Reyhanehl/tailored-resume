# Prompts, which file to use

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

This folder holds every ready-to-paste master prompt. Pick **one** file, paste the whole thing as your first message in a fresh chat with any AI chat assistant (Claude, ChatGPT, Gemini, Copilot, Grok, DeepSeek or another), and follow along.

There are two groups:

1. **Recommended prompts** (the default for almost everyone), always current, split so you only paste what you need.
2. **Alternative architectures** (a secondary option), three single-file packagings for people whose LLM struggles to hold a long prompt.

If you are not sure, use a recommended prompt. Start with the [Quick decision guide](#quick-decision-guide) below.

> **For maintainers:** the recommended prompts are generated from the shared modules in [`../modules/`](../modules/) by [`../build.py`](../build.py). Do not hand-edit those prompt files; edit a module and run `python build.py`. The alternative-architecture files (`v4-*.md`) are standalone and hand-maintained. See [For maintainers](#for-maintainers).

---

## Quick decision guide

Answer three questions: **what language**, **what kind of role**, **how much help**.

| Your situation | Use this file |
|---|---|
| English industry job, want a full rewrite | `master-prompt-en-full.md` |
| English industry job, resume is close, want quick edits | `master-prompt-en-quickfix.md` |
| Persian industry job, want a full rewrite | `master-prompt-fa-full.md` |
| Persian industry job, resume is close, want quick edits | `master-prompt-fa-quickfix.md` |
| PhD / postdoc / faculty application, CV in English | `master-prompt-en-academic.md` |
| PhD / postdoc / faculty application, CV in Persian | `master-prompt-fa-academic.md` |
| Not sure, or want one file that does everything | `master-prompt.md` (universal) |

> 🎓 **The academic path is less mature than the industry path.** The two `*-academic` files were built and validated mainly against a single case study; they have not been refined or tested to the depth of the industry prompts. If you are applying for a PhD, postdoc, or faculty position, review the output carefully and have it checked by an advisor or someone in your field before you rely on it. Improving this path is a high-value contribution, see [CONTRIBUTING](../CONTRIBUTING.md).

If the prompt you picked is too long for your LLM to handle reliably, use the **compressed** version of the same file (see [Compressed variants](#compressed-variants)).

### Which LLM tier?

Paid models (Claude Opus / Fable tier, paid ChatGPT, paid Gemini, and similar) generally follow these prompts more reliably and write better prose than free models. If you are on a free model: (1) prefer a path-specific prompt over the universal one; (2) prefer the standard version over the compressed twin; (3) reach for the compressed twin only when you are using the universal prompt, you hit context-window limits, or the standard version starts forgetting instructions. Whatever the model, **review the final output yourself before using it**; a couple of refinement iterations are normal, and you are responsible for the accuracy of what you send.

---

## The three axes

**1. Language** of the resume output: English or Persian. (You can be interviewed in one language and get output in the other; the prompt asks.)

**2. Role type:**
- **Industry** resume, for normal jobs. Leads with work experience.
- **Academic** CV, for PhD / postdoc / research / faculty applications. A different document: leads with education and research, follows the academic length norm (2 to 4 pages), handles referees differently. If you open an industry prompt with an academic posting, it will notice and point you here.

**3. Depth:**
- **Full Rewrite Journey:** a 12-question interview, then a new resume built from your real experience. Best when the resume needs real work.
- **Quick Rewrite:** one message with a few short questions per role, answered all at once, then a full new resume. Best when the resume undersells you and time is short. (In the full and universal prompts; industry only.)
- **Quick Fix Mode:** no interview; a targeted edit list for a resume that is already close. (Industry only; academic CVs are always built through the full process.)

---

## Recommended prompts

Built from the shared modules, so they always carry the latest rules. Each also has a **compressed** twin (see below).

### Industry resumes

| File | Language | Depth |
|---|---|---|
| `master-prompt-en-full.md` | English | Full Rewrite |
| `master-prompt-en-quickfix.md` | English | Quick Fix |
| `master-prompt-fa-full.md` | Persian | Full Rewrite |
| `master-prompt-fa-quickfix.md` | Persian | Quick Fix |

### Academic CVs

| File | Language |
|---|---|
| `master-prompt-en-academic.md` | English |
| `master-prompt-fa-academic.md` | Persian |

Academic prompts are full-process only (no Quick Fix); an academic CV is a comprehensive document built deliberately.

### Universal

| File | Covers |
|---|---|
| `master-prompt.md` | Every language and mode in one file: industry + academic + Quick Fix. Largest file. Use it if you do not want to choose, or your situation is mixed. It includes the dedicated academic path and, being module-built, carries every current rule. |

---

## Compressed variants

Every recommended prompt is also available in a **compressed** version in the [`compressed/`](compressed/) folder: same filename with `-compressed` before the `.md`.

| Full file | Compressed twin |
|---|---|
| `master-prompt.md` | `compressed/master-prompt-compressed.md` |
| `master-prompt-en-full.md` | `compressed/master-prompt-en-full-compressed.md` |
| `master-prompt-fa-full.md` | `compressed/master-prompt-fa-full-compressed.md` |
| `master-prompt-en-quickfix.md` | `compressed/master-prompt-en-quickfix-compressed.md` |
| `master-prompt-fa-quickfix.md` | `compressed/master-prompt-fa-quickfix-compressed.md` |
| `master-prompt-en-academic.md` | `compressed/master-prompt-en-academic-compressed.md` |
| `master-prompt-fa-academic.md` | `compressed/master-prompt-fa-academic-compressed.md` |

**What compressed means:** it keeps every rule but strips worked examples, rationale, and repetition. Roughly a fifth to a quarter the length of the full prompt (for example, the universal prompt is ~3,600 lines; its compressed twin is ~600).

**When to use compressed:** long prompts can overwhelm an LLM, it starts forgetting earlier instructions partway through, especially on free-tier models, smaller context windows, or long multi-turn sessions. If the full prompt misbehaves that way, switch to the compressed twin.

**Trade-off:** the full prompt's examples and explanations help an LLM apply the rules well. The compressed prompt is more reliable on length but gives the model less guidance. **If your LLM handles the full prompt fine, prefer the full prompt.** Use compressed only when length is the problem.

---

## Alternative architectures

The [`alternative-architectures/`](alternative-architectures/) folder holds `v4-lean.md`, `v4-restated.md`, and `v4-compressed.md`: three **single-file** packagings of the prompt. They are a **secondary option, not the default.** They came out of an A/B/C experiment to find which packaging an LLM follows most reliably on a long prompt.

**When you might reach for one:** your LLM keeps dropping rules partway through a long chat and you want a packaging built to fight that, or you simply prefer one complete file over choosing a path-specific prompt.

**One honest caveat (applies to all three):** they predate the module build, so they are frozen snapshots. Their header order and section order were synced with the current prompts on 2026-07-18, but they carry only a **light academic branch, not the full dedicated academic path** (for a serious PhD/postdoc application use `master-prompt-*-academic.md` or the universal `master-prompt.md`), and they may be behind on a few of the newest fine edits. For most people the recommended prompts above are the better choice.

| File | What it is | Reach for it when |
|---|---|---|
| `alternative-architectures/v4-lean.md` | Full content, with a trimmed imperative pre-flight audit instead of the long checklist. | Your LLM seems to treat the long audit as reference text and skips it. |
| `alternative-architectures/v4-restated.md` | Full content, and it repeats the most critical rules right before each phase (`PHASE BOUNDARY RECAP`). | Your LLM forgets earlier rules by the time it writes the resume. |
| `alternative-architectures/v4-compressed.md` | Imperative-only, ~550 lines. Shortest complete prompt. | Weak or free models, or a very tight context window. |
| `alternative-architectures/v4-compressed-documentation.md` | A maintainer reference that explains `v4-compressed.md`. **Not a prompt.** | Never paste it into an LLM; it is for people editing the compressed file. |

---

## Every prompt at a glance

All 17 prompt files plus one maintainer reference (the 7 main ones here, plus the `compressed/` and `alternative-architectures/` subfolders), so you can see the whole shape at once.

| File | Language | Role | Depth | Group |
|---|---|---|---|---|
| `master-prompt-en-full.md` | English | Industry | Full Rewrite | Recommended |
| `compressed/master-prompt-en-full-compressed.md` | English | Industry | Full Rewrite | Recommended (compressed) |
| `master-prompt-en-quickfix.md` | English | Industry | Quick Fix | Recommended |
| `compressed/master-prompt-en-quickfix-compressed.md` | English | Industry | Quick Fix | Recommended (compressed) |
| `master-prompt-fa-full.md` | Persian | Industry | Full Rewrite | Recommended |
| `compressed/master-prompt-fa-full-compressed.md` | Persian | Industry | Full Rewrite | Recommended (compressed) |
| `master-prompt-fa-quickfix.md` | Persian | Industry | Quick Fix | Recommended |
| `compressed/master-prompt-fa-quickfix-compressed.md` | Persian | Industry | Quick Fix | Recommended (compressed) |
| `master-prompt-en-academic.md` | English | Academic CV | Full only | Recommended |
| `compressed/master-prompt-en-academic-compressed.md` | English | Academic CV | Full only | Recommended (compressed) |
| `master-prompt-fa-academic.md` | Persian | Academic CV | Full only | Recommended |
| `compressed/master-prompt-fa-academic-compressed.md` | Persian | Academic CV | Full only | Recommended (compressed) |
| `master-prompt.md` | English + Persian | Industry + Academic | Full + Quick Fix | Recommended (universal) |
| `compressed/master-prompt-compressed.md` | English + Persian | Industry + Academic | Full + Quick Fix | Recommended (universal, compressed) |
| `alternative-architectures/v4-lean.md` | English + Persian | Industry (light academic) | Full + Quick Fix | Alternative architecture |
| `alternative-architectures/v4-restated.md` | English + Persian | Industry (light academic) | Full + Quick Fix | Alternative architecture |
| `alternative-architectures/v4-compressed.md` | English + Persian | Industry (light academic) | Full + Quick Fix | Alternative architecture |
| `alternative-architectures/v4-compressed-documentation.md` | n/a | n/a | n/a | Maintainer reference (not a prompt) |

Older versions live in [`archive/`](archive/) for history; they are not for use. See [`archive/README.md`](archive/README.md).

---

## For maintainers

The recommended prompts are built, not written. To change a rule:

1. Edit the relevant module in [`../modules/`](../modules/). For compressed output, also edit the matching file in [`../modules/compressed/`](../modules/compressed/).
2. Run `python build.py` from the project root.
3. `python build.py --check` verifies every prompt is up to date.
4. `python build.py --list` shows the module recipe for each prompt.

The build script preserves each prompt's header block (everything up to `# BEGIN PROMPT`) and regenerates the body from the modules. Full prompts are written to this folder; compressed twins are written to `compressed/`.

The alternative-architecture files (`alternative-architectures/v4-*.md`) are **not** built by `build.py`. They are standalone and hand-maintained; changes to them must be applied by hand.
