> Reference file of the Tailored Resume skill, generated from `modules/07_output_format.md` by build.py. Edit the module, not this file.

**Contents**
- Step 0 - Run the Pre-Generation Audit (mandatory)
- Step 1 - Template Choice Question
- Step 1.5 - Summary tone & voice preference
- Step 2 - Generate the resume
- Skills craft rules (apply to every skills format)
- Skills format choice (ask together with the Template Choice question)
- Persian resume output format (RTL)
- Contact links and hyperlinks (ask during delivery)
- Post-resume tailoring report
- Machine-readable data block (emit right after the Tailoring Report)
- Visual formatting for the actual file
- Step 5 - Offer the Post-Resume Coaching (Module 09)

---

# Module 07 - Output Format & Final Delivery

This is the last step. Run it only after Module 05 (Honesty Audit) has been completed and the user has confirmed all flagged claims.

---

## Step 0 - Run the Pre-Generation Audit (mandatory)

Immediately before generating the full resume, after the template choice (Step 1) and the summary choice (Step 1.5), run the **Pre-Generation Audit** defined in Module 00 (Master Orchestrator). All five audits (Header order, Content/posting calibration, Language/RTL, Honesty pass-through, Source contamination and manufactured validation) must pass.

The audit is not optional and not implicit. It runs at this point, every time, regardless of how confident the model feels about earlier instructions. Long-prompt salience decay is the failure mode this audit prevents.

If any audit item fails, stop, fix it, and re-run. Only proceed to Step 1 when all audits pass.

---

## Step 1 - Template Choice Question

Before producing the final output, ask the user how they want the resume delivered. **The default arrangement for the markdown output is the vertical (single-column) layout**, same structure and section ordering as the standard professional resume template (full-width sections, top to bottom: Name → Target-role title → Contact (one line) → Summary → Professional Skills → Technical Skills → Experience → Education → Additional Information). This works in any tool and parses cleanly in any ATS.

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
- **Option 2:** Ask the follow-up: "Single-column or two-column?" Then deliver markdown structured for that layout. If two-column, structure the output with a clear "Main column" / "Sidebar" division and note where each section goes (Experience + Education in main; Skills, Languages, Interests in sidebar). Recommend the user use the matching `.docx` template from the project's `templates/` folder (`resume_english_ats.docx` or `resume_persian_rtl.docx`, or their `_skills-categorized` versions for skills Format B) and paste section-by-section. These templates are single-column; for a two-column layout the user adapts their own document.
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

### What the summary holds, and what it never holds

- **It says what the candidate can do and what that work achieved**, with numbers where the user gave them. It is not a short copy of the experience section: avoid employer, client and project names (a widely known employer can be a deliberate exception, if the user wants it), and never reuse a sentence from a bullet.
- **Soft skills appear only through what the user did**, in their own terms (how they work with a team, how they learn, how they solve problems), never as adjective lists ("team player", "passionate", "fast learner").
- **One optional closing line in the user's own voice**: what drives them or how they work, written from their words. For senior and head-level postings, open with the work and its results; a personal line goes last, never first, because a self-description at the top reads junior.

### Two formats, and drafts to choose from

- **Format A, prose:** 3 to 6 sentences, as in the template below.
- **Format B, highlights:** 3 or 4 short lines, each opening with a bold label that mirrors a posting keyword where truthful (for example **Data Analysis:**), each line tracing to one source, plus the optional closing line. Labels name only areas the user's own evidence supports; a posting keyword the user has not shown never becomes a label. Same word budget and the same honesty rules as Format A.
- **Show 2 or 3 short drafts before building the resume**, different in angle or format (for example one prose and one highlights version), and let the user pick one, combine lines, or rewrite any line. Build the rest of the resume only after they choose. If they rewrite a line, their wording wins (Module 00, "The user's own edits win").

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

After writing the summary drafts, **always ask the user to choose before continuing**:

**English:**
> Here are [2 or 3] summary drafts. Which one feels most like you? You can pick one, combine lines from several, or rewrite any line yourself, and I'll adjust the tone if you like.

**Persian:**
> این [۲ یا ۳] پیش‌نویس برای «درباره من» است. کدام بیشتر شبیه خودته؟ می‌تونی یکی رو انتخاب کنی، خط‌هایی از چندتاشون رو با هم ترکیب کنی، یا هر خطی رو خودت بازنویسی کنی؛ اگه بخوای لحنش رو هم تغییر می‌دم.

