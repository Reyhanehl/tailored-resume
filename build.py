#!/usr/bin/env python3
"""
build.py, Tailored Resume prompt builder.

Regenerates every master prompt in prompts/ from the canonical modules in modules/.

WHY THIS EXISTS
---------------
Each master prompt is an assembled copy of several modules glued together.
When a rule changes, it changes in ONE module, but that change must reach every
prompt that contains a copy of it. Doing that by hand across 13+ large files is
slow and error-prone (a greedy hand-propagation once destroyed five modules).

This script makes propagation reliable: edit the modules, run `python build.py`,
and every prompt is regenerated fresh, guaranteed consistent with the modules.

USAGE
-----
    python build.py            # rebuild every prompt and the skill
    python build.py --check    # verify prompts and skill are up to date, do not write
    python build.py --list     # list the build recipes and exit
    python build.py --zip      # rebuild, then package the skill as dist/tailored-resume.zip
    python build.py --release-notes v5.1.0   # print that version's CHANGELOG section (fails if missing)

After editing anything in modules/, run `python build.py` and commit the result.
The zip is a release download (zip files are git-ignored). You do not build it by hand.
To release: rename CHANGELOG.md's "## [Unreleased]" heading to the version (for example
"## [5.1.0] - 2027-01-10"), commit, then push a matching tag (git tag v5.1.0, then
git push origin v5.1.0). The workflow .github/workflows/release-skill.yml then checks
everything, builds the zip and publishes the release with that CHANGELOG section as notes.
A second workflow, .github/workflows/check.yml, runs `build.py --check` on every push.
"""

import sys
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
MODULES = ROOT / "modules"
PROMPTS = ROOT / "prompts"

SEP = "\n\n---\n\n"


# ----------------------------------------------------------------------
# Recipes: which modules compose each prompt, and in what order.
# 'header_from' copies the intro/header block (everything up to and
# including the "# BEGIN PROMPT" line) from the existing prompt file so
# per-file framing is preserved. If the file does not exist yet, a
# minimal header is generated from 'title'.
# ----------------------------------------------------------------------

# Full-size modules
FULL = {
    "00":  "00_master_orchestrator.md",
    "01":  "01_interview_questions.md",
    "01a": "01_academic_interview.md",
    "02":  "02_banned_words.md",
    "03":  "03_bullet_frameworks.md",
    "04A": "04A_region_western.md",
    "04B": "04B_region_iran.md",
    "05":  "05_honesty_audit.md",
    "06":  "06_intake.md",
    "07":  "07_output_format.md",
    "07a": "07_academic_output.md",
    "08":  "08_quick_fix_mode.md",
    "09":  "09_post_coaching.md",
    "10":  "10_background_profile.md",
}

# Compressed modules live in modules/compressed/ with the same filenames.
COMPRESSED_DIR = MODULES / "compressed"

RECIPES = {
    # Industry, full rewrite
    "master-prompt-en-full.md":      ["00", "06", "01", "02", "03", "04A", "05", "07", "09", "10"],
    "master-prompt-fa-full.md":      ["00", "06", "01", "02", "03", "04B", "05", "07", "09", "10"],
    # Industry, quick fix
    "master-prompt-en-quickfix.md":  ["00", "06", "02", "03", "04A", "08", "09", "10"],
    "master-prompt-fa-quickfix.md":  ["00", "06", "02", "03", "04B", "08", "09", "10"],
    # Academic CV
    "master-prompt-en-academic.md":  ["00", "06", "01a", "02", "03", "04A", "05", "07a", "09", "10"],
    "master-prompt-fa-academic.md":  ["00", "06", "01a", "02", "03", "04B", "05", "07a", "09", "10"],
    # Universal, all paths in one file
    "master-prompt.md":              ["00", "06", "01", "01a", "08", "02", "03",
                                      "04A", "04B", "05", "07", "07a", "09", "10"],
}

# Which recipes also get a compressed twin (prompts over ~500 lines).
# Compressed twin filename: <stem>-compressed.md, written to prompts/compressed/
COMPRESS_TARGETS = [
    "master-prompt-en-full.md",
    "master-prompt-fa-full.md",
    "master-prompt-en-quickfix.md",
    "master-prompt-fa-quickfix.md",
    "master-prompt-en-academic.md",
    "master-prompt-fa-academic.md",
    "master-prompt.md",
]


# ----------------------------------------------------------------------
# Skill (open Agent Skills format): ONE skill folder built from the same modules, so the
# skill and the paste-in prompts can never drift apart.
#   SKILL.md      frontmatter + skill notes + the orchestrator (Module 00)
#   references/   every other module, read only when its step comes up
#   assets/       the Word templates, copied byte for byte
# ----------------------------------------------------------------------
SKILL_NAME = "tailored-resume"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
TEMPLATES = ROOT / "templates"
DIST = ROOT / "dist"

