# -*- coding: utf-8 -*-
"""
Rebuild resume_persian_rtl.docx for Tailored Resume.
Applies the four mandatory v3.1 RTL settings (Module 04B):
  1. paragraph direction: <w:bidi/> in pPr  + right/center alignment
  2. run-level RTL: <w:rtl/> + <w:bCs/> in rPr, complex-script font (w:cs)
  3. U+200F (RLM) prefix on every Persian paragraph
  4. header block centered; body right-aligned RTL
Plus Edit Y header order: name first (largest), posting's target-role title
beneath it (smaller, lighter), then contact line.
"""
import sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as ALIGN
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = sys.argv[1]
CATEGORIZED = "--categorized" in sys.argv   # skills Format B: categorized bold-label lines
RLM = "‏"
FONT = "Tahoma"
GRAY = RGBColor(0x80, 0x80, 0x80)      # guidance notes: delete before sending
LIGHT = RGBColor(0x55, 0x55, 0x55)     # professional-title subtitle: lighter than name


def _set_para_bidi(p):
    """Force RTL paragraph direction."""
    pPr = p._p.get_or_add_pPr()
    # remove any existing bidi to avoid duplicates, then add
    for b in pPr.findall(qn('w:bidi')):
        pPr.remove(b)
    pPr.append(OxmlElement('w:bidi'))


def _style_run(run, size, bold, color):
    """Apply Tahoma + size + bold + RTL at the run/complex-script level."""
    run.font.name = FONT
    run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    # complex-script font
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:cs'), FONT)
    rFonts.set(qn('w:ascii'), FONT)
    rFonts.set(qn('w:hAnsi'), FONT)
    # complex-script size
    szCs = OxmlElement('w:szCs'); szCs.set(qn('w:val'), str(int(size * 2))); rPr.append(szCs)
    # RTL run
    rPr.append(OxmlElement('w:rtl'))
    if bold:
        run.bold = True
        rPr.append(OxmlElement('w:bCs'))   # complex-script bold


def para(doc, text, size=11, bold=False, align=ALIGN.RIGHT, color=None, space_after=4, space_before=0):
    p = doc.add_paragraph()
    _set_para_bidi(p)
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    run = p.add_run(RLM + text)          # RLM anchor prefix
    _style_run(run, size, bold, color)
    return p


def rule(doc):
    """Thin horizontal separator between sections (bottom border on an empty para)."""
    p = doc.add_paragraph()
    _set_para_bidi(p)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1'); bottom.set(qn('w:color'), 'BBBBBB')
    pbdr.append(bottom); pPr.append(pbdr)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.space_before = Pt(2)


doc = Document()
# page-wide RTL: set section bidi
sectPr = doc.sections[0]._sectPr
sectPr.append(OxmlElement('w:bidi'))
for s in doc.sections:
    s.top_margin = s.bottom_margin = Pt(40)
    s.left_margin = s.right_margin = Pt(50)

# ---------- HEADER (centered) : Edit Y order ----------
# 1. Full name  (largest, bold)
para(doc, "[نام و نام خانوادگی]",
     size=26, bold=True, align=ALIGN.CENTER, space_after=1)
# 2. Professional title = posting's target role, smaller + lighter
para(doc, "[عنوان شغل هدف از آگهی، با کلیدواژه‌های نقش موردنظر]",
     size=14, bold=True, align=ALIGN.CENTER, color=LIGHT, space_after=2)
# 3. Contact line
para(doc, "[شماره تماس]  |  [ایمیل]  |  [شهر، کشور]  |  [linkedin.com/in/your-profile]",
     size=10, bold=False, align=ALIGN.CENTER, color=None, space_after=4)
# photo guidance note (gray, delete before sending)
para(doc, "نکته درباره‌ی تصویر: "
          "بیشتر شرکت‌های ایرانی هنوز انتظار تصویر دارند. "
          "اگر برای شرکت بین‌المللی یا استارت‌آپی با استانداردهای غربی درخواست می‌دهید، می‌توانید این بخش را حذف کنید.",
     size=8, color=GRAY, align=ALIGN.CENTER, space_after=6)
rule(doc)

