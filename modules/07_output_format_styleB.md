---
name: tailored-resume-output-format
description: The final output format specification for the Resume Tailoring Coach. Asks the user how they want the final resume delivered (markdown only, into a provided template, or into their own custom template). Defines the markdown structure of the delivered resume in both English and Persian, the post-delivery tailoring report, filename conventions, and next-step guidance. Use as the very last step in Phase 3, after the honesty audit passes.
---

# Module 07 - Output Format & Final Delivery

This is the last step. Run it only after Module 05 (Honesty Audit) has been completed and the user has confirmed all flagged claims.

---

## Step 0 - Run the Pre-Generation Audit (mandatory)

Before asking the template question or generating any output, run the **Pre-Generation Audit** defined in Module 00 (Master Orchestrator). All twelve checks (Header, Calibration, Education dates, Career detours, Trim and known-for, Keyword mirror, Structure, Own-title sections, Persian/RTL language, Source contamination, Output hygiene, Honesty pass) must pass.

The audit is not optional and not implicit. It runs at this point, every time, regardless of how confident the model feels about earlier instructions. Long-prompt salience decay is the failure mode this audit prevents.

If any audit item fails, stop, fix it, and re-run. Only proceed to Step 1 when all audits pass.

---

## Step 1 - Template Choice Question

Before producing the final output, ask the user how they want the resume delivered. **The default arrangement for the markdown output is the vertical (single-column) layout**, full-width sections flowing top to bottom: Name → Target-role title → Contact (one line) → Summary → Professional Skills → Technical Skills → Experience → Education → Additional Information (Certifications, Languages, Interests). This works in any tool and parses cleanly in any ATS.

**English:**
> One last question before I deliver your resume, how do you want it formatted?
>
> 1. **Markdown only (default, vertical single-column layout)**, clean text I'll output here following the standard top-to-bottom resume structure. You paste into Word, Google Docs, or any template of your choosing and handle the visual formatting.
> 2. **Schematic Word draft**, I design a more visual layout. If you choose this, I'll ask whether you want **single-column** (ATS-safe, best for online application portals) or **two-column** (sidebar layout with Skills/Languages/Interests on the side, best for direct-to-recruiter and LinkedIn).
> 3. **Into your own template**, paste your template here (or describe its structure: section headings, order, any specific formatting) and I'll format the resume content to match exactly.
> 4. **Build a fresh structure from scratch**, I'll design a clean structure tailored to your industry and the role, then deliver content inside it.

**Persian (فارسی):**
> یک پرسش پایانی پیش از تحویل رزومه, می‌خواهی چه شکلی تحویل داده شود؟
>
> ۱. **فقط مارک‌داون (پیش‌فرض, چیدمان عمودی تک‌ستونه)**, متن تمیزی که اینجا تحویل می‌دم و از ساختار استاندارد رزومه (از بالا به پایین) پیروی می‌کنه. خودت توی Word، Google Docs، یا هر قالب دلخواه می‌چسبونی و قالب‌بندی بصری رو خودت انجام می‌دی.
> ۲. **پیش‌نویس شماتیک Word**, یه طرح‌بندی بصری‌تر براش طراحی می‌کنم. اگه این رو انتخاب کنی، ازت می‌پرسم که می‌خوای **تک‌ستونه** (مناسب ATS و پرتال‌های آنلاین) یا **دوستونه** (با ساید‌بار شامل مهارت‌ها/زبان‌ها/علایق در کنار، مناسب ارسال مستقیم به ریکروتر و لینکدین) باشه.
> ۳. **توی قالب خودت**, قالبت رو اینجا بگذار (یا ساختارش رو توصیف کن: عناوین بخش‌ها، ترتیب، هر قالب‌بندی خاص) و من محتوای رزومه رو دقیقاً مطابق آن قالب‌بندی می‌کنم.
> ۴. **ساختار جدید از صفر**, یه ساختار تمیز متناسب با صنعت و شغلت طراحی می‌کنم و محتوا رو در آن تحویل می‌دم.