# At most 1,024 characters: the Agent Skills format's limit, which claude.ai
# uploads follow too. It is written unquoted into the YAML frontmatter, so it
# must not contain ": " or " #". Both are checked at build time.
SKILL_DESCRIPTION = (
    "Tailors a resume or academic CV to one job posting, in English or Persian "
    "(Farsi), without inventing or inflating anything, and checks every claim "
    "before delivery. Use whenever someone wants to tailor, rewrite, fix or check "
    "a resume or CV for a job, PhD, postdoc or faculty application, or make it "
    "ATS-friendly, and for the cover letter, length-limited motivation letter or "
    "interview prep that follow (رزومه, سی‌وی, نامه پوششی, انگیزه‌نامه)."
)
SKILL_LICENSE = "CC-BY-NC-ND-4.0"

# (module key, when to read it), in the order a session meets them.
SKILL_REFERENCES = [
    ("06",  "Phase 1 starts, right after the language question"),
    ("01",  "the user picks Full Rewrite Journey or Quick Rewrite"),
    ("01a", "the application is academic (PhD, postdoc, research, faculty)"),
    ("08",  "the user picks Quick Fix Mode"),
    ("02",  "before writing any resume text"),
    ("03",  "before writing bullets"),
    ("04A", "the resume is in English (language menu options 1 and 2)"),
    ("04B", "the resume is in Persian (options 3 and 4); for option 2, also its humility calibration section"),
    ("05",  "before the Pre-Generation Audit"),
    ("07",  "Phase 3 for an industry resume"),
    ("07a", "Phase 3 for an academic CV"),
    ("09",  "at delivery (Module 07 uses its offer wording), or when the user asks for a letter or interview prep"),
    ("10",  "the user pastes a Background Profile or wants to save one"),
]

SKILL_ASSETS = [
    "resume_english_ats.docx",
    "resume_english_ats_skills-categorized.docx",
    "resume_persian_rtl.docx",
    "resume_persian_rtl_skills-categorized.docx",
]

SKILL_NOTES = """# Tailored Resume

This skill is the Tailored Resume system packaged in the open Agent Skills format, so any AI tool that loads skills can use it. It carries the same rules as the project's paste-in prompts and is built from the same source modules. The orchestrator below runs the session; every other module is a file in `references/`, read only when its step comes up.

## Reference files: read each one at the step that needs it

| Module | File | Read it when |
|---|---|---|
{table}

## Notes that apply only to this skill

- **Everything is here.** Every path is available in this skill: Full Rewrite Journey, Quick Rewrite, Quick Fix Mode and the academic CV path. Where a module says "this prompt" may lack a module, or points the user to another prompt file (`master-prompt-*.md`), ignore that and switch paths directly. "This prompt" in the modules means this skill.
- **No fresh chat needed.** The modules' advice to paste the prompt into a fresh chat is for the paste-in prompts, not for this skill.
- **If the first message already holds the task** (a posting, a resume or a request), still ask the language question first, then use what the user already sent instead of asking for it again.
- **Repository leftovers.** Where a module mentions the project's `templates/` folder, the same templates are in `assets/`.
- **Word templates** are in `assets/`: {assets}. If you can create files here and the user wants a Word file, fill a copy of the matching template with the approved resume; otherwise deliver Markdown as the output module describes.
- **Language.** The modules are written in English with Persian message texts; talk to the user in the conversation language they choose.

---

"""


def module_title(key: str) -> str:
    """The module's own heading, e.g. 'Module 06 - Intake & Keyword Extraction'."""
    for line in read_module(key).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return FULL[key]


def contents_list(body: str) -> str:
    """A contents list of the module's level-2 headings, skipping code fences."""
    heads, fenced = [], False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced and line.startswith("## "):
            heads.append(line[3:].strip())
    if not heads:
        return ""
    return "**Contents**\n" + "\n".join(f"- {h}" for h in heads) + "\n\n---\n\n"


