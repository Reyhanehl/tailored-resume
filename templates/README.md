# Templates

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

This folder contains pre-formatted resume templates you can use as a starting point.

Every template shares the same structure: name-first centered header (name, then the posting's target-role title as a lighter subtitle, then contact), Summary (with the optional known-for sentence and the closing direction sentence), skills right after the Summary, Experience entries with a 1 to 3 line role intro and bold-labeled bullets, Education, Additional Information. All are single-column and ATS-safe.

The only difference between the two variants of each language is the **skills format**:

- **Format A (default):** two flat sections, "Professional Skills" (methods and competencies) then "Technical Skills" (tools and software).
- **Format B (categorized):** one skills section of categorized lines, each opening with a short bold category label drawn from the posting's own domains (Strategy:, Creative:, Analytics:, Platforms:). Still single-column plain lines, never a multi-column grid or checkmark table, those break in ATS parsers.

Whichever format you use, aim for roughly 70% or more of the skills entries to be keywords from the posting, only where genuinely true.

| File | Purpose |
|---|---|
| `resume_english_ats.docx` | English, skills Format A (Professional + Technical sections). Calibri, no photo. |
| `resume_english_ats_skills-categorized.docx` | English, skills Format B (categorized bold-label lines). Otherwise identical. |
| `resume_persian_rtl.docx` | Persian RTL, skills Format A. Optional photo, Tahoma, full RTL settings. |
| `resume_persian_rtl_skills-categorized.docx` | Persian RTL, skills Format B. Otherwise identical. |
| `build_english_template.py` | Generator for both English variants. Never hand-edit the `.docx`; edit this script and rerun it. |
| `build_persian_template.py` | Generator for both Persian variants. Never hand-edit the `.docx`; edit this script and rerun it. |

## Regenerating the templates

```
python templates/build_english_template.py templates/resume_english_ats.docx
python templates/build_english_template.py templates/resume_english_ats_skills-categorized.docx --categorized
python templates/build_persian_template.py templates/resume_persian_rtl.docx
python templates/build_persian_template.py templates/resume_persian_rtl_skills-categorized.docx --categorized
```

The English script produces a single-column, ATS-safe layout with standard headings, the name-first header order, and no dashes. The Persian script applies the four mandatory RTL settings (paragraph direction, run-level RTL, complex-script Tahoma, and a U+200F RLM prefix on every line) so mixed Persian/English lines render without breaking, and it also keeps the output free of em-dashes and en-dashes. Both require `python-docx`.

Note: rerunning a generator always produces a byte-different `.docx` (the zip archive embeds timestamps) even when the content is unchanged. To compare two template versions, unzip them and diff the XML inside; don't compare file hashes.

## How to use

Most users don't need a template — the prompt generates clean markdown that pastes into any document. Templates are useful when:

- You want a polished visual layout immediately
- You're submitting a docx directly (not through a structured platform form)
- You're applying to a market that expects a specific format (Iranian recruiters often expect a polished PDF in addition to platform profile)

## Templates needed (contributions welcome)

If you'd like to contribute additional templates:

- English two-column template (for direct-to-recruiter / LinkedIn)
- Region-specific templates for other markets (GCC, Europe, and so on)

Open a PR with the .docx file and a short note in this README about its intended use.

## A note on Persian RTL rendering

Persian text with embedded English terms is technically tricky. The Persian template applies specific RTL settings (paragraph direction + run-level RTL + RLM marks) to render correctly. If you modify the template and the rendering breaks, re-apply the four mandatory RTL settings listed under [Regenerating the templates](#regenerating-the-templates) above; the FAQ's [RTL rendering entry](../docs/faq.md#the-persian-text-rendering-is-broken-in-word) covers the same fix from inside Word.
