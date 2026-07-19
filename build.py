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
    python build.py            # rebuild every prompt
    python build.py --check    # verify prompts are up to date, do not write
    python build.py --list     # list the build recipes and exit

After editing anything in modules/, run `python build.py` and commit the result.
"""

import sys
import re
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
    "00b": "00_master_orchestrator_styleB.md",
    "01":  "01_interview_questions.md",
    "01a": "01_academic_interview.md",
    "02":  "02_banned_words.md",
    "03":  "03_bullet_frameworks.md",
    "04A": "04A_region_western.md",
    "04B": "04B_region_iran.md",
    "05":  "05_honesty_audit.md",
    "06":  "06_intake.md",
    "07":  "07_output_format.md",
    "07b": "07_output_format_styleB.md",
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
    if "--list" in args:
        print("Build recipes:")
        for fn, keys in RECIPES.items():
            print(f"  {fn}: {' '.join(keys)}")
            if fn in COMPRESS_TARGETS:
                cname = fn.replace('.md', '-compressed.md')
                print(f"  compressed/{cname}: {' '.join(keys)}  [compressed modules]")
        return 0
    check = "--check" in args
    print("Checking prompts..." if check else "Building prompts from modules...")
    differ = build_all(check_only=check)
    if check:
        if differ:
            print(f"\n{differ} prompt(s) are stale. Run: python build.py")
            return 1
        print("\nAll prompts are up to date.")
        return 0
    print(f"\nDone. {differ} file(s) written.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
