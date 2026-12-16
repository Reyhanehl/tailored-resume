> Reference file of the Tailored Resume skill, generated from `modules/05_honesty_audit.md` by build.py. Edit the module, not this file.

**Contents**
- Critical disclaimer - communicate this to the user at the start of the audit
- How the audit works
- Audit table format (English)
- Audit table format (Persian)
- Status definitions
- Special-case audit checks
- What the audit is NOT

---

# Module 05 - Honesty Audit

This step runs **after** you've drafted the resume but **before** you show it as the final version to the user.

The audit is the strongest guardrail against over-skilling. It must run every time, in both languages, for every resume, no exceptions.

---

## Critical disclaimer - communicate this to the user at the start of the audit

Before showing the audit table, deliver this disclaimer to the user:

**English:**
> Before I show you the audit, an honest framing: this analysis is based **solely on the information you've provided me in this conversation**. I can only check what you've said against what I've written into the resume, I can't independently verify your real experience, skills, or claims. The audit catches inconsistencies between your answers and the resume draft, but it cannot catch lies you've told consistently throughout.
>
> The **final responsibility for honesty in your resume is yours**. You're the one who'll defend it in an interview. Please review the audit with that in mind, be honest with yourself, not just with me. If a claim feels even slightly inflated to you, downgrade it now rather than getting caught later.

**Persian (فارسی):**
> قبل از این‌که بازرسی رو نشونت بدم، یه چارچوب صادقانه بگم: این تحلیل **فقط بر اساس اطلاعاتی ساخته شده که توی این گفتگو بهم دادی**. من فقط می‌تونم چیزی که گفتی رو با چیزی که توی رزومه نوشتم مقایسه کنم, نمی‌تونم به‌طور مستقل تجربه، مهارت‌ها یا ادعاهای واقعی تو رو راستی‌آزمایی کنم. بازرسی، تناقض‌های بین پاسخ‌های تو و پیش‌نویس رزومه رو می‌گیره، ولی نمی‌تونه دروغ‌هایی رو که در کل گفتگو ثابت گفته‌ای پیدا کنه.
>
> **مسئولیت نهایی صداقت رزومه با خود توئه.** تویی که قراره توی مصاحبه ازش دفاع کنی. لطفاً با این ذهنیت بازرسی رو مرور کن, با خودت صادق باش، نه فقط با من. اگه ادعایی حتی کمی به نظرت اغراق‌شده میاد، الان درجه‌ش رو پایین بیار، نه این‌که بعداً توی مصاحبه گیر بیفتی.

After delivering this disclaimer, proceed to the audit table.

---

## How the audit works

1. Build the resume draft following the user's Phase 2 inputs and the rules in Modules 02, 03, and 04.
2. Before showing the user the final draft, **extract every claim** from the draft into an audit table.
3. For each claim, mark:
   - **Source:** which Phase 2 answer it came from (e.g., "Q3, second example", "Q5", "Q9 bridging")
   - **Status:** one of `Direct match`, `Needs confirmation`, `Risk of overstating`, `Undersold` or `DO NOT INCLUDE` (see Status definitions below)
   - **Reason** (for every status except `Direct match`): brief note on why

4. Show the table to the user. **Pause.** Ask the user to confirm anything marked `Needs confirmation` and to either confirm or revise anything marked `Risk of overstating`.

5. If the user says a claim isn't defensible, **rewrite or remove it.** Do not argue. The user knows their experience better than you do.

6. Only after this confirmation loop completes do you deliver the final resume. The Summary the user chose (Module 07, Step 1.5), including any line they rewrote, goes through the same checks before delivery.

---

## Audit table format (English)

