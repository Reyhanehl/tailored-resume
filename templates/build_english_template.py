# -*- coding: utf-8 -*-
"""
Build resume_english_ats.docx for Tailored Resume.

A single-column, ATS-safe English resume template:
  - single column, standard headings, no tables/text boxes/columns, contact in
    the body (not the header/footer), so applicant tracking systems parse it
  - standard web-safe font (Calibri), 11pt body, larger headings
  - Edit Y header order: name first (largest, bold, centered), the posting's
    target-role title beneath it (smaller, lighter), then the contact line
  - Edit V section order: Skills directly after the Summary, before Experience
  - no em-dashes or en-dashes anywhere (Edit X): ranges use the word "to"

Usage:  python templates/build_english_template.py templates/resume_english_ats.docx
Requires python-docx.
"""
import sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as ALIGN
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = sys.argv[1]
CATEGORIZED = "--categorized" in sys.argv   # skills Format B: categorized bold-label lines
FONT = "Calibri"
GRAY = RGBColor(0x80, 0x80, 0x80)      # guidance notes: delete before sending
LIGHT = RGBColor(0x55, 0x55, 0x55)     # professional-title subtitle: lighter than name


def _style_run(run, size, bold, color):
    run.font.name = FONT
    run.font.size = Pt(size)
    if bold:
        run.bold = True
    if color is not None:
        run.font.color.rgb = color
    # pin the font for ascii + high-ansi so it renders consistently
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'), FONT)
    rFonts.set(qn('w:hAnsi'), FONT)


def para(doc, text, size=11, bold=False, align=ALIGN.LEFT, color=None,
         space_after=4, space_before=0):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    run = p.add_run(text)
    _style_run(run, size, bold, color)
    return p


def rule(doc):
    """Thin horizontal separator between sections."""
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), 'BBBBBB')
    pbdr.append(bottom); pPr.append(pbdr)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.space_before = Pt(2)


doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Pt(40)
    s.left_margin = s.right_margin = Pt(54)

# ---------- HEADER (centered): Edit Y order ----------
# 1. Full name (largest, bold)
para(doc, "[FULL NAME]", size=26, bold=True, align=ALIGN.CENTER, space_after=1)
# 2. Professional title = the posting's target role, smaller and lighter
para(doc, "[Target Job Title From the Posting, phrased with its role keywords]",
     size=14, bold=True, align=ALIGN.CENTER, color=LIGHT, space_after=2)
# 3. Contact line (in the body, no photo, no home address, no date of birth)
para(doc, "[City, Country]  |  [email]  |  [phone]  |  [linkedin.com/in/your-profile]",
     size=10, align=ALIGN.CENTER, space_after=6)
rule(doc)

# ---------- SUMMARY ----------
para(doc, "PROFESSIONAL SUMMARY", size=14, bold=True, space_before=4)
para(doc, "3 to 6 tight sentences, roughly 60 to 110 words. Tailored to the posting. "
          "Avoid empty buzzwords such as results-driven, hardworking, team player, passionate.",
     size=8, color=GRAY)
para(doc, "[Your job title] with [X] years of experience in [field]. "
          "Proven track record in [specific achievement with a number]. "
          "Skilled in [tool or method 1], [tool or method 2], and [tool or method 3]. "
          "[Optional: one sentence on what you are best known for at work, concrete, not a personality claim.] "
          "[Closing sentence: what you are moving toward next, aligned with the results this posting wants "
          "only where that is genuinely true for you.]",
     size=11)
rule(doc)

# ---------- SKILLS (Edit AE/AF: two formats, both ATS-safe single-column) ----------
if CATEGORIZED:
    # Format B: one SKILLS section, categorized lines with bold category labels
    para(doc, "SKILLS", size=14, bold=True, space_before=4)
    para(doc, "Categories come from the posting's own domains (3 to 6 categories, 2 to 5 entries "
              "each). Entries are 1 to 3 word competencies; aim for about 70 percent or more taken "
              "from the posting's keywords, only where genuinely true. Single column; never a "
              "multi-column grid or checkmark table, those break in ATS parsers.",
         size=8, color=GRAY)
    def cat_line(label, items):
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run(label + ": "); _style_run(r1, 11, True, None)
        r2 = p.add_run(items); _style_run(r2, 11, False, None)
    cat_line("[Category 1, e.g. Strategy]", "[entry], [entry], [entry]")
    cat_line("[Category 2, e.g. Creative]", "[entry], [entry], [entry]")
    cat_line("[Category 3, e.g. Analytics]", "[entry], [entry]")
    cat_line("[Category 4, e.g. Platforms and Tools]", "[tool], [tool], [tool], [tool]")