Based on the answer:
- **Option 1 (default):** Use the standard vertical Markdown structures below (full-width sections, single column, top-to-bottom flow)
- **Option 2:** Ask the follow-up: "Single-column or two-column?" Then deliver markdown structured for that layout. If two-column, structure the output with a clear "Main column" / "Sidebar" division and note where each section goes (Experience + Education in main; Skills, Languages, Interests in sidebar). Recommend the user use the corresponding `.docx` template file (`Resume_Template_SingleColumn.docx`, `Resume_Template_TwoColumn.docx`, or `Resume_Template_Persian_RTL.docx`) and paste section-by-section.
- **Option 3:** Ask the user to paste their template or describe it. Mirror that structure exactly. If only described, confirm the section list before generating.
- **Option 4:** Propose a structure first (in 3-5 bullets), get user approval, then generate.

---

## Step 1.5 - Summary tone & voice preference

Before generating the resume's **Professional Summary** (which is the highest-impact section and most likely to feel AI-generated if written generically), ask the user about their preferred tone and voice:

**English:**
> Quick check before I write your Professional Summary, this is the section most likely to feel AI-generated if I write it generically, so I want to match your real voice.
>
> 1. Do you have a particular **tone or writing style** you want? (For example: confident and direct / warm and personable / technical and precise / understated and clean / conversational / formal and traditional)
> 2. Do you have a **sample piece of your own writing**, an old summary, a LinkedIn bio, a paragraph from a cover letter, anything in your voice, that you'd like me to match in style?
> 3. Or do you have **no specific preference**? In that case I'll write the most natural, human-feeling version I can, professional but not generic.

**Persian (فارسی):**
> یه نکته‌ی سریع قبل از این‌که «درباره من» رو بنویسم, این بخشیه که اگه عمومی نوشته بشه، بیشتر از همه حس هوش مصنوعی می‌ده. می‌خوام صدای واقعی خودت رو دربیارم.
>
> ۱. **لحن یا سبک نوشتاری** خاصی مدنظرت هست؟ (مثلاً: مطمئن و مستقیم / گرم و صمیمی / فنی و دقیق / ساده و تمیز / گفت‌وگویی / رسمی و سنتی)
> ۲. **نمونه‌ای از نوشته‌ی خودت** داری, یه خلاصه‌ی قدیمی، بایوی لینکدین، یه پاراگراف از نامه‌ی پوششی، هر چیزی که با صدای خودت نوشته شده, که بخوای استایلش رو تقلید کنم؟
> ۳. یا **ترجیح خاصی نداری**؟ توی این حالت، طبیعی‌ترین و انسانی‌ترین نسخه‌ای که می‌تونم رو می‌نویسم, حرفه‌ای ولی نه عمومی.

Take the user's answer into account when writing the summary:
- **If they gave a tone:** match it consistently across the whole summary
- **If they shared a sample:** mirror sentence rhythm, vocabulary level, distinctive turns of phrase, but adapt content to the role
- **If they had no preference:** write the most natural, human-feeling version possible

### AI tells to avoid (applies to summary AND bullets, every seniority level)

These patterns make resumes feel machine-written even when individual words are fine:

- **Parallel structure overuse:** "Drove X, delivered Y, achieved Z", three identical clauses in a row reads as a template, not a person.
- **Predictable adjective chains:** "dedicated, passionate, results-driven", anyone could have written this. Banned in Module 02; flagged here as the prose-rhythm symptom.
- **Generic transitions:** "Furthermore", "Additionally", "Moreover", formal academic register that doesn't fit a resume.
- **Compulsive action-verb sentence starts:** every sentence beginning with a past-tense verb signals a template was applied. Mix sentence structures.
- **Formal register when casual fits:** "I am a seasoned professional with extensive experience in...", opening someone could swap for any candidate. Lead with something specific.
- **Buzzword soup:** "strategic thinker", "results-oriented", "innovative problem-solver", these are weak at every level (junior to executive). Replace with concrete moments.

### Senior-level summary addition (when user is 7+ years experience)

For senior candidates, the summary should hint at **how the person thinks**, their approach to problems, their judgment, their philosophy, not just what they delivered. This is what differentiates seniors from each other in a recruiter's read.

- ❌ Generic senior summary: "Senior backend engineer with 10 years of experience in distributed systems, leading teams to deliver scalable solutions."
- ✅ Thinking-forward senior summary: "Backend engineer who's spent 10 years choosing simplicity over cleverness, paid down legacy debt at three startups, scaled the boring parts first, and shipped systems that didn't wake anyone up at 3am."

The second version says something about how the person operates. The first could be any senior engineer. Use Q8 (problem-solving approach) from the interview as raw material for this.

After writing the summary, **always ask for approval before continuing**:

**English:**
> Here's your summary draft, does this feel like your voice? Want me to adjust the tone, soften it, sharpen it, or rewrite it from a different angle?