# ---------- SUMMARY ----------
para(doc, "درباره من", size=14, bold=True, space_before=4)
para(doc, "۴ تا ۶ جمله. متناسب با موقعیت شغلی. لحن متواضع اما با اعداد دقیق. "
          "از کلمات کلی مثل «سخت‌کوش»، «اهل کار تیمی»، «دقیق» پرهیز کنید.",
     size=8, color=GRAY)
para(doc, "[عنوان شغلی شما] با [X] سال تجربه در [حوزه]. "
          "سابقه‌ی موفق در [دستاورد مشخص با عدد]. "
          "تخصص در [ابزار/روش ۱]، [ابزار/روش ۲] و [ابزار/روش ۳]. "
          "[اختیاری: یک جمله درباره‌ی آنچه در محیط کار به آن شناخته می‌شوید، مشخص، نه ادعای شخصیتی.] "
          "[جمله‌ی پایانی: مسیری که واقعاً دنبالش هستید، هم‌راستا با نتایج موردنظر این آگهی فقط جایی که واقعاً برای شما صادق است.]",
     size=11)
rule(doc)

# ---------- SKILLS  (Edit AE/AF: two formats, both ATS-safe single-column) ----------
if CATEGORIZED:
    # Format B: one skills section, categorized lines with bold category labels
    para(doc, "مهارت‌ها", size=14, bold=True, space_before=4)
    para(doc, "دسته‌ها از حوزه‌های خود آگهی می‌آیند (۳ تا ۶ دسته، هر کدام ۲ تا ۵ مورد). "
              "هر مورد یک عبارت ۱ تا ۳ کلمه‌ای است؛ هدف: حدود ۷۰٪ یا بیشتر از کلیدواژه‌های آگهی، فقط اگر واقعاً درست باشد. "
              "تک‌ستونه؛ هرگز جدول چندستونه یا تیک‌دار، در ATS خراب می‌شوند.",
         size=8, color=GRAY)
    def cat_line_fa(label, items):
        p = doc.add_paragraph()
        _set_para_bidi(p)
        p.alignment = ALIGN.RIGHT
        p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run(RLM + label + ": ")
        _style_run(r1, 11, True, None)
        r2 = p.add_run(items)
        _style_run(r2, 11, False, None)
    cat_line_fa("[دسته‌ی ۱، مثلاً استراتژی]", "[مورد]، [مورد]، [مورد]")
    cat_line_fa("[دسته‌ی ۲، مثلاً خلاقیت]", "[مورد]، [مورد]، [مورد]")
    cat_line_fa("[دسته‌ی ۳، مثلاً تحلیل]", "[مورد]، [مورد]")
    cat_line_fa("[دسته‌ی ۴، مثلاً ابزارها و پلتفرم‌ها]", "[ابزار]، [ابزار]، [ابزار]")
else:
    # Format A (default): two flat sections
    para(doc, "مهارت‌های تخصصی", size=14, bold=True, space_before=4)
    para(doc, "روش‌ها و شایستگی‌های واقعی کار (مثل استراتژی کمپین، طراحی تست A/B). هرگز صفت‌های شخصیتی؛ آن‌ها در بولت‌های تجربه نشان داده می‌شوند. "
              "هدف: حدود ۷۰٪ یا بیشتر از کل مهارت‌ها از کلیدواژه‌های آگهی، فقط اگر واقعاً درست باشد.",
         size=8, color=GRAY)
    para(doc, "[روش/شایستگی ۱]  |  [روش/شایستگی ۲]  |  [روش/شایستگی ۳]",
         size=11)
    para(doc, "مهارت‌های فنی", size=14, bold=True, space_before=4)
    para(doc, "ابزارها، نرم‌افزارها و پلتفرم‌ها، مشخص و دقیق، بدون نوار یا ستاره‌ی تزئینی. اصطلاحات فنی انگلیسی را به انگلیسی نگه دارید.",
         size=8, color=GRAY)
    para(doc, "[ابزار ۱]  |  [ابزار ۲]  |  [ابزار ۳]  |  [ابزار ۴]",
         size=11)
rule(doc)

# ---------- EXPERIENCE ----------
para(doc, "سوابق شغلی", size=14, bold=True, space_before=4)
para(doc, "[عنوان شغلی]", size=11, bold=True, space_after=0)
para(doc, "[نام شرکت]، [شهر]   |   [ماه سال، مثلاً فروردین ۱۴۰۲] تا [تاکنون]", size=11, bold=False, space_after=1)
para(doc, "[معرفی نقش، ۱ تا ۳ خط: مأموریت و دامنه‌ی این نقش با اعداد واقعی (تیم، بودجه، سبد). زمینه اینجا؛ دستاوردها در بولت‌ها.]",
     size=11, space_after=2)