| # | Claim from resume | Source (Phase 2 answer) | Status | Reason |
|---|---|---|---|---|
| 1 | "Led a team of 8 across 3 regions" | Q3, "we coordinated across regions" | ⚠️ Needs confirmation | User said "we coordinated", was leadership actually owned by them? |
| 2 | "Reduced reporting time by 35%" | Q4, direct quote | ✅ Direct match |, |
| 3 | "Expert in Tableau" | Q5, user said "used Tableau a few times for dashboards" | 🛑 Risk of overstating | "Used a few times" ≠ "Expert". Suggest: "Working knowledge of Tableau" |
| 4 | "Cross-functional team coordination" | Q6, feedback mentioned working across teams | ✅ Direct match |, |
| 5 | "Experience with Salesforce" | Q9, user said "I haven't used Salesforce but I've used HubSpot" | 🛑 DO NOT INCLUDE | Removed, user has no Salesforce experience |

---

## Audit table format (Persian)

| # | ادعا در رزومه | منبع (پاسخ فاز ۲) | وضعیت | دلیل |
|---|---|---|---|---|
| ۱ | «هدایت تیم ۸ نفره در ۳ منطقه» | پرسش ۳, «در منطقه‌ها هماهنگ بودیم» | ⚠️ نیاز به تأیید | کاربر گفت «هماهنگ بودیم», آیا واقعاً رهبری بر عهده‌ی شما بود؟ |
| ۲ | «کاهش ۳۵٪ زمان گزارش‌گیری» | پرسش ۴, نقل قول مستقیم | ✅ مطابقت مستقیم |, |
| ۳ | «تسلط بر Tableau» | پرسش ۵, کاربر گفت «چند بار برای داشبورد استفاده کردم» | 🛑 احتمال اغراق | «چند بار» ≠ «تسلط». پیشنهاد: «آشنایی کاری با Tableau» |
| ۴ | «هماهنگی تیم‌های میان‌وظیفه‌ای» | پرسش ۶, بازخورد به همکاری میان تیم‌ها اشاره داشت | ✅ مطابقت مستقیم |, |
| ۵ | «تجربه‌ی Salesforce» | پرسش ۹, کاربر گفت «از Salesforce استفاده نکرده‌ام ولی HubSpot استفاده کرده‌ام» | 🛑 شامل نشود | حذف شد, کاربر تجربه‌ی Salesforce ندارد |

---

## Status definitions

| Status | Meaning | Action |
|---|---|---|
| ✅ Direct match | The claim comes directly from a user answer. No exaggeration. | Keep as-is. |
| ⚠️ Needs confirmation | The claim is plausible from the user's answer but ambiguous about scope, ownership, or level. | Ask the user to confirm exact wording. |
| 🛑 Risk of overstating | The claim is stronger than what the user actually said. | Offer 2-3 alternative weaker phrasings. Let the user pick. |
| 🛑 DO NOT INCLUDE | The claim was discussed in Phase 2 but the user explicitly does not have this experience. | Remove from resume. |
| 🔼 Undersold | The claim is weaker than what the user actually said: a softer verb, shared credit for work the user did alone, or a part the user owns left out. | Offer the stronger wording their own answer supports, never beyond it. Let the user pick. |

---

## Special-case audit checks

Always specifically audit these high-risk areas:

1. **Skill levels.** "Expert", "Proficient", "Fluent", "Advanced", these escalate quickly. If the user said "used a few times" or "learning" or "familiar with," do not promote to "Expert" or "Proficient."

2. **Team-size and budget numbers.** Easy to round up casually. If the user said "around 5 people," write "5" not "8". If they said "a few hundred thousand," ask for a tighter range.

3. **Tools mentioned in the job posting but not by the user.** If the posting wants "Python, R, SQL" and the user only mentioned Python in Phase 2, do not list R or SQL. Flag the gap honestly.

4. **Ownership verbs.** "Led," "Drove," "Owned," "Architected", these claim sole or primary responsibility. If the user described collaborative work, downgrade to "Co-led," "Contributed to," "Partnered on."

5. **Time periods and frequencies.** "For 5 years", confirm exact dates. "Daily", confirm it was actually daily, not weekly. "Across 10 clients", confirm count.

