# Archive

These are older versions of the prompt, kept for history. **They are not for use.** For a working prompt, go up one level to [`../`](../) and read [`../README.md`](../README.md).

They show how the project evolved. Each round of real-world testing made the prompt longer, until long prompts started to lose reliability on smaller models. That is what led to the split, path-specific files and the compressed variants in use today.

| File | What it was |
|---|---|
| `v2.4.md` | An early complete single-file version (adaptive language detection, vague-posting handling, a summary tone step). |
| `v3.0.md` | The first version that felt close to complete (evidence rule, domain-term protection, number-sourcing, Iranian platform guidance). At roughly 2,000 lines it was long enough that LLMs began skipping instructions, which prompted the A/B/C experiment below. |
| `version-a-lean.md` | The original "Lean" architecture experiment (a trimmed audit), later carried forward as `v4-lean`. |
| `version-b-compressed.md` | The original "Compressed" (actions-only) architecture experiment, later carried forward as `v4-compressed`. |
| `version-b-documentation.md` | The maintainer companion documentation for the compressed experiment. |
| `version-c-restated.md` | The original "Restated" architecture experiment (critical rules repeated at phase boundaries), later carried forward as `v4-restated`. |

For the full narrative of what changed and when, see [`../../CHANGELOG.md`](../../CHANGELOG.md).