def skill_text_files() -> dict:
    """Every text file of the skill folder, keyed by path inside the folder."""
    # Portability (Agent Skills spec): lowercase name with single hyphens, at most 64
    # characters, equal to the folder name; only standard frontmatter fields.
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", SKILL_NAME) or len(SKILL_NAME) > 64 or SKILL_DIR.name != SKILL_NAME:
        raise SystemExit(f"SKILL_NAME '{SKILL_NAME}' breaks the Agent Skills name rules or differs from its folder.")
    if len(SKILL_DESCRIPTION) > 1024:
        raise SystemExit(f"SKILL_DESCRIPTION is {len(SKILL_DESCRIPTION)} characters; the limit is 1,024.")
    if ": " in SKILL_DESCRIPTION or " #" in SKILL_DESCRIPTION:
        raise SystemExit("SKILL_DESCRIPTION contains ': ' or ' #', which would break the YAML frontmatter.")
    files = {}
    rows = []
    for key, when in SKILL_REFERENCES:
        rel = f"references/{FULL[key]}"
        rows.append(f"| {module_title(key)} | `{rel}` | {when} |")
        body = read_module(key)
        note = (f"> Reference file of the Tailored Resume skill, generated from "
                f"`modules/{FULL[key]}` by build.py. Edit the module, not this file.\n\n")
        toc = contents_list(body) if body.count("\n") > 100 else ""
        files[rel] = sweep_dashes(note + toc + body) + "\n"
    assets = ", ".join(f"`assets/{a}`" for a in SKILL_ASSETS)
    notes = SKILL_NOTES.format(table="\n".join(rows), assets=assets)
    front = (f"---\nname: {SKILL_NAME}\ndescription: {SKILL_DESCRIPTION}\n"
             f"license: {SKILL_LICENSE}\n---\n\n"
             "<!-- Generated by build.py from modules/. Edit the modules, never this file. -->\n\n")
    files["SKILL.md"] = sweep_dashes(front + notes + read_module("00")) + "\n"
    return files


def build_skill(check_only: bool = False) -> int:
    """Build (or check) the skill folder. Returns count of files that differ."""
    differ = 0
    expected = set()
    for rel, content in skill_text_files().items():
        path = SKILL_DIR / rel
        expected.add(path)
        if not check_only:
            path.parent.mkdir(parents=True, exist_ok=True)
        differ += _emit(path, content, check_only)
    for name in SKILL_ASSETS:
        src, dst = TEMPLATES / name, SKILL_DIR / "assets" / name
        expected.add(dst)
        data = src.read_bytes()
        if dst.exists() and dst.read_bytes() == data:
            print(f"  ok    assets/{name}")
            continue
        differ += 1
        if check_only:
            print(f"  STALE assets/{name}  (run build.py to regenerate)")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
            print(f"  built assets/{name}")
    if SKILL_DIR.exists():
        for path in sorted(p for p in SKILL_DIR.rglob("*") if p.is_file()):
            if path not in expected:
                differ += 1
                rel = path.relative_to(SKILL_DIR).as_posix()
                if check_only:
                    print(f"  STALE {rel}  (extra file; run build.py to remove)")
                else:
                    path.unlink()
                    print(f"  removed {rel}  (not part of the skill)")
    return differ


def release_notes(tag: str) -> int:
    """Print the CHANGELOG section for a version tag; fail if there is none.

    Guards the release workflow: a tag like v5.1.0 needs a "## [5.1.0]" section.
    """
    version = tag[1:] if tag.startswith("v") else tag
    lines = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").splitlines()
    head = re.compile(r"^## \[" + re.escape(version) + r"\]")
    start = next((i for i, line in enumerate(lines) if head.match(line)), None)
    if start is None:
        print(f"CHANGELOG.md has no section for {version}. Rename '## [Unreleased]' to "
              f"'## [{version}] - YYYY-MM-DD', commit, then tag again.", file=sys.stderr)
        return 1
    body = []
    for line in lines[start + 1:]:
        if line.startswith("## ["):
            break
        body.append(line)
    while body and body[-1].strip() in ("", "---"):
        body.pop()
    while body and not body[0].strip():
        body.pop(0)
    if not body:
        print(f"CHANGELOG.md section {version} is empty.", file=sys.stderr)
        return 1
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(body))
    print("\n---\n\n**Tools that load skills (Claude, ChatGPT, Gemini, Copilot and others):** "
          "download `tailored-resume.zip` below (steps in the README; only Claude has been tested). "
          "**Every other AI tool:** use the paste-in prompts in `prompts/`.")
    return 0


def zip_skill() -> Path:
    """Package the skill folder for upload: the folder sits at the zip's root.

    Hidden files are never packed (some tools, such as the Gemini app, refuse them).
    """
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{SKILL_NAME}.zip"
    files = sorted(p for p in SKILL_DIR.rglob("*")
                   if p.is_file() and not any(part.startswith(".") for part in p.relative_to(SKILL_DIR).parts))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            zf.write(path, f"{SKILL_NAME}/{path.relative_to(SKILL_DIR).as_posix()}")
    return out


def strip_frontmatter(text: str) -> str:
    """Remove a leading YAML frontmatter block."""
    return re.sub(r"^---\n.*?\n---\n\n?", "", text, count=1, flags=re.DOTALL).strip()


