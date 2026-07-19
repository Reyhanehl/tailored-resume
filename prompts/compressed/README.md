# Compressed prompts

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

Every recommended prompt in [`../`](../) has a compressed twin here: same filename with `-compressed` before the `.md`.

**What compressed means:** every rule is kept, but worked examples, rationale, and repetition are stripped. Roughly a fifth to a quarter the length of the full prompt (the universal prompt is ~3,600 lines; its twin here is ~600).

**When to use one:** long prompts can overwhelm an LLM, it starts forgetting earlier instructions partway through, especially on free-tier models, smaller context windows, or long multi-turn sessions. If the full prompt misbehaves that way, switch to the compressed twin of the same file.

**Trade-off:** the full prompt's examples help an LLM apply the rules well. The compressed twin is more reliable on length but gives the model less guidance. **If your LLM handles the full prompt fine, prefer the full prompt.** Use compressed only when length is the problem.

Not sure which file you need in the first place? Start with the decision guide in [`../README.md`](../README.md).

> **For maintainers:** these files are **generated**. Never hand-edit them; edit the module (and its twin in `modules/compressed/`) and run `python build.py` from the project root.