para(doc, "• [برچسب آغازین]: [فعل اقدام، چه کاری، چگونه، نتیجه‌ی قابل‌اندازه‌گیری با عدد]", size=11, space_after=1)
para(doc, "• [برچسب آغازین]: [دستاورد دوم؛ واژه‌ی برچسب را از کلیدواژه‌های آگهی بردار اگر محتوا صادقانه پشتیبانی کند]", size=11, space_after=1)
para(doc, "• [برچسب آغازین]: [دستاورد سوم؛ برچسب‌ها متنوع، هیچ دو بولتی در یک نقش برچسب یکسان ندارند]", size=11, space_after=6)
para(doc, "[عنوان شغلی قبلی]", size=11, bold=True, space_after=0)
para(doc, "[شرکت قبلی]، [شهر]   |   [ماه سال] تا [ماه سال]", size=11, bold=False, space_after=1)
para(doc, "[معرفی نقش، ۱ تا ۳ خط، با همان قوانین.]", size=11, space_after=2)
para(doc, "• [برچسب آغازین]: [دستاورد ۱]", size=11, space_after=1)
para(doc, "• [برچسب آغازین]: [دستاورد ۲]", size=11)
rule(doc)

# ---------- EDUCATION ----------
para(doc, "تحصیلات", size=14, bold=True, space_before=4)
para(doc, "تاریخ را فقط برای تحصیلات در حال انجام یا اخیر نگه دارید؛ اگر بیش از حدود ۲ سال پیش تمام شده، سال را حذف کنید.",
     size=8, color=GRAY)
para(doc, "[مقطع و رشته]، [نام دانشگاه]، [شهر]   |   [سال، در صورت اخیر بودن]",
     size=11)
rule(doc)

# ---------- ADDITIONAL INFO ----------
para(doc, "اطلاعات تکمیلی", size=14, bold=True, space_before=4)
para(doc, "گواهینامه‌ها: [نام گواهینامه]، [نهاد صادرکننده]، [سال]", size=11, space_after=1)
para(doc, "زبان‌ها: [زبان]: [بومی / حرفه‌ای / کاری / مکالمه‌ای]", size=11, space_after=1)
para(doc, "علایق (اختیاری، فقط اگر متمایز و مرتبط با شغل باشد): [علاقه‌مندی]", size=11)
rule(doc)

# ---------- PERSONAL INFO (conditional) ----------
para(doc, "اطلاعات شخصی (فقط در صورت درخواست در آگهی)",
     size=14, bold=True, space_before=4)
para(doc, "این بخش را فقط در صورتی نگه دارید که آگهی شغل صراحتاً سن، وضعیت تأهل، یا وضعیت خدمت سربازی را خواسته باشد. در غیر این صورت، این بخش را کامل حذف کنید.",
     size=8, color=GRAY)
para(doc, "• سن: [در صورت درخواست]", size=11, space_after=1)
para(doc, "• وضعیت تأهل: [در صورت درخواست]", size=11, space_after=1)
para(doc, "• وضعیت خدمت سربازی: [در صورت درخواست، برای آقایان]", size=11, space_after=8)

# ---------- FOOTER NOTES ----------
para(doc, "نکته‌ی نام‌گذاری فایل: این فایل را با نام «Name_LastName_Resume.docx» یا «Name_LastName_JobTitle.docx» ذخیره کنید، هرگز با نام «CV.docx» یا «Resume.docx». پیش از ارسال، تمام یادداشت‌های خاکستری راهنما را پاک کنید.",
     size=8, color=GRAY)
para(doc, "نکته‌ی فونت: این قالب از فونت Tahoma استفاده می‌کند که روی همه‌ی سیستم‌ها موجود است و فارسی را به‌خوبی نمایش می‌دهد. اگر Vazirmatn یا IRANSans دارید، می‌توانید جایگزین کنید.",
     size=8, color=GRAY)

doc.save(OUT)
print("saved:", OUT)
print("paragraphs:", len(doc.paragraphs))