def read_module(key: str, compressed: bool = False) -> str:
    """Read a module body, optionally the compressed variant."""
    fname = FULL[key]
    if compressed:
        cpath = COMPRESSED_DIR / fname
        if cpath.exists():
            return strip_frontmatter(cpath.read_text(encoding="utf-8"))
        # Fall back to full module if no compressed variant exists yet.
    return strip_frontmatter((MODULES / fname).read_text(encoding="utf-8"))


def extract_header(path: Path, title: str) -> str:
    """Get the intro/header block from an existing prompt, or generate one."""
    if path.exists():
        text = path.read_text(encoding="utf-8")
        m = re.search(r"^(.*?# BEGIN PROMPT\n)", text, re.DOTALL)
        if m:
            return m.group(1)
    return f"# {title}\n\n# BEGIN PROMPT\n"


def sweep_dashes(text: str) -> str:
    """Enforce the no-em-dash / no-en-dash rule. Headings get a hyphen,
    body separators get a comma."""
    out = []
    for line in text.split("\n"):
        if line.lstrip().startswith("#"):
            out.append(line.replace("\u2014", "-").replace("\u2013", "-"))
        else:
            out.append(line.replace("\u2013", "-")
                            .replace(" \u2014 ", ", ")
                            .replace("\u2014", ", "))
    return "\n".join(out)


def build_one(path: Path, module_keys: list, compressed: bool) -> str:
    """Assemble a single prompt from its module recipe."""
    title = path.name.replace(".md", "").replace("-", " ").title()
    header = extract_header(path, title)
    bodies = [read_module(k, compressed=compressed) for k in module_keys]
    full = header + SEP + SEP.join(bodies) + SEP + "# END PROMPT\n"
    full = sweep_dashes(full)
    return full


def build_all(check_only: bool = False) -> int:
    """Build (or check) every prompt. Returns count of files that differ."""
    differ = 0
    compressed_dir = PROMPTS / "compressed"
    if not check_only:
        compressed_dir.mkdir(exist_ok=True)
    for filename, keys in RECIPES.items():
        # Full version, written flat in prompts/
        fpath = PROMPTS / filename
        built = build_one(fpath, keys, compressed=False)
        differ += _emit(fpath, built, check_only)
        # Compressed twin, written to prompts/compressed/
        if filename in COMPRESS_TARGETS:
            cname = filename.replace(".md", "-compressed.md")
            cpath = compressed_dir / cname
            cbuilt = build_one(cpath, keys, compressed=True)
            differ += _emit(cpath, cbuilt, check_only)
    return differ


def _emit(path: Path, content: str, check_only: bool) -> int:
    """Write content, or in check mode report whether it differs. Returns 1 if differs."""
    existing = path.read_text(encoding="utf-8") if path.exists() else None
    if existing == content:
        print(f"  ok    {path.name}")
        return 0
    if check_only:
        print(f"  STALE {path.name}  (run build.py to regenerate)")
        return 1
    path.write_text(content, encoding="utf-8")
    lines = content.count("\n")
    print(f"  built {path.name}  ({lines} lines)")
    return 1


def main():
    args = sys.argv[1:]
    if "--release-notes" in args:
        i = args.index("--release-notes")
        if i + 1 >= len(args):
            print("Usage: python build.py --release-notes v5.1.0", file=sys.stderr)
            return 1
        return release_notes(args[i + 1])
    if "--list" in args:
        print("Build recipes:")
        for fn, keys in RECIPES.items():
            print(f"  {fn}: {' '.join(keys)}")
            if fn in COMPRESS_TARGETS:
                cname = fn.replace('.md', '-compressed.md')
                print(f"  compressed/{cname}: {' '.join(keys)}  [compressed modules]")
        refs = " ".join(k for k, _ in SKILL_REFERENCES)
        print(f"  skills/{SKILL_NAME}/: SKILL.md = 00; references = {refs}; "
              f"assets = {len(SKILL_ASSETS)} Word templates")
        return 0
    check = "--check" in args
    print("Checking prompts..." if check else "Building prompts from modules...")
    differ = build_all(check_only=check)
    print(f"\nChecking skill {SKILL_NAME}..." if check else f"\nBuilding skill {SKILL_NAME}...")
    differ += build_skill(check_only=check)
    if check:
        if differ:
            print(f"\n{differ} file(s) are stale. Run: python build.py")
            return 1
        print("\nAll prompts and the skill are up to date.")
        return 0
    print(f"\nDone. {differ} file(s) written or removed.")
    if "--zip" in args:
        out = zip_skill()
        print(f"Packaged {out.relative_to(ROOT).as_posix()} ({out.stat().st_size // 1024} KB) for upload.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