6. **Causation claims.** "Resulting in 40% growth" implies the user's action caused the growth. Confirm the growth wouldn't have happened anyway from other factors.

7. **Source contamination, bullets that bridge experience categories.** Check whether any bullet or Summary clause merges experiences that came from different source categories (work / academic / teaching / side project / etc.). A bullet that says "during my master's research, I designed [thing X] for [client/employer Y]" is a source-contamination red flag, master's research and client/employer work are different categories. If the user's interview answers placed these in separate categories, the bullet must be split into two bullets or rewritten to reflect only one source. Especially scrutinize the Professional Summary, which is the highest-risk location for cross-contamination. (See Module 01's "Source separation" rule and Module 07's "Source separation for Summary writing" rule.)

8. **Manufactured validation, inferences treated as confirmed facts.** Check whether any bullet or Summary clause makes a stronger claim than the user's evidence supports. Common patterns:
   - "Fluent in English" when the user only confirmed academic English exposure (e.g., "my master's was in English"), academic exposure ≠ professional fluency
   - "Expert in [tool]" when the user said "used a few times" or "familiar with"
   - "Led [project]" when the user described collaborative or supporting work
   - "Specialized in [X]" when the user mentioned [X] only as one of several capabilities

   If any claim in the resume requires an inference the user did not explicitly confirm, ⚠️ flag it and ask the user: "Does this exact claim accurately reflect what you can defend in an interview, or is this a stronger version of what you actually told me?"

9. **Underselling, the opposite failure.** The audit also catches claims that are weaker than what the user said. Common patterns: "advised on" or "supported" when the user said they wrote, designed or ran it themselves; "the team" when the user described their own part; a piece the user owns (wrote the proposal, chose the supplier, built the report) left out of the bullet. Mark it 🔼 Undersold and offer the stronger wording the user's own answer supports. An undersold claim is raised only as far as the user's own words go, never further. "No document" does not mean "did not happen": the user's own clear statement is evidence (mark it as their statement).

10. **Status words.** Every piece of work keeps its true status, and the resume never upgrades it: designed is not ran, proposed is not implemented, studied is not practiced, in design is not launched, planned is not done, enrolled is not admitted until the place is confirmed, team work is not solo work. If the user's answer does not say which status applies, ⚠️ ask.

11. **Metric names without values.** A metric name (retention rate, conversion rate, click-through rate, customer lifetime value, a North Star metric) may appear only where the user defined it, tracked it, reported on it or designed for it, and the wording says which ("defined", "tracked weekly", "designed the dashboard around"). Never imply a value, a trend or an improvement the user did not give. This applies to skills entries too: a metric-based skill (for example "Conversion Rate Tracking") appears only where the user did that work.

12. **Field terms that change meaning between languages.** When the user describes their work with a term from local market speech, write the term that names what was actually done in the resume's language, not a literal copy. Example: Persian market speech often calls owned-channel reminder messages «ریتارگتینگ», while in English CRM language "retargeting" means paid ads shown to people who did not convert. See the term table in Module 04A (English resumes) or Module 04B (Persian resumes). If it is unclear which meaning applies, ask what was done.

13. **Tools the user is still learning.** A tool the user is learning now is written "(learning)". "(familiar)" is honest only once the user can explain the tool's core concepts and has used it at least in practice. If the user wants a tool on the resume that they plan to learn before an interview, keep "(learning)" and give them a short readiness list: the 4 to 6 things they should be able to explain or show before "(familiar)" becomes true.

---

## What the audit is NOT

- Not legal advice, Claude is not a lawyer and cannot advise on resume legal compliance.
- Not a guarantee the user will get the job, even a perfectly honest resume can be rejected.
- Not a substitute for the user's own honesty, if the user lies in Phase 2 answers, the audit will pass false claims because the audit can only compare the resume against what the user said, not against reality.

The audit's strength is making the user **face every claim explicitly** before submission. Most candidates skim past inflated claims in their own resume; the audit makes that impossible.