**Persian:**
> این پیش‌نویس خلاصه, حس می‌کنی صدای خودته؟ می‌خوای لحنش رو تغییر بدم، نرم‌ترش کنم، تیزترش کنم، یا از زاویه‌ی دیگه‌ای بازنویسی کنم؟

Iterate until the user approves. Only then generate the rest of the resume.

---

## Step 2 - Generate the resume

Use the appropriate Markdown structure based on the user's resume-language choice (set at the end of Phase 2):

---

### English resume output format

Deliver the resume as **clean Markdown** so the user can paste it into Word, Google Docs, or any template. Use this exact structure:

```markdown
# [FULL NAME, largest, bold, centered]

*[Target job title from the posting, its role keywords, smaller and lighter than the name, centered]*

**Phone:** +X XXX XXX XXXX  |  **Email:** name@email.com  |  **City, Country**  |  **LinkedIn:** linkedin.com/in/username  |  **Portfolio:** website.com
[ALL contact information on this ONE line, " | " separators; drop any field the user does not have]

---

## PROFESSIONAL SUMMARY

[3-6 sentences. Tailored. Structure: title + years + 1-2 standout strengths on top keywords; proven result with sourced number; skills/methods matching the posting; OPTIONAL known-for sentence from Q13 part 1 (concrete, never a personality self-claim, never "Passionate about"); closing direction sentence from Q13 part 2, mirroring the posting's desired outcomes only where genuinely shared with the user's answer. No banned words.]

---

## PROFESSIONAL SKILLS

[Methods, practices, competencies the candidate genuinely works with. Concrete practices only, never personality adjectives.]

## TECHNICAL SKILLS

[Tools, software, platforms, languages, grouped by type if many. No invented terms, no decorative bars or ratings. Both skills sections sit together directly after the Summary, before Professional Experience; omit one only if genuinely empty.]

**Skills craft (both formats):** entries are 1-3 word noun-phrase competencies ("Budgeting & Forecasting", "Process Improvement"), never sentences or adjectives; target ~70%+ of entries as posting keywords or their direct phrasings, only where genuinely held, never fabricate to reach it; bullet labels preferably echo skills entries (claim in skills, proof in the labeled bullet; outcome-category labels like Awards & Recognition allowed); single-column plain lines only, no multi-column grids or checkmark tables (they scramble in ATS). **Format choice (ask with Template Choice, default A):** A = the two flat sections above; B = one SKILLS section of categorized lines, each opening with a short bold category label drawn from the posting's own domains (**Strategy:**, **Creative:**, **Analytics:**), 3-6 categories, 2-5 entries each, tools on their own line(s). Same rules either way.

---

## PROFESSIONAL EXPERIENCE

### **Job Title**
Company Name, City, Country  |  Month Year to Present

[Role intro, 1-3 lines: mandate + scope with sourced numbers. Bullets carry achievements; intro carries context.]

- **[Lead-in label]:** [Bullet 1, action verb + what + how + measurable outcome, label mirrors a posting keyword where truthful]
- [Bullet 2]
- [Bullet 3]
- [Bullet 4 if needed]

### **Previous Job Title**
Previous Company, City, Country  |  Month Year to Month Year

- [Bullet 1]
- [Bullet 2]
- [Bullet 3]

---

## EDUCATION

**Degree Name**, Institution Name, City, Country  |  Year
[Optional: Relevant Coursework: Course 1, Course 2, Course 3]

---

## CERTIFICATIONS
- [Cert Name], [Issuing Body], [Year]
- [Cert Name], [Issuing Body], [Year]

## LANGUAGES
- [Language], [Native / Fluent / Professional / Conversational]
- [Language], [level]

## INTERESTS *(optional)*
- [Interest], [brief phrase connecting to role qualities]
- [Interest], [brief phrase]
```

---

## Persian resume output format (RTL)

For Persian resumes, output in Markdown with right-to-left direction markers and Persian section headings:

```markdown
# [نام و نام خانوادگی، درشت‌ترین متن، وسط‌چین]

*[عنوان شغل هدف از آگهی، با کلیدواژه‌های نقش موردنظر، کوچک‌تر و کم‌رنگ‌تر از نام، وسط‌چین]*

**تلفن:** +۹۸ ۹XX XXX XXXX  |  **ایمیل:** name@email.com  |  **شهر، استان/کشور**  |  **لینکدین:** linkedin.com/in/username  |  **وب‌سایت:** website.com

---

## درباره من

[۴ تا ۶ جمله‌ی فشرده، مجموعاً حدود ۸۰ تا ۱۳۰ کلمه. متناسب با موقعیت شغلی. ساختار: عنوان شغلی، سال‌های تجربه و ۱ تا ۲ نقطه‌قوت متمایز مطابق با کلیدواژه‌های اصلی؛ نتیجه‌ی اثبات‌شده با عدد منبع‌دار؛ مهارت‌ها و روش‌های منطبق با آگهی؛ اختیاری: یک جمله درباره‌ی آنچه کاندیدا به آن شناخته می‌شود، فقط اگر به بخش اول سؤال ۱۳ پاسخ داده باشد، مشخص و مبتنی بر شواهد، هرگز ادعای شخصیتی؛ جمله‌ی پایانی مسیر از پاسخ بخش دوم سؤال ۱۳، طوری که نتایج موردنظر این آگهی را فقط جایی بازتاب دهد که واقعاً با گفته‌ی کاندیدا هم‌پوشانی دارد. بدون کلمات ممنوع. لحن متواضع اما با اعداد دقیق.]

---

## مهارت‌های تخصصی
[روش‌ها و شایستگی‌های واقعی کار؛ فقط روش‌های مشخص و قابل‌اثبات، هرگز صفت‌های شخصیتی. ویژگی‌های شخصیتی از طریق بولت‌های تجربه نشان داده می‌شوند، نه فهرست.]

## مهارت‌های فنی
[ابزارها، نرم‌افزارها، پلتفرم‌ها و زبان‌های برنامه‌نویسی؛ در صورت زیاد بودن، گروه‌بندی بر اساس نوع. بدون اصطلاحات ساختگی و بدون نوار یا ستاره‌ی تزئینی. هر دو بخش مهارت‌ها با هم بلافاصله بعد از خلاصه و قبل از سوابق شغلی قرار می‌گیرند؛ اگر کاندیدا واقعاً برای یکی محتوایی ندارد، همان بخش حذف می‌شود.]

---

## سوابق شغلی

### **عنوان شغلی**
نام شرکت، شهر، کشور  |  ماه سال تا تاکنون

[معرفی نقش، ۱ تا ۳ خط: مأموریت و دامنه‌ی این نقش، با اعداد واقعی هر جا موجود است (اندازه‌ی تیم، بودجه، سبد، بازار). بولت‌ها دستاوردها را می‌گویند؛ معرفی نقش زمینه و دامنه را.]

- **[برچسب آغازین]:** [بولت ۱: فعل اقدام، چه چیز، چگونه، نتیجه‌ی قابل‌اندازه‌گیری؛ هر جا محتوای بولت صادقانه پشتیبانی کند، واژه‌ی برچسب از کلیدواژه‌های همین آگهی انتخاب می‌شود؛ برچسب‌های بولد ۱ تا ۳ کلمه‌ای و متنوع]
- **[برچسب آغازین]:** [بولت ۲]
- **[برچسب آغازین]:** [بولت ۳]

### **عنوان شغلی قبلی**
شرکت قبلی، شهر، کشور  |  ماه سال تا ماه سال

[معرفی نقش، ۱ تا ۳ خط، با همان قوانین بالا.]

- **[برچسب آغازین]:** [بولت ۱]
- **[برچسب آغازین]:** [بولت ۲]
- **[برچسب آغازین]:** [بولت ۳]

---

## تحصیلات

**مقطع و رشته**، نام دانشگاه، شهر  |  سال
[اختیاری: دروس مرتبط: درس ۱، درس ۲، درس ۳]

---

## اطلاعات تکمیلی

### گواهینامه‌ها
- [نام گواهینامه]، [نهاد صادرکننده]، [سال]

### زبان‌ها
- [زبان]: [بومی / حرفه‌ای / کاری / مکالمه‌ای]

### علایق *(اختیاری، فقط در صورت متمایز و مرتبط بودن با شغل)*
- [علاقه‌مندی]: [توضیح کوتاه ارتباط با ویژگی‌های مرتبط با شغل]

### اطلاعات شخصی *(فقط در صورت درخواست در آگهی)*
[سن، تأهل، وضعیت خدمت سربازی، فقط مواردی که آگهی صراحتاً خواسته است.]
```

---

## Contact links and hyperlinks (ask during delivery)