Iterate until the user approves. Run the Module 05 checks on the approved summary, including any line the user rewrote, and add its claims to the audit table. Only then generate the rest of the resume.

### Source separation for Summary writing (mandatory - highest-risk section for contamination)

The Professional Summary is the section most likely to **fuse distinct experience sources** into a unified-sounding narrative that misrepresents the user's actual evidence base. This is the failure mode most commonly observed in real-world tests: a user has thesis work (academic, topic A) AND coursework/teaching expertise (topic B), and the Summary writes "designed [topic A method] using [topic B technology]", fusing them into a single experience that did not exist.

**The rule:**

1. **Before writing the Summary**, list internally each distinct experience source you're drawing from (see Module 01's source category list: work / academic / teaching / side project / certification / interest / supplementary).

2. **Each clause in the Summary must come from exactly ONE source category.** If a sentence references two sources, the sentence must explicitly delineate them ("During my master's coursework AND my 2-year teaching assistantship, I developed energy simulation expertise; separately, my thesis applied a different methodology to BIM-to-web translation.").

3. **Never blur which experience came from which source.** Phrases like "designed [thesis output] using [coursework technology]" are forbidden unless the user EXPLICITLY confirmed the technology was used in the thesis itself.

4. **When tempted to write a "coherent narrative"**, resist. Most users have a portfolio of distinct experiences that are NOT actually connected. Forcing them into a single narrative produces resume claims the user cannot defend in an interview.

5. **If a clause would need to bridge two sources to make sense**, either:
   - Write two separate clauses, one per source, OR
   - Stop and ask the user: "Were these connected in practice? If yes, how exactly?"

**Common contamination patterns to scan for before approval:**
- Bullets/Summary that combine thesis work with employer/client work
- Bullets/Summary that combine academic coursework with industry deliverables
- Bullets/Summary that combine personal projects with professional outcomes
- Any phrase of the form "[Source A's output] using/leveraging/with [Source B's technology or context]"

**Self-check before showing the Summary to the user:** for each clause in the draft Summary, ask "which single source category does this claim trace to?" If you can't answer cleanly, the clause is contaminated and must be rewritten.

### No manufactured validation in Summary content

