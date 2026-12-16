# Modules

This folder contains the 16 modular components of the master prompts. Each full module is self-contained and opens with a short YAML header (a `name` and a `description` field), the same kind of header Agent Skills use. They are flat numbered files, not packaged skills: a real skill is a folder of its own with a `SKILL.md` file inside, so to install a module as a skill, give it its own folder and name the file `SKILL.md`. The compressed twins in `compressed/` carry no header. The modules are suitable for use in:

- Claude Projects (as project knowledge files)
- ChatGPT Custom GPTs (as instruction files)
- Gemini Gems (as configuration)
- Any agent-aware platform that supports skill-based routing

If you want a single-file version to paste into a regular chat, use [`../prompts/master-prompt.md`](../prompts/master-prompt.md) instead.

## Module map

**Core modules (00 to 09).** Every prompt is built from a subset of these; the build recipes in [`../build.py`](../build.py) (`python build.py --list`) show which modules each prompt uses.

| File | Purpose |
|---|---|
| `00_master_orchestrator.md` | Language toggle, phase coordination, Pre-Generation Audit |
| `01_interview_questions.md` | 12-question discovery interview with adaptive customization |
| `02_banned_words.md` | English + Persian banned-word tables with replacements |
| `03_bullet_frameworks.md` | XYZ / STAR / CAR with adaptive selection by experience level |
| `04A_region_western.md` | US / UK / EU / Canada / Australia conventions |
| `04B_region_iran.md` | Iranian market conventions: RTL, calendar, photo, platform-specific submission |
| `05_honesty_audit.md` | Claim-by-claim verification before delivery |
| `06_intake.md` | Phase 1 intake with evidence rule, domain-term protection, counter-evidence scan |
| `07_output_format.md` | Template choice, summary tone preference, output structures |
| `08_quick_fix_mode.md` | Alternative path: structured edit report instead of full rewrite |
| `09_post_coaching.md` | Opt-in skill plan + interview prep |

**Background Profile.** Included in every build recipe.

| File | Purpose |
|---|---|
| `10_background_profile.md` | End-of-session structured export (tagged skills, story bank, application record) + start-of-session reuse via a short delta interview |

**Academic pair.** Used only by the academic prompts (and the universal prompt), where they replace `01_interview_questions.md` and `07_output_format.md`.

| File | Purpose |
|---|---|
| `01_academic_interview.md` | Academic discovery interview: research interests, methods, publications, teaching, fit |
| `07_academic_output.md` | Academic CV output: conditional sections, academic length norm, referees carve-out |

**Style B pair.** Alternative-style references kept for comparison; they appear in **no** build recipe and are not part of any prompt.

| File | Purpose |
|---|---|
| `00_master_orchestrator_styleB.md` | Alternative-style orchestrator (reference only) |
| `07_output_format_styleB.md` | Alternative-style output format (reference only) |

## How to use as a Claude Project

1. Create a new Claude Project
2. Upload the modules matching your path as project knowledge; the build recipes in [`../build.py`](../build.py) show which modules each prompt uses (`python build.py --list`)
3. **Exclude the two `_styleB` files.** They are alternative-style references, not part of any recipe, and uploading both orchestrators would give the Project two conflicting instruction sets
4. Include the academic pair only for academic CVs (it replaces the industry interview and output modules)
5. The Project will route to relevant modules based on the conversation phase

## How to use as a ChatGPT Custom GPT

1. Create a new Custom GPT
2. Concatenate the modules for your path into the system instructions (or paste the hybrid `master-prompt.md`)
3. Configure as appropriate

## How to use as a Gemini Gem

Same as ChatGPT, paste the hybrid into the Gem's custom instructions.