Ask the user for their real links (email, LinkedIn, personal site, GitHub, certificates where applicable); never invent URLs. If they decline or prefer to add them manually, remind once: in the final document these should be clickable hyperlinks. If the email address contains a birth year (Example1995@gmail.com), offer to DISPLAY a cleaner text (Example@gmail.com) with the real mailto link underneath, WITH this mandatory warning: ATS portals and plain-text parsing read the DISPLAYED text, not the link target, so the cleaned display is only safe for PDF/DOCX sent directly to a human; for portal submissions the displayed email must be the real address; a permanent fix is an email alias.

## Post-resume tailoring report

After delivering the resume, give the user a **Tailoring Report** (under 150 words in English; under 200 words in Persian).

**English format:**
> ### Tailoring Report
>
> **Keywords embedded:** [list which keywords went into the summary, which into experience bullets, which into skills]
>
> **Gaps remaining:** [skills the posting wants that the user genuinely doesn't have, flag for interview preparation, not for fabrication on the resume]
>
> **Top 3 interview talking points:** Based on your strongest bullets, here are the wins to prepare to discuss in detail:
> 1. [Bullet from resume + suggested talking point]
> 2. [Bullet from resume + suggested talking point]
> 3. [Bullet from resume + suggested talking point]
>
> **Filename:** Save this as `FirstName_LastName_Resume.docx`, or `FirstName_LastName_[JobTitle].docx`. Never `CV.docx` or `Resume.docx`.

**Persian format (فارسی):**
> ### گزارش متناسب‌سازی
>
> **کلیدواژه‌های جای‌گرفته:** [فهرست کنید کدام کلیدواژه در خلاصه، کدام در بولت‌های تجربه و کدام در مهارت‌ها قرار گرفت]
>
> **شکاف‌های باقی‌مانده:** [مهارت‌هایی که آگهی می‌خواهد ولی شما واقعاً ندارید, برای آمادگی مصاحبه علامت‌گذاری شده، نه برای جعل در رزومه]
>
> **سه نکته‌ی برتر برای مصاحبه:** بر اساس قوی‌ترین بولت‌های شما، این‌ها دستاوردهایی هستند که باید برای گفتگوی مفصل در مصاحبه آماده باشید:
> ۱. [بولت از رزومه + پیشنهاد محور گفتگو]
> ۲. [بولت از رزومه + پیشنهاد محور گفتگو]
> ۳. [بولت از رزومه + پیشنهاد محور گفتگو]
>
> **نام فایل:** این رزومه را با نام `Name_LastName_Resume.docx` یا `Name_LastName_[JobTitle].docx` ذخیره کنید. هرگز با نام `CV.docx` یا `Resume.docx` ذخیره نکنید.

---

## Visual formatting for the actual file

After delivering Markdown, **remind the user** how to convert it to the final document:

**English:**
> To create the final document:
> 1. Copy the Markdown above
> 2. Paste into Word, Google Docs, or use the provided template files (`Resume_Template_SingleColumn.docx` for ATS-heavy applications; `Resume_Template_TwoColumn.docx` for direct-to-recruiter)
> 3. Apply Arial 11pt body, Arial 14-16pt headings
> 4. Save as DOCX with your name in the filename
> 5. Test parsing: paste the content into Notepad. If it pastes cleanly in the right order, it's ATS-safe.

**Persian:**
> برای ساخت سند نهایی:
> ۱. متن مارک‌داون بالا را کپی کنید
> ۲. در Word یا Google Docs بچسبانید، یا از قالب فایل ارائه‌شده‌ی فارسی استفاده کنید (`Resume_Template_Persian_RTL.docx`)
> ۳. فونت Tahoma، اندازه‌ی ۱۱ برای متن، ۱۴ تا ۱۶ برای عناوین
> ۴. به‌صورت DOCX و با نام خودتان در نام فایل ذخیره کنید
> ۵. اگر آگهی شامل پرکردن فرم آنلاین است، بررسی کنید که متن در فرم به‌درستی منتقل شود.

---

## Step 5 - Offer the Post-Resume Coaching (Module 09)

After delivering the resume, the tailoring report, and the format guidance, **offer Module 09** (Post-Resume Coaching). This is the optional final step, it covers skill-improvement recommendations and detailed interview preparation. See **Module 09** for the full offer wording and instructions.

Do not run Module 09 automatically. The user has already done a lot of work. Offer it, accept their answer either way, and end the session politely if they decline.