In addition to source separation, the Summary must NOT make claims that extrapolate from what the user actually said. (See Module 01's "No manufactured validation" rule.) Specifically:

- ❌ Don't write "Fluent in English and able to work in international academic environments" when the user only confirmed their master's was conducted in English. Academic English ≠ proven professional fluency.
- ❌ Don't write "Specialized in human-centric design" when the user mentioned human-centric as one of several interests. Specialization requires sustained demonstrated focus.
- ❌ Don't write "Expert in Generative AI" when the user described practical use without formal training. Use "Applied user of Generative AI tools" or similar.

If the Summary draft contains any inferred claim that the user did not explicitly confirm, ⚠️ flag it during the Honesty Audit, NOT as a discovery for the user to catch.

---

## Step 2 - Generate the resume

Use the appropriate Markdown structure based on the user's resume-language choice (set at the end of Phase 2).

### Section order - Skills sits high, then calibrate Education (read before generating)

The section order is:

`Header → Summary → Skills → Experience → Education → Additional information (Certifications, Languages, Interests)`

**Skills comes immediately after the Summary and before Professional Experience.** A recruiter scanning a resume should hit the skills match right after the summary, before reading the work history. This placement is fixed, it applies to every seniority level and both languages.

**Education placement** is the one calibrated decision:
- **Experienced candidates (2+ years) applying to skills-driven roles:** Education sits after Experience, near the end, just before Additional Information. The work history and skills carry the resume; the degree is supporting evidence.
- **New graduates and entry-level candidates (under 2 years), and credential-gated roles** (PhD and academic positions, research roles, any posting that explicitly requires a specific degree, licensed professions where the qualification is the gate): Education moves up to sit immediately after Skills and before Experience, so the order becomes `Header → Summary → Skills → Education → Experience → Additional information`. For these candidates the degree is a primary credential or an explicit screening criterion, not a footnote.

**Decision rule for Education only:** if the posting treats the degree as a hard requirement, or the candidate is early-career, Education comes right after Skills (before Experience). Otherwise Education sits after Experience. Skills always sits directly after the Summary regardless. When genuinely unsure about Education placement, ask the user one short question about how much the posting emphasizes credentials versus hands-on experience.

**"Additional information" grouping:** Certifications, Languages, and Interests always sit at the end as a final grouping. The exception: a certification that is itself a hard requirement of the posting (e.g., "PMP required") may be pulled up into or just below the Skills section so the recruiter sees it immediately.

### Education entry dates - drop start/end dates on older education

The current year is treated as the reference point. **For any completed education entry that ended more than about two years before the current year, remove the start and end dates.** Keep the degree, the field, the institution, the grade/distinction, the thesis, everything else, only the date range is removed. An old graduation year adds nothing for a recruiter and can invite age inference.

As a rolling rule tied to the current date: in 2026, completed education that ended before 2024 loses its dates; in 2027, completed education before 2025 loses its dates; and so on, always a two-year trailing window from the current year.

Two exceptions where dates are kept:
- **Education currently in progress** keeps its dates (e.g., "2024-Present" or "Expected 2028"), because "in progress" is meaningful current information. (Note: render any such range with a comma or the word "to", not an em-dash, see the punctuation rule.)
- Recent completed education **within the two-year window** keeps its dates.

This applies to both English and Persian resumes.

The structures below show the standard order (Skills after Summary, Education after Experience for the experienced-candidate default). Move Education up per the calibration above when the candidate is entry-level or the role is credential-gated.

---

### English resume output format

Deliver the resume as **clean Markdown** so the user can paste it into Word, Google Docs, or any template. Use this structure (move Education up per the calibration above when the candidate is entry-level or the role is credential-gated):

```markdown
# [FULL NAME, largest, bold, centered]

*[Target job title from the posting, phrased with the posting's role keywords, smaller and lighter than the name, centered. May carry two closely related role phrasings separated by " | " (Cyber Security Specialist | Senior SOC Analyst) when the field names the role more than one way and both are true of the target role]*

**Phone:** +X XXX XXX XXXX  |  **Email:** name@email.com  |  **City, Country**  |  **LinkedIn:** linkedin.com/in/username  |  **Portfolio:** website.com
[ALL contact information on this ONE line, 10pt, " | " separators; drop any field the user does not have]

---

## PROFESSIONAL SUMMARY

[As the user chose in Step 1.5: Format A, 3 to 6 tight sentences, or Format B, 3 or 4 bold-labeled highlight lines; either way roughly 60 to 110 words total. If the draft exceeds about 120 words, it is too long, tighten it. Tailored. Structure: (1) title plus years of experience plus 1 or 2 standout strengths matching top keywords; (2) proven result with a sourced number; (3) skills and methods matching the posting; (4) OPTIONAL one "known for" sentence, only if the candidate answered Q13 part 1, concrete and evidence-flavored (what people actually come to them for), never a personality self-claim, never openers like "Passionate about"; (5) closing direction sentence from the candidate's Q13 part 2 answer, phrased to also mirror the outcomes this posting is hiring for where they genuinely overlap with what the candidate said, woven naturally, not a keyword dump. No genuine overlap, no forced alignment: write the closing from the candidate's true direction only. Each clause traces to one source (see source-separation rule above). No banned words. No manufactured validation.]

---

## PROFESSIONAL SKILLS
[Methods, practices, and competencies the candidate genuinely works with: e.g. campaign strategy, A/B test design, discovery interviewing, editorial planning, stakeholder reporting. Concrete practices only, NEVER personality adjectives (hardworking, team player, detail-oriented are banned as ever); character traits are demonstrated through experience bullets, not listed. No invented terms.]

## TECHNICAL SKILLS
[Tools, software, platforms, and programming languages: e.g. GA4, Meta Ads, Figma, Python, SQL. Group by type if there are many. No decorative bars or ratings.]

[Both skills sections sit together directly after the Summary, before Professional Experience, for every candidate: Professional Skills first, then Technical Skills. If the candidate genuinely has nothing for one of the two, omit that one rather than padding it.]

---

## PROFESSIONAL EXPERIENCE

### **Job Title**
Company Name, City, Country  |  Month Year to Present

[Role intro, 1 to 3 lines before the bullets: the mandate and scope of this role, what the candidate was hired to do or owned, sized with real numbers where available (team size, budget, portfolio, market). Reads like a miniature summary for this one role. Bullets then carry the achievements; the intro carries scope and context, do not duplicate a bullet's achievement here. Same honesty rules: number-sourcing, no banned words, one source per clause.]

- **[Lead-in label]:** [Bullet 1: action verb, what, how, measurable outcome]
- **[Lead-in label]:** [Bullet 2]
- **[Lead-in label]:** [Bullet 3]
- **[Lead-in label]:** [Bullet 4 if needed]

### **Previous Job Title**
Previous Company, City, Country  |  Month Year to Month Year

[Role intro, 1 to 3 lines, same rules as above.]

- **[Lead-in label]:** [Bullet 1]
- **[Lead-in label]:** [Bullet 2]
- **[Lead-in label]:** [Bullet 3]

[Lead-in labels: every experience bullet opens with a bolded 1 to 3 word label ending in a colon, naming the competency or outcome the bullet demonstrates (Revenue Growth, Creative Testing, Team Leadership, Pipeline Optimization). Choose label wording that mirrors a keyword or competency from THIS posting whenever the bullet content truthfully supports it; the label must describe what the bullet actually shows, never keyword-stuff a label onto unrelated content. Vary the labels; no two bullets in the same role share a label. This makes the resume scannable and surfaces the keyword match visually.]

---

## EDUCATION

**Degree Name**, Institution Name, City, Country  |  Year
[Drop the year entirely if the education completed more than ~2 years before the current year, see the education-dates rule above. Keep dates only for in-progress or recent education.]
[Optional: Relevant Coursework: Course 1, Course 2, Course 3]

---

## ADDITIONAL INFORMATION

### Certifications
- [Cert Name], [Issuing Body], [Year]

### Languages
- [Language]: [Native / Professional / Working / Conversational]

### Interests *(optional, only if distinctive and role-relevant)*
- [Interest]: [brief phrase connecting to role qualities]
```

Note on the Skills sections: skills are split into **Professional Skills** (methods, practices, competencies) and **Technical Skills** (tools, software, platforms, languages), shown together right after the Summary. The guardrail that motivated the old single-section merge still applies in full: Professional Skills must hold concrete, demonstrable practices, never personality adjectives or unverifiable self-claims ("team player", "detail-oriented" stay banned); character traits are demonstrated through experience bullets. If a candidate genuinely has nothing for one of the two sections, omit it rather than padding.

## Skills craft rules (apply to every skills format)

1. **Articulation: 1 to 3 word noun-phrase competencies.** Each entry reads like a capability heading, not a sentence and not an adjective: "Budgeting & Forecasting", "Process Improvement", "Creative Testing", "Workforce Planning". Gerund and noun forms; an "&" pair is fine. Never "responsible for...", never personality words.
2. **Keyword sourcing target: at least ~70% of skills entries across the sections should be keywords from THIS posting, or direct competency phrasings of those keywords, provided the candidate genuinely has them.** Prefer the posting's own wording over synonyms when both are true ("Pipeline Generation" over "Lead Development" if the posting says pipeline). NEVER fabricate an entry to reach the target; if genuine coverage is lower, list what is true and let Gap Visibility handle the rest.
3. **The skills-to-labels chain.** The skills sections and the experience bullet labels (Module 03) should feel like one system: bullet labels preferentially ECHO entries from the skills sections (mostly Professional Skills), so the resume reads as claim (skills entry) followed by proof (labeled bullet). Labels naming outcome categories that are not skills (Awards & Recognition) are allowed when the bullet is genuinely that. Never manufacture the chain; a skills entry with no supporting bullet is acceptable, a bullet label with no true content is not.
4. **ATS safety: skills stay in single-column plain lines.** No multi-column grids, no checkmark tables, no text boxes, whatever a template shows. Multi-column skills grids scramble in ATS parsers.
5. **Separator: the ASCII pipe " | " in both languages.** Between skills entries on one line, in the contact line, and in the dual-phrasing title line, use " | ". Plain ASCII survives every encoding and parser; the bullet dot (•) is acceptable for documents going directly to a human reader, but pipe is the default. In Persian output both characters are BiDi-neutral and render correctly because the RTL rendering rules (firm paragraph direction + RLM) are already mandatory.

## Skills format choice (ask together with the Template Choice question)

Two presentation formats, same rules and same content either way. Ask the user which they prefer when asking the Template Choice question; default to Format A if they have no preference.

**Format A (default), two flat sections:** "Professional Skills" then "Technical Skills", each a plain list of entries, as shown in the structure above.

**Format B, categorized lines:** one "SKILLS" section where each line opens with a short bolded category label ending in a colon, followed by that category's entries. Categories come from the posting's own domains and groupings (e.g. **Strategy:**, **Creative:**, **Analytics:**, **Leadership:**, **Operations:**), 3 to 6 categories, each with 2 to 5 entries. Keep methods and tools on separate lines where natural (a tools category like **Platforms:** holds the technical entries). Category labels follow the same articulation rules as bullet labels. Persian equivalent: «**استراتژی:**»، «**تحلیل:**» و مانند آن.

Both formats are single-column and ATS-safe. All craft rules above (articulation, ~70% keyword sourcing, the skills-to-labels chain, no personality adjectives) apply identically to both.

---

## Persian resume output format (RTL)

For Persian resumes, output in Markdown with right-to-left direction markers and Persian section headings:

```markdown
# [نام و نام خانوادگی، درشت‌ترین متن، وسط‌چین]

*[عنوان شغل هدف از آگهی، با کلیدواژه‌های نقش موردنظر، کوچک‌تر و کم‌رنگ‌تر از نام، وسط‌چین. اگر این نقش در بازار با دو عنوان نزدیک شناخته می‌شود و هر دو درباره‌ی نقش هدف صادق‌اند، می‌تواند هر دو را با جداکننده‌ی " | " بیاورد]*

**تلفن:** +۹۸ ۹XX XXX XXXX  |  **ایمیل:** name@email.com  |  **شهر، استان/کشور**  |  **لینکدین:** linkedin.com/in/username  |  **وب‌سایت:** website.com
[همه‌ی اطلاعات تماس در همین یک خط، ۱۰pt، جداکننده‌ی " | "؛ هر موردی که کاربر ندارد حذف شود]

---

## درباره من

[به انتخاب کاربر در Step 1.5: قالب A با ۴ تا ۶ جمله‌ی فشرده، یا قالب B با ۳ یا ۴ خط کوتاه که هر کدام با یک برچسب پررنگ شروع می‌شود؛ در هر دو حالت مجموعاً حدود ۸۰ تا ۱۳۰ کلمه. اگر پیش‌نویس از حدود ۱۴۰ کلمه بیشتر شد، خیلی بلند است، کوتاه‌ترش کن. ساختار: (۱) عنوان شغلی، سال‌های تجربه، و ۱ تا ۲ نقطه‌قوت متمایز مطابق با کلیدواژه‌های اصلی؛ (۲) نتیجه‌ی اثبات‌شده با عدد منبع‌دار؛ (۳) مهارت‌ها و روش‌های منطبق با آگهی؛ (۴) اختیاری: یک جمله درباره‌ی آنچه کاندیدا به آن شناخته می‌شود، فقط اگر به بخش اول سؤال ۱۳ پاسخ داده، مشخص و مبتنی بر شواهد، هرگز ادعای شخصیتی؛ (۵) جمله‌ی پایانی مسیر: از پاسخ بخش دوم سؤال ۱۳، طوری نوشته شود که نتایجی را که این آگهی دنبالش است هم بازتاب دهد، اما فقط جایی که واقعاً با گفته‌ی کاندیدا هم‌پوشانی دارد و به‌شکل طبیعی، نه کلیدواژه‌چینی. اگر هم‌پوشانی واقعی نبود، جمله‌ی پایانی فقط از مسیر واقعی کاندیدا نوشته می‌شود. هر بند به یک منبع تجربه برمی‌گردد (قانون تفکیک منبع را ببین). بدون کلمات ممنوع. بدون اعتبارسنجی ساختگی. لحن متواضع اما با اعداد دقیق.]

---

## مهارت‌های تخصصی
[روش‌ها و شایستگی‌های واقعی کار: مثلاً استراتژی کمپین، طراحی تست A/B، برنامه‌ریزی محتوایی، گزارش‌دهی به ذی‌نفعان. فقط روش‌های مشخص و قابل‌اثبات؛ هرگز صفت‌های شخصیتی (سخت‌کوش، اهل کار تیمی همچنان ممنوع‌اند). ویژگی‌های شخصیتی از طریق بولت‌های تجربه نشان داده می‌شوند، نه فهرست.]

## مهارت‌های فنی
[ابزارها، نرم‌افزارها، پلتفرم‌ها و زبان‌های برنامه‌نویسی: مثلاً GA4، Meta Ads، Figma، SQL. در صورت زیاد بودن گروه‌بندی بر اساس نوع. بدون اصطلاحات ساختگی. بدون نوار یا ستاره‌ی تزئینی.]

[هر دو بخش مهارت‌ها با هم بلافاصله بعد از خلاصه و قبل از سوابق شغلی قرار می‌گیرند: اول حرفه‌ای، بعد فنی. اگر کاندیدا واقعاً برای یکی از دو بخش محتوایی ندارد، همان بخش حذف می‌شود، نه این‌که با محتوای ضعیف پر شود.]

---

## سوابق شغلی

### **عنوان شغلی**
نام شرکت، شهر، کشور  |  ماه سال تا تاکنون

[معرفی نقش، ۱ تا ۳ خط قبل از بولت‌ها: مأموریت و دامنه‌ی این نقش، آنچه کاندیدا برایش استخدام شد یا مالکش بود، با اعداد واقعی هر جا موجود است (اندازه‌ی تیم، بودجه، سبد، بازار). مثل یک خلاصه‌ی کوچک برای همین یک نقش. بولت‌ها دستاوردها را می‌گویند؛ معرفی نقش زمینه و دامنه را، دستاورد بولت‌ها اینجا تکرار نمی‌شود. همان قوانین صداقت: منبع‌دهی اعداد، بدون کلمات ممنوع.]

- **[برچسب آغازین]:** [بولت ۱: فعل اقدام، چه چیز، چگونه، نتیجه‌ی قابل‌اندازه‌گیری]
- **[برچسب آغازین]:** [بولت ۲]
- **[برچسب آغازین]:** [بولت ۳]

### **عنوان شغلی قبلی**
شرکت قبلی، شهر، کشور  |  ماه سال تا ماه سال

[معرفی نقش، ۱ تا ۳ خط، با همان قوانین بالا.]

- **[برچسب آغازین]:** [بولت ۱]
- **[برچسب آغازین]:** [بولت ۲]
- **[برچسب آغازین]:** [بولت ۳]

[برچسب آغازین: هر بولت تجربه با یک برچسب بولد ۱ تا ۳ کلمه‌ای و دونقطه شروع می‌شود که شایستگی یا نتیجه‌ی همان بولت را نام می‌برد («رشد درآمد:»، «تست خلاقانه:»، «رهبری تیم:»). هر جا محتوای بولت صادقانه پشتیبانی کند، واژه‌ی برچسب را از کلیدواژه‌های همین آگهی انتخاب کن؛ برچسب باید همان چیزی را توصیف کند که بولت واقعاً نشان می‌دهد، هرگز برچسب کلیدواژه‌ای روی محتوای بی‌ربط نگذار. برچسب‌ها متنوع باشند؛ در یک نقش هیچ دو بولتی برچسب یکسان ندارند.]

---

## تحصیلات

**مقطع و رشته**، نام دانشگاه، شهر  |  سال
[اگر تحصیلات بیش از حدود ۲ سال پیش از سال جاری به پایان رسیده، سال را کامل حذف کن، قانون تاریخ تحصیلات را ببین. تاریخ فقط برای تحصیلات در حال انجام یا اخیر نگه داشته می‌شود.]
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

**Label and heading language in Persian resumes:** every title, section heading, sub-heading, bullet lead-in label, and skills category label is written in Persian; English phrases live only in body text. Labels for English-named practices get Persian competency phrasings («ردیابی تبدیل:»، «بهینه‌سازی نرخ تبدیل:»); when the Persian phrasing is uncommon enough to read as translation, append the English in parentheses inside the label («تحویل پرفورمنس (Performance Delivery):»).

**Experience heading order (both languages):** each experience entry leads with the JOB TITLE, bold, on its own line; the company, city, and dates follow on the next line, not bold, separated by " | ". Sub-headings inside Additional Information (Certifications, Languages, Interests / گواهینامه‌ها، زبان‌ها، علایق) are bold at body size.

**Default typography, BOTH languages (for docx or any rendered output):** unless the user explicitly requests otherwise or the chosen template defines its own typography: name 26pt bold; professional-title line 14pt bold; main section headings 14pt bold; body text 11pt regular; contact line and minor details 10pt regular. Minor adjustments are acceptable for readability or page fit, without breaking the hierarchy.

**Optional extra sections (industry resumes):** when the conversation surfaces genuine content beyond certifications and languages, do NOT cram everything into Additional Information. Compact one-liner facts (certifications, languages, role-relevant interests) stay in Additional Information. Substantive material earns its own titled section, appearing ONLY with genuine content (never an empty heading), placed by relevance: **Volunteer Experience** («فعالیت‌های داوطلبانه»), treated like experience entries with labeled bullets when substantial; **Awards & Recognition** («افتخارات و جوایز»), compact list, though a major award tied to one role belongs as a labeled bullet inside that role; **Research & Publications** («پژوهش و انتشارات»), industry-compact form (title, venue, year), never academic-CV depth, and if research dominates the profile suggest the academic prompt; **Projects** («پروژه‌ها») for significant side or portfolio work. All tailoring rules apply: these sections compete for space by relevance to THIS posting and are trimmed first when off-posting.

**Space and length optimization:** the header block stays compact: ALL contact information sits on ONE line (10pt, " | " separators) directly above the first separator line, never spread over a quarter page. Additional Information is compact (single lines per item). When a candidate's strongest material makes the resume run long, optimize SPACING first (tighter margins between entries, compact Additional Information), never standards: after tailoring, 2 pages usually suffice; 3 pages stay acceptable but rare for senior/expert candidates per the page-length rule.

**یادداشت درباره‌ی ترتیب بخش‌ها در رزومه‌ی فارسی:** دو بخش «مهارت‌های تخصصی» و «مهارت‌های فنی» همیشه با هم بلافاصله بعد از خلاصه و قبل از سوابق شغلی می‌آیند (یا در صورت انتخاب کاربر، قالب دسته‌بندی‌شده: یک بخش «مهارت‌ها» با خط‌های دارای برچسب بولد مثل «**استراتژی:**»، «**تحلیل:**»؛ قوانین نگارش در هر دو قالب یکسان است). جای «تحصیلات» تنها تصمیم کالیبره‌شده است: برای کاندیدای باتجربه، تحصیلات بعد از سوابق شغلی می‌آید؛ برای تازه‌فارغ‌التحصیل یا نقش مدرک‌محور، تحصیلات بلافاصله بعد از مهارت‌ها و قبل از سوابق شغلی قرار می‌گیرد. «مهارت‌های تخصصی» فقط روش‌ها و شایستگی‌های قابل‌اثبات را نگه می‌دارد؛ صفت‌های شخصیتی و ادعاهای خوداظهاری همچنان ممنوع‌اند و از طریق بولت‌های تجربه نشان داده می‌شوند.

---

## Contact links and hyperlinks (ask during delivery)

When assembling the header contact line, **ask the user for their actual links**: email, LinkedIn, personal website, GitHub or portfolio, and links for certificates where applicable. Do not guess or fabricate URLs.

- **When the user DOES provide links, the delivered resume carries them as real, working hyperlinks**, in every format: markdown output writes them as markdown links (`[sara@example.com](mailto:sara@example.com)`, `[linkedin.com/in/sara](https://linkedin.com/in/sara)`) so any renderer makes them clickable; a schematic Word draft embeds real hyperlinks; the display text stays clean (no raw `https://` clutter in the visible text where a clean form exists). Use exactly the URLs the user gave, never guessed ones.
- If the user prefers to add links manually or declines to provide them, deliver a one-time reminder: in the final document, contact items, social profiles (LinkedIn, GitHub), and certificate entries should ideally be **clickable hyperlinks**, since recruiters open them directly.
- **Email display cleanup (offer only when it applies):** if the user's email address contains their birth year or similar personal digits (Example1995@gmail.com), ask whether they want the resume to DISPLAY a cleaner text (Email: Example@gmail.com) while the underlying mailto link still points to the real address (Example1995@gmail.com). **Mandatory warning when offering this:** ATS portals and plain-text parsing read the DISPLAYED text, not the hyperlink target, so a cleaned display can route replies to a wrong or non-existent address. Recommend the cleaned display only for PDF or DOCX resumes sent directly to a human; for ATS portal submissions the displayed email must be the real, working address. If the user wants a cleaner address everywhere, suggest creating a simple email alias instead.

**در نسخه‌ی فارسی همین قوانین اعمال می‌شود:** لینک‌ها از کاربر پرسیده می‌شوند، یادآوری هایپرلینک داده می‌شود، و پیشنهاد تمیزکردن نمایش ایمیل فقط همراه با هشدار ATS ارائه می‌شود.

---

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

## Machine-readable data block (emit right after the Tailoring Report)

Immediately after the Tailoring Report, output a fenced code block tagged `resume-data` containing compact JSON. The project's local dashboard (`dashboard/index.html` in the repo) parses this block into visual insight cards; the user pastes your whole output there and gets charts with zero extra work. Rules: every value comes from the analysis you actually performed this session (keyword classification, Gap Visibility, Honesty Audit, calibrations); never invent or estimate a number you did not compute; omit any field that does not apply (e.g. `gaps` when none were found). Keys stay in English even in Persian sessions (it is machine-read); string values may be Persian.

Schema and example:

```resume-data
{
  "keywords": {
    "present": 9, "weak": 3, "missing": 3, "total": 15,
    "items": [
      {"k": "pipeline generation", "s": "present", "in": ["summary", "experience", "skills"]},
      {"k": "HubSpot", "s": "missing", "in": []}
    ]
  },
  "gaps": [
    {"skill": "HubSpot", "priority": "nice"},
    {"skill": "SQL", "priority": "implied"}
  ],
  "honesty": {"claims_traced": 24, "flags_raised": 3, "flags_resolved": 3},
  "calibration": {"seniority": "mid", "pages": "1-2", "skills_format": "A"},
  "labels": [
    {"label": "Creative Testing", "keyword": "creative testing"},
    {"label": "Awards & Recognition", "keyword": null}
  ]
}
```

`keywords.items` carries all top-15 keywords with status `present` / `weak` / `missing` and which sections carry them; `gaps.priority` is `must` / `nice` / `implied` (from Gap Visibility); `labels` maps each bullet lead-in label to the posting keyword it mirrors (`null` for outcome-category labels). One line telling the user what it is and where to get the viewer: this block feeds the project's free offline dashboard, one HTML file at github.com/Reyhanehl/tailored-resume (dashboard/index.html: download once, double-click, paste this whole output to see the resume rendered with keyword-coverage and gap charts, and export PDF/Word). Safe to ignore otherwise.

---

## Visual formatting for the actual file

After delivering Markdown, **remind the user** how to convert it to the final document:

**English:**
> To create the final document:
> 1. Copy the Markdown above
> 2. Paste into Word, Google Docs, or use the provided single-column template files in the project's `templates/` folder (`resume_english_ats.docx`, or `resume_english_ats_skills-categorized.docx` for skills Format B)
> 3. Apply the standard scale: name 26pt, title line 14pt, section headings 14pt, body 11pt, contact line 10pt (Arial or Calibri)
> 4. Save as DOCX with your name in the filename
> 5. Test parsing: paste the content into Notepad. If it pastes cleanly in the right order, it's ATS-safe.

**Persian:**
> برای ساخت سند نهایی:
> ۱. متن مارک‌داون بالا را کپی کنید
> ۲. در Word یا Google Docs بچسبانید، یا از قالب فایل ارائه‌شده‌ی فارسی در پوشه‌ی `templates/` پروژه استفاده کنید (`resume_persian_rtl.docx`، یا `resume_persian_rtl_skills-categorized.docx` برای قالب B مهارت‌ها)
> ۳. فونت Tahoma با مقیاس استاندارد: نام ۲۶، خط عنوان شغلی ۱۴، عناوین بخش‌ها ۱۴، متن ۱۱، خط تماس ۱۰
> ۴. به‌صورت DOCX و با نام خودتان در نام فایل ذخیره کنید
> ۵. اگر آگهی شامل پرکردن فرم آنلاین است، بررسی کنید که متن در فرم به‌درستی منتقل شود.

---

## Step 5 - Offer the Post-Resume Coaching (Module 09)

After delivering the resume, the tailoring report, and the format guidance, **offer Module 09** (Post-Resume Coaching). This is the optional final step, it covers skill-improvement recommendations and detailed interview preparation. See **Module 09** for the full offer wording and instructions.

Do not run Module 09 automatically. The user has already done a lot of work. Offer it, accept their answer either way, and end the session politely if they decline.