else:
    # Format A (default): two flat sections
    para(doc, "PROFESSIONAL SKILLS", size=14, bold=True, space_before=4)
    para(doc, "Methods, practices, and competencies you genuinely work with (e.g. campaign strategy, "
              "A/B test design). Never personality adjectives; those stay in the experience bullets. "
              "Aim for about 70 percent or more of all skills entries taken from the posting's "
              "keywords, only where genuinely true.",
         size=8, color=GRAY)
    para(doc, "[Method or practice 1]  |  [Method or practice 2]  |  [Method or practice 3]",
         size=11)
    para(doc, "TECHNICAL SKILLS", size=14, bold=True, space_before=4)
    para(doc, "Tools, software, platforms, and programming languages, specific and concrete. "
              "No decorative bars or star ratings. Group by type if there are many.",
         size=8, color=GRAY)
    para(doc, "[Tool or software 1]  |  [Tool 2]  |  [Tool 3]  |  [Tool 4]",
         size=11)
rule(doc)

# ---------- EXPERIENCE ----------
para(doc, "PROFESSIONAL EXPERIENCE", size=14, bold=True, space_before=4)
para(doc, "[Job Title]", size=11, bold=True, space_after=0)
para(doc, "[Company], [City, Country]   |   [Month Year, e.g. March 2022] to [Present]", size=11, bold=False, space_after=1)
para(doc, "[Role intro, 1 to 3 lines: the mandate and scope of this role, what you were hired "
          "to do or owned, sized with real numbers (team, budget, portfolio). Context here; "
          "achievements go in the bullets.]",
     size=11, space_after=2)
para(doc, "• [Lead-in Label]: [Action verb, what you did, how, and a measurable outcome with a number]",
     size=11, space_after=1)
para(doc, "• [Lead-in Label]: [Second achievement; make the bold label mirror a posting keyword "
          "when the content truthfully supports it]",
     size=11, space_after=1)
para(doc, "• [Lead-in Label]: [Third achievement; vary the labels, never repeat one in the same role]",
     size=11, space_after=6)
para(doc, "[Previous Job Title]", size=11, bold=True, space_after=0)
para(doc, "[Previous Company], [City, Country]   |   [Month Year] to [Month Year]", size=11, bold=False, space_after=1)
para(doc, "[Role intro, 1 to 3 lines, same rules.]", size=11, space_after=2)
para(doc, "• [Lead-in Label]: [Achievement 1]", size=11, space_after=1)
para(doc, "• [Lead-in Label]: [Achievement 2]", size=11)
rule(doc)

# ---------- EDUCATION ----------
para(doc, "EDUCATION", size=14, bold=True, space_before=4)
para(doc, "Keep dates only for in-progress or recent study. If it finished more than about "
          "2 years ago, drop the dates and keep the degree, field, and institution.",
     size=8, color=GRAY)
para(doc, "[Degree and Field], [University], [City, Country]   |   [Year, only if recent]",
     size=11)
rule(doc)

# ---------- ADDITIONAL INFORMATION ----------
para(doc, "ADDITIONAL INFORMATION", size=14, bold=True, space_before=4)
para(doc, "Certifications: [Certificate name], [Issuing body], [Year]", size=11, space_after=1)
para(doc, "Languages: [Language]: [Native / Professional / Working / Conversational]",
     size=11, space_after=1)
para(doc, "Interests (optional, only if distinctive and role-relevant): [Interest]",
     size=11, space_after=8)

# ---------- FOOTER NOTES (gray, delete before sending) ----------
para(doc, "Filename note: save this as FirstName_LastName_Resume.docx or "
          "FirstName_LastName_JobTitle.docx, never CV.docx or Resume.docx. "
          "Before sending, delete every gray guidance note in this file.",
     size=8, color=GRAY)
para(doc, "ATS note: this is a single-column layout with standard headings and no photo, "
          "text boxes, or tables, so applicant tracking systems can read it. Submit as DOCX for "
          "online portals, or PDF for direct-to-recruiter emails.",
     size=8, color=GRAY)

doc.save(OUT)
print("saved:", OUT)
print("paragraphs:", len(doc.paragraphs))
