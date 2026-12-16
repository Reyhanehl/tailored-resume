<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/banner-dark.svg">
  <img src="docs/assets/banner-light.svg" alt="Tailored Resume, one resume per posting, every line defensible in the interview" width="840">
</picture>

<br>

<a href="https://creativecommons.org/licenses/by-nc-nd/4.0/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-license-dark.svg"><img src="docs/assets/badge-license-light.svg" alt="License: CC BY-NC-ND 4.0" height="30"></picture></a>
<a href="prompts/README.md#the-three-axes"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-languages-dark.svg"><img src="docs/assets/badge-languages-light.svg" alt="Languages: English and Persian" height="30"></picture></a>
<a href="prompts/README.md#which-llm-tier"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-works-dark.svg"><img src="docs/assets/badge-works-light.svg" alt="Works with any LLM chat, paid models recommended" height="30"></picture></a>
<a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-status-dark.svg"><img src="docs/assets/badge-status-light.svg" alt="Status: v5.0.0 active" height="30"></picture></a>
<a href="#quick-start"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/assets/badge-setup-dark.svg"><img src="docs/assets/badge-setup-light.svg" alt="Setup: no API key, no install" height="30"></picture></a>

**[⚡ Quick start](#quick-start)** · **[🧭 Which prompt?](prompts/README.md#quick-decision-guide)** · **[✨ Features](#features)** · **[🖥️ Dashboard](#dashboard)** · **[🇮🇷 فارسی](#farsi)**

**[🇮🇷 نسخه‌ی فارسی این صفحه](README.fa.md)**

</div>

---

## 😤 The problem with current AI resume tools

Most AI resume tools have the same three failure modes:

1. **They invent things.** Ask for "10 years of Python experience" (even if you have 2) and they'll write it. The resume looks impressive until the interview, where it collapses.
2. **They produce generic outputs.** Every resume reads like the same five adjectives shuffled. "Results-driven, passionate, dynamic team player." Recruiters can spot AI-written resumes in seconds.
3. **They don't actually tailor.** They take your existing resume, swap a few keywords from the posting, and call it tailored. The bullets, summary, and emphasis are unchanged.

This project is built to fix all three.

---

## 🎯 What this actually does

A carefully designed prompt that turns any LLM into a **resume strategist and writing coach that learns your background through a real conversation**, with three core commitments:

1. **Tailor deeply, not superficially.** Silently extracts the top 15 keywords from the posting, classifies your resume against them, scans five layers of your background for transferable bridges, then rebuilds bullets and summary to surface what actually matters for *this* role.
2. **Learn your real strengths through conversation.** 12 structured questions across 5 stages, adapted to your specific posting and resume. Pushes back when you give vague answers. Uses your actual phrasings and concrete moments in the final resume.
3. **Refuse to exaggerate.** Every claim traces back to something you said or something already in your resume. Honesty Audit runs before delivery. You do the final audit yourself, so you can back up every line in the interview.

It works for any field, any seniority level, any language combination, and produces output calibrated to whichever job market you're targeting.

---

## ⚖️ What makes it different

| Feature | This project | Typical AI resume tools |
|---|:---:|:---:|
| Refuses to exaggerate experience, scope, or metrics | ✅ | ❌ |
| Learns your background through conversation (12 adaptive questions) | ✅ | ❌ |
| Pushes back when your answers are vague | ✅ | ❌ |
| Tailors bullets to the specific posting (not just keywords) | ✅ | Partial |
| Scans 5 layers of your resume for transferable bridges | ✅ | ❌ |
| Cites the exact line from your resume when judging it | ✅ | ❌ |
| Bilingual: English + Persian (فارسی) | ✅ | Rare |
| Persian-aware: natural prose, not English-translated feel | ✅ | ❌ |
| Persian RTL technical rendering that works in Word | ✅ | ❌ |
| Regional calibration (US/UK/EU vs. Iran vs. GCC) | ✅ | ❌ |
| Iranian platform-aware (Jobvision, Jobinja, IranTalent) | ✅ | ❌ |
| Seniority-calibrated page length (entry/mid/senior/exec) | ✅ | ❌ |
| Three bullet frameworks (XYZ/STAR/CAR) by experience level | ✅ | Sometimes |
| Anti-AI-tells: avoids parallel structure, predictable adjectives | ✅ | ❌ |
| Asks for your writing sample to match your voice | ✅ | ❌ |
| Pre-application skill gap snapshot (informational, not advisory) | ✅ | ❌ |
| Post-resume skill plan + STAR interview prep (opt-in) | ✅ | ❌ |
| Reusable Background Profile: interview once, reuse for every next posting | ✅ | ❌ |
| Offline visual dashboard for the result (included) | ✅ | ❌ |
| Quick Rewrite: one message of short questions when you're short on time | ✅ | ❌ |
| Optional Quick Fix Mode for already-strong resumes | ✅ | ❌ |
| Catches underselling too, not just exaggeration | ✅ | ❌ |
| Installs as a Claude skill (loads only the parts it needs) | ✅ | ❌ |
| Free, no API key, works in any LLM chat | ✅ | Many paid |

---

<a id="quick-start"></a>
## ⚡ Quick start

**In a hurry?** English industry job → [`prompts/master-prompt-en-full.md`](prompts/master-prompt-en-full.md); Persian → [`prompts/master-prompt-fa-full.md`](prompts/master-prompt-fa-full.md). Paste into a fresh chat and follow along.

<a id="which-prompt"></a>
### Step 1: Pick the right prompt for your situation

This project ships **path-specific prompts** (recommended) and a **universal prompt** (the all-in-one fallback). Path-specific files are smaller and reduce the risk of free-tier and Pro LLMs hitting context limits mid-conversation. Every prompt also has a **compressed variant** for when even the path-specific file is too long for your LLM.

Pick by three things: **resume language**, **role type** (industry job vs PhD/academic application), and **how much help** you need. This flowchart and the table below both land on the same files:

```mermaid
flowchart TD
    S{"What are you applying for?"} -->|"A normal industry job"| L{"Resume language?"}
    S -->|"A PhD, postdoc, or faculty role"| AC{"CV language?"}
    L -->|"English"| LE{"How much help?"}
    L -->|"Persian"| LP{"How much help?"}
    LE -->|"Full or quick rewrite"| ENF["master-prompt-en-full.md"]
    LE -->|"Quick edits"| ENQ["master-prompt-en-quickfix.md"]
    LP -->|"Full or quick rewrite"| FAF["master-prompt-fa-full.md"]
    LP -->|"Quick edits"| FAQ["master-prompt-fa-quickfix.md"]
    AC -->|"English"| ACE["master-prompt-en-academic.md"]
    AC -->|"Persian"| ACP["master-prompt-fa-academic.md"]
```

| Your situation | Use this file |
|---|---|
| 🇺🇸 English industry resume + full guided rewrite | [`prompts/master-prompt-en-full.md`](prompts/master-prompt-en-full.md) |
| 🇺🇸 English industry resume + quick edits to existing resume | [`prompts/master-prompt-en-quickfix.md`](prompts/master-prompt-en-quickfix.md) |
| 🇮🇷 Persian industry resume + full guided rewrite | [`prompts/master-prompt-fa-full.md`](prompts/master-prompt-fa-full.md) |
| 🇮🇷 Persian industry resume + quick edits to existing resume | [`prompts/master-prompt-fa-quickfix.md`](prompts/master-prompt-fa-quickfix.md) |
| 🎓 PhD / postdoc / faculty application, CV in English | [`prompts/master-prompt-en-academic.md`](prompts/master-prompt-en-academic.md) |
| 🎓 PhD / postdoc / faculty application, CV in Persian | [`prompts/master-prompt-fa-academic.md`](prompts/master-prompt-fa-academic.md) |
| 🤷 Not sure / want everything in one file | [`prompts/master-prompt.md`](prompts/master-prompt.md) (universal) |

> 🎓 **A note on the academic path (`*-academic`).** The academic CV workflow is **newer and far less battle-tested than the industry path.** It has been developed and validated primarily against a **single case study**, and has not yet been refined or tested to the depth of the industry-focused workflows. Treat its output with extra caution: review every section carefully, and have the result checked by an advisor or someone in your field before relying on it for a real academic application. If you use it, your feedback is especially valuable; see [Contribute](#contribute).

**Compressed variants:** every file above has a `-compressed` twin in [`prompts/compressed/`](prompts/compressed/) (e.g. `compressed/master-prompt-en-full-compressed.md`) at roughly a fifth to a quarter of the length. Use the compressed twin if the full prompt is too long for your LLM to hold reliably, that is, if it starts forgetting earlier instructions partway through. If the full prompt works fine, prefer it; the examples it contains help the LLM apply the rules well. See [`prompts/README.md`](prompts/README.md) for the full list and guidance.

<details>
<summary><b>📌 Notes on choosing (click to expand)</b></summary>
<br>

- Conversation language doesn't change which file to use; pick by **resume output language and market**. A Persian-speaker writing an English resume for a Canadian job uses `en-full` or `en-quickfix`. The prompt still handles Persian-language conversation.
- **Industry vs academic:** an academic CV (PhD, postdoc, research, faculty) is a genuinely different document: different sections, different length, references handled differently. If you open an industry prompt with an academic posting, it will notice and point you to the academic file.
- **Full Rewrite Journey** (~20 to 40 min) is recommended if your current resume needs substantial improvement or if you have less than 5 years of experience. It runs a 12-question discovery interview.
- **Quick Rewrite** (~10 to 20 min) is for an industry resume that undersells you when you don't have time for the full interview: one message with a few short questions per role, answered all at once, then a full new resume. Less depth than the full journey; it is only as strong as your answers.
- **Quick Fix Mode** (~5 to 10 min) is recommended if your industry resume is already strong and you just need targeted edits. Academic CVs are full-process only.
- If unsure, default to Full Rewrite.

</details>

### Step 2: Open a fresh chat and paste

1. **Open a fresh chat** with your preferred LLM: [Claude](https://claude.ai) · [ChatGPT](https://chat.openai.com) · [Gemini](https://gemini.google.com). Free tiers work, but **paid models (e.g. Claude Opus or the Fable tier, paid ChatGPT/Gemini) generally produce noticeably higher-quality results.** On a free model: prefer the path-specific prompt over the universal one, and the standard version over the compressed one; switch to the compressed twin only if you hit context limits or the standard version misbehaves. See [`prompts/README.md`](prompts/README.md).
2. **Copy the entire content** of your chosen prompt file and paste as your first message.
3. **When asked, paste your job posting and current resume.** Answer the discovery interview honestly and with detail (short answers produce generic resumes).
4. **Receive your tailored resume** plus an optional skill plan + interview prep guide.

> ⚠️ **Important: use a fresh chat session** with no other system prompts or custom instructions active. Custom GPTs, Claude Projects, or Gemini Gems with their own rules will interfere with this prompt's behavior. Open a regular chat and paste this prompt as turn 1.

### Or: install it as a Claude skill

If you use Claude, you can install the whole system once as a **skill** instead of pasting a prompt each time. The skill holds the same rules, built from the same modules, but loads each part only when its step comes up, so even long sessions stay within the model's memory. It covers every path (full rewrite, quick rewrite, quick fix, academic CV) and both languages.

- **Claude apps (web and desktop):** download `tailored-resume.zip` from the repository's latest release, turn on code execution ("Create and edit files") in Claude's settings, then add the zip in the Skills area (on current layouts: Plugins, then Add, then Upload skill). Then just ask Claude to tailor your resume.
- **Claude Code:** copy the folder [`skills/tailored-resume/`](skills/tailored-resume/) into your personal skills folder (`~/.claude/skills/`). No restart needed.

Other AI tools keep using the paste-in prompts above; they hold exactly the same rules.

## ⚠️ Before you send anything

**Always review the final output yourself.** Expect a few back-and-forth iterations with your AI assistant to refine wording, fix awkward phrasing, and correct mistakes; the first generated draft is never ready to submit as-is. **You are responsible for verifying the accuracy of the final content:** any AI model can make mistakes or hallucinate, and inaccurate or incomplete information you provide will produce errors in the resume. The prompt's Honesty Audit checks consistency, not real-world truth, and it tells you the same thing.


---

<a id="dashboard"></a>
## 🖥️ The dashboard: see your result properly

The repo includes a **local, offline visual dashboard**: open [`dashboard/index.html`](dashboard/index.html) in any browser (double-click, nothing to install), paste the LLM's final output, and see your resume rendered as a real page next to the analysis that came with it.

> 📥 **How to open it:** clicking `index.html` on GitHub only shows its code, GitHub does not run web pages. To use the dashboard, download it first: on the repo's main page use the green **Code → Download ZIP** (or the file's **Download raw file** button), then double-click `index.html` to open it in your browser. It runs fully offline, so your resume never leaves your computer.

<div align="center">
<img src="docs/assets/dashboard-preview.svg" alt="Dashboard preview: rendered resume page next to keyword, gap, and interview-talking-point cards" width="840">
</div>

- 📄 **Real resume layout**: name-first header, professional title line, clean sections; one-click **PDF and Word (.doc)** export, both auto-named from the Tailoring Report's suggested filename
- 🟢 **Keyword coverage** from the Tailoring Report, shown as chips
- 🟠 **Gaps remaining**: what to prepare for the interview, not fabricate
- 💬 **Interview talking points** parsed from your report
- 🇮🇷 **Full Persian support**: automatic RTL rendering (centered header, right-aligned body), bilingual UI
- 🔒 **100% offline**: one self-contained file, zero network requests; your resume never leaves your computer

See [`dashboard/README.md`](dashboard/README.md) for details.

---

<a id="features"></a>
## ✨ Features in detail

<details>
<summary><b>🔍 Tailoring &amp; analysis</b></summary>
<br>

- **Silent keyword extraction.** Pulls the top 15 keywords from the posting, ranked by frequency, prominence (title/required vs. nice-to-have), and specificity. Used as the targeting criteria for the rewrite.
- **Evidence-quoting analysis.** For each keyword, classifies your resume as *present / weak / missing*, and cites the exact line that justified the call. No vague judgments.
- **Counter-evidence scan.** Before declaring any industry or domain gap, scans five layers of your resume: role titles, company names, client/project descriptions, coursework/certifications, languages/interests. Surfaces transferable bridges instead of writing them off.
- **Domain-term protection.** Distinguishes legitimate field terminology ("microservices architecture", "stakeholder management", "persona analysis") from empty self-praise ("results-driven", "synergistic"). Keeps the first, replaces the second.
- **Vague-posting handling.** If the posting is too thin to tailor against, offers three options: provide a reference posting for inspiration, run a web search for similar roles, or continue with what's available.

</details>

<details>
<summary><b>🎤 Discovery interview (Full Rewrite path)</b></summary>
<br>

- **12 structured questions in 5 stages.** Foundation (years + role), impact (specific accomplishments), soft skills (feedback received), differentiation (problem-solving approach + honest gap acknowledgment), closing (education + open question).
- **Adaptive customization layer.** Q3, Q4, Q5, Q6, Q8, Q9, Q11 are rewritten to reference *your* posting and *your* resume. Example: instead of "what tools have you used?", asks "the posting mentions Python, FastAPI, PostgreSQL, Kafka, DDD; your resume shows Python and FastAPI; what's your level with the others?"
- **Pushback on vagueness.** When you say "I'm a hardworking team player," it challenges you for a specific moment that demonstrates it.
- **Opening honesty encouragement.** Reassures you about gaps, weaknesses, missing skills, career switches before Q1. Critical for users from cultures where self-promotion feels uncomfortable.
- **Story material capture.** Q3, Q6, Q7, Q8 are designated as story material. Your actual phrasings and concrete moments get woven into the resume, not flattened into generic claims.

</details>

<details>
<summary><b>🛡️ Anti-exaggeration safeguards</b></summary>
<br>

- **Banned-words rulebook (bilingual).** English buzzwords ("results-driven", "hardworking", "team player", "visionary", "spearheaded") and Persian intensifiers («به تنهایی», «از صفر», «من ساختم») are blocked, with specific replacement patterns.
- **Persian humility calibration.** Iranian culture treats overt self-promotion differently than Western culture. The prompt softens ownership claims ("Contributed to a 40% increase alongside the team") while preserving numbers.
- **Honesty Audit.** Before delivery, every claim in the draft resume is traced to either a user answer or an existing resume line. Items that feel stronger than what you said are flagged as ⚠️ "needs confirmation" or 🛑 "risk of overstating", and resolved with you before final delivery.
- **You do the final audit yourself.** Explicit disclaimer: the LLM can only check consistency, not real-world truth. The final responsibility for honesty is yours.
- **Anti-lossy paraphrasing.** Preserves your original specificity. "9 months" stays "9 months", not softened to "less than a year." Single named projects stay singular, not pluralized.
- **Number-sourcing rule.** Every specific number in the output traces to (a) your resume, (b) your answers, (c) a bracketed placeholder, or (d) a ⚠️ flag for confirmation. No invented metrics.

</details>

<details>
<summary><b>✍️ Resume craft</b></summary>
<br>

- **Three bullet frameworks, automatically selected by seniority.** XYZ for entry-level (concise, measured). STAR for senior+ (situation → task → action → result, captures decision-making). CAR for the middle (challenge → action → result).
- **Storytelling at every level.** Bullets carry voice and judgment, not just deliverables. Junior bullets show small-scope thinking ("Noticed inconsistent customer escalations, proposed a tagging system, reduced repeat tickets by 30%"). Senior bullets show strategic approach. Generic "results-driven professional" claims are weak at every level.
- **Senior-level summary craft.** For 7+ years experience, the summary hints at *how* you think (your philosophy, approach, judgment), not just what you delivered.
- **Seniority-calibrated page length.** Entry-level 1 page, mid-level 1 to 2, senior 2 typical, executive 2 to 3. Same rule applies in both languages, research-backed against Iranian platforms (Jobvision says 2 pages standard since 2022) and 2025 Western surveys (51% explicitly prefer 2 pages). Avoids the worst length: 1.5 pages.
- **Summary tone and voice preference.** Before writing your Professional Summary, asks: what tone do you want? Do you have a sample of your own writing to match? Then iterates until you approve. Critical because Summary is the section most likely to feel AI-generated.
- **AI tells avoidance list.** Explicit patterns blocked across summary and bullets: parallel structure overuse, predictable adjective chains, generic transitions ("Furthermore", "Additionally"), compulsive action-verb sentence starts, formal register where casual fits, buzzword soup.

</details>

<details>
<summary><b>🌍 Regional intelligence (Western + Iranian markets)</b></summary>
<br>

**Western markets (US / UK / EU / Canada / Australia):**
- F-pattern recruiter reading optimization
- No photo, no age, no marital status, no home address
- Direct ownership tone ("Drove a 40% increase", "Reduced cost by $2M")
- Single-column for ATS portals, two-column for direct-to-recruiter
- DOCX for ATS, PDF for direct submission
- Date format: "March 2021 to June 2023"

**Iranian market:**
- Mirrored F-pattern (RTL) layout
- Tahoma / Vazirmatn / IRANSans fonts
- Persian/Jalali calendar (فروردین ۱۴۰۲ تا شهریور ۱۴۰۳)
- Optional photo (most companies expect; default is to include)
- Conditional personal details (only if posting explicitly requires age/marital status)
- Humility framing with numbers preserved
- Header centered, body right-aligned

**Persian-specific language work (the hardest part):**
- **Translation test:** keeps English technical terms when Iranian professionals use them in workplace conversation (leverage stays "leverage", not «اهرم»; liquidation engine stays "liquidation engine", not «موتور تسویه»).
- **Natural Persian prose section.** Addresses the "translated from English" feel that AI Persian typically has. Five specific rhythm patterns to avoid: parallel-structure with noun-form verbs, formal register where casual fits, English-syntax mirroring, predictable summary openers, اضافه construction overuse.
- **Persian/English balance metric.** If a Persian sentence is >40% English, simplifies the Persian sentence *structure* rather than translating technical terms.
- **RTL technical rendering.** Paragraph `bidirectional: true` + run-level `rightToLeft: true` + U+200F (RLM) prefix on every Persian paragraph. Without this, mixed-script bullets visually break in Word.

**Iranian platform-specific submission:**
- **Jobvision:** profile fields ARE the resume (auto-rendered PDF). Optimizes for the structured form, not a separate upload.
- **Jobinja:** structured profile primary, cover letter field prominent.
- **IranTalent:** both profile and PDF need tailoring.
- **Karboom / E-Estekhdam / smaller:** asks user which platform, adapts.
- **Direct to company:** polished Persian RTL DOCX or PDF.

</details>

<details>
<summary><b>✅ Pre-Generation Audit (the architectural backbone)</b></summary>
<br>

Before any resume is generated, a mandatory pre-flight checklist runs, covering:

1. Header order (your name leads, with the posting's target role as a smaller professional-title line beneath it, then contact)
2. Tailoring discipline + seniority-calibrated page length
3. Seniority content calibration (don't write a CTO resume for a mid-level role)
4. Keyword mirror (every bullet reflects at least one posting keyword)
5. Interactive steps verification (Template Choice, Summary tone, Resume language all asked)
6. Persian/RTL check (translation, intensifiers, rendering, alignment, prose rhythm)
7. AI tells check (parallel structure, predictable phrasing, buzzword soup)
8. Storytelling check (interview material reaches the resume; doesn't get flattened)
9. Honesty pass (Module 05 audit complete, all flags resolved)
10. Post-coaching offer reminder

Any failed check stops generation until fixed. This is the structural fix for "rules buried deep in a long prompt get skipped at execution time."

</details>

<details>
<summary><b>🛤️ Three paths: Full Rewrite, Quick Rewrite, Quick Fix</b></summary>
<br>

**Full Rewrite Journey** (20 to 40 minutes, recommended)
- Phase 1: intake + analysis + Gap Visibility snapshot
- Phase 2: 12-question discovery interview
- Phase 3: generation with audit + template choice + summary iteration + honesty pass
- Phase 4 (optional): post-resume coaching

**Quick Rewrite** (10 to 20 minutes, when time is short)
- Phase 1 as above
- Phase 2: one message with a few short questions per role (what was yours, one result, the tools you used), answered all at once
- Phase 3 as above: a full new resume, with every audit

**Quick Fix Mode** (5 to 10 minutes, alternative)
- Structured 7-section edit report on your existing resume
- Each suggestion includes location, current text, ready-to-paste replacement, ⚠️ confirmation flag, why
- Same anti-exaggeration rules, same regional calibration, faster path

</details>

<details>
<summary><b>🧾 Background Profile: interview once, reuse everywhere</b></summary>
<br>

- At the end of a session, the prompt offers a structured **Background Profile** export: your skills tagged `[demonstrated]` / `[claimed]` / `[familiar]`, a story bank of the concrete moments you shared, and a record of this application.
- Save it as a local file. At the start of your next session, paste it right after the prompt.
- You then choose: a **short delta interview** (only what's new or different for the new posting) or a fresh full interview, your call each time.
- Works with Quick Fix sessions too.

</details>

<details>
<summary><b>📊 Gap Visibility: pre-application skill snapshot</b></summary>
<br>

Before you commit to tailoring, surfaces the hard-skill gaps from the keyword analysis as a quick informational snapshot:

| Skill | Priority | Time to baseline | Demonstration path |
|---|---|---|---|
| Skill X | 🔴 Must-have | ~4 to 6 weeks | Project / coursework |
| Skill Y | 🟡 Nice-to-have | ~2 weeks | Small portfolio piece |
| Skill Z | 🟢 Implied | ~3 weeks | Self-study + project |

**Strictly informational.** Never says "don't apply" or "you're not ready." Acknowledges that applying with partial gaps is normal and often works. You can proceed to tailoring directly, or preview the detailed skill plan (Module 09 Part A) first. Either path continues to the resume.

</details>

<details>
<summary><b>🎓 Post-resume coaching (opt-in after delivery)</b></summary>
<br>

If you accept the offer at the end:

**Part A: Skill Improvement Plan**
- 5 to 7 gaps tagged 🔴 Must-have / 🟡 Nice-to-have / 🟢 Implied
- Realistic time investment per gap, quick path to baseline, demonstration option
- Mandatory disclaimer: AI cannot verify course/cert/mentor quality. You must research before spending money.

**Part B: Interview Preparation**
- STAR breakdowns for your 5 strongest bullets, with likely follow-up questions
- Gap-bridging scripts: FULL ready-to-deliver text (not abstract advice like "acknowledge the gap")
- 3 to 5 thoughtful questions to ask the interviewer, final prep checklist, reality-check paragraph

Optional cover letter help is included, with a mandatory disclaimer: the rulebook is built for resumes, not letters, so any drafted letter is a first draft to have reviewed by a trusted human (for academic applications: a professor or advisor in your field).

</details>

<details>
<summary><b>📦 Output and tailoring report</b></summary>
<br>

After generation, delivers:

1. **The tailored resume** in your chosen format (markdown, schematic Word draft, your template, or a fresh structure)
2. **A Tailoring Report**: keywords embedded (and where), gaps remaining (for interview prep), top 3 interview talking points
3. **Optional post-coaching offer** for the skill plan and interview prep

- **What the v5 resume structure looks like:** a name-first header with the posting's target-role title beneath it and one contact line; a 1 to 3 line role intro under each job; bullets opening with bold labels of 1 to 3 words that mirror posting keywords; skills split into Professional + Technical (flat or categorized, your choice at Template Choice).

Paste it all into the [dashboard](dashboard/index.html) to see it rendered visually.

</details>

---

## 🔄 How it works (the flow)

```mermaid
flowchart TD
    A["Phase 0: Language setup, English or Persian"] --> B["Phase 1: Intake, your job posting and current resume"]
    B --> C["Silent analysis: top keywords, evidence-quoted comparison to your resume, five-layer counter-evidence scan, skill-gap snapshot"]
    C --> D{"Choose your path"}
    D -->|"Resume needs real work"| E["Phase 2: Discovery interview, 12 adaptive questions with pushback on vague answers"]
    D -->|"Short on time, resume undersells you"| Q["Quick Rewrite: one message of short questions per role, answered at once"]
    D -->|"Resume is already close"| F["Quick Fix: targeted edit report, same rules, no interview"]
    E --> G["Phase 3: Generation, mandatory pre-flight checklist runs first"]
    Q --> G
    G --> H["Tailored resume, plus Honesty Audit, plus Tailoring Report"]
    F --> H
    H --> I{"Want coaching?"}
    I -->|"Opt in"| J["Phase 4: Skill improvement plan, plus interview preparation"]
    I -->|"Done"| K["Finished"]
    J --> K
```

For the design rationale behind each phase, see [`docs/how-it-works.md`](docs/how-it-works.md).

---

## 👥 Use cases

**Especially good for:**
- 🔀 **Career changers** presenting transferable skills honestly (the 5-layer counter-evidence scan was built for exactly this)
- 🌱 **Junior candidates** who don't have flashy metrics to inflate (the storytelling-at-every-level principle makes small moments memorable)
- 📉 **Senior candidates applying down-level** (down-calibration guardrail trims brag-heavy framing without hiding seniority)
- 🌏 **Iranian professionals applying internationally** (or vice versa): interview in Persian, output in English, or any combination
- 😅 **Anyone who's been caught in an interview** defending a claim from a previous AI-written resume
- 💬 **People who hate writing about themselves**: the structured interview makes it feel like a conversation, not a blank page
- 🗂️ **Multi-role applicants**: quickly generate tailored versions for different postings without losing voice

**Not designed for:**
- Generating fake or exaggerated content (the prompt actively refuses)
- Replacing a human career coach for executive transitions over $300K
- Highly specialized contexts (federal/government applications, security clearance documents); adapt at your discretion

---

## 📄 Examples

> See [`docs/examples.md`](docs/examples.md) for real (anonymized) test sessions, what the prompt kept, adjusted, and cut, and why. For a visual demo right now, open the [dashboard](dashboard/index.html) and press "Load sample". If you'd like to contribute an example, see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## 🚧 Project status

**Active development, v5.0.0.** The recommended path-specific prompts are stable and current; formal structured testing (Test 3) is the next milestone. Three alternative single-file architectures (V4-Lean / V4-Compressed / V4-Restated) are also included for users whose LLM struggles with long prompts, see [`prompts/README.md`](prompts/README.md). Current test status is in [`docs/testing-status.md`](docs/testing-status.md); what's planned next is in [`ROADMAP.md`](ROADMAP.md).

**Maturity by path.** The **industry** workflows (full rewrite and quick fix, English and Persian) are the most developed and tested part of the project. The **academic** workflows (`*-academic`) are earlier-stage: built and validated primarily against a single case study, not yet refined or tested to the same depth. If you are applying academically, review the output carefully and have it checked by an advisor before you rely on it. Improving the academic path is one of the most useful ways to contribute (see below).

This is a personal project maintained by a small team. Issue reports, test feedback, and translations are welcome.

---

## 🤝 Contribute

This project benefits enormously from real-world testing. If you used it:

- ⭐ **Star the repo** if it was useful
- 📝 **[Take the tester survey](https://forms.gle/gkgyeaaL9TxbAXBCA)** to share your test feedback: fastest channel, a structured 15-question Google Form, takes 5 to 10 minutes (Persian speakers: the [Porsline version](https://survey.porsline.ir/s/fThG3cXG); or open a [GitHub issue](.github/ISSUE_TEMPLATE/test_feedback.md))
- 🎓 **Help mature the academic path**: it is the least-tested part of the project. If you have run it for a real PhD/postdoc/faculty application, or you know academic-CV conventions in your field or country, please [open an issue](.github/ISSUE_TEMPLATE/bug_report.md) with what was off, [suggest a change](.github/ISSUE_TEMPLATE/feature_request.md), or send a pull request. Field-specific and country-specific input is exactly what it needs.
- 🌍 **[Help translate to another language](CONTRIBUTING.md#translations)**: adding a language is a major contribution
- 🐛 **[Report bugs or weird behavior](.github/ISSUE_TEMPLATE/bug_report.md)**
- 💡 **[Suggest features](.github/ISSUE_TEMPLATE/feature_request.md)**

See [CONTRIBUTING.md](CONTRIBUTING.md) for full guidelines. Contributions follow the usual GitHub flow: open an issue to discuss, or fork and submit a pull request.

---

## 📜 License

[CC BY-NC-ND 4.0](LICENSE): share with attribution, no commercial use, no modified redistributions. Provided "as is" with no warranty. For full terms see the [LICENSE file](LICENSE).

**In practice this means:**
- ✅ You can use this prompt for your own job applications, free
- ✅ You can share the prompt with friends, on social media, in articles
- ✅ Educators can teach with it; bloggers can reference it
- ❌ You cannot repackage it as a paid product
- ❌ You cannot publish modified versions elsewhere (contribute via pull requests instead)

For commercial use, translations, or other uses beyond the license, see [CONTACT.md](CONTACT.md) to request permission.

---

## 🙏 Acknowledgments

Built iteratively from real test feedback over many iterations. Special thanks to the testers who broke earlier versions and made each subsequent version more honest, more tailored, and more human-sounding.

---

<a id="farsi"></a>
## 🇮🇷 فارسی

این پروژه یک **سیستم تخصصی متناسب‌سازی رزومه** است: برای هر آگهی شغلی یک رزومه‌ی مخصوص همان آگهی، به‌جای یک رزومه‌ی عمومی برای همه‌ی آگهی‌ها. و تضمینش این است که هیچ‌چیزی خارج از تجربه‌ی واقعی‌ات وارد رزومه نمی‌شود، تا پشت هر خطش توی مصاحبه بتوانی بایستی.

### چیزی که این رو از بقیه‌ی ابزارهای AI رزومه متمایز می‌کنه

- **مصاحبه‌ی اکتشاف ۱۲ سؤالی** که با آگهی شغل و رزومه‌ی فعلی تو تطبیق داده می‌شه و وقتی جواب‌هات کلی و بی‌محتوا بشن، باهات بحث می‌کنه و چالشت می‌کشه
- **تطبیق عمیق با آگهی**: استخراج خاموش ۱۵ کلیدواژه‌ی برتر، مقایسه‌ی شواهد-محور با رزومه‌ات (نقل دقیق خط منبع)، اسکن ۵ لایه‌ای برای پل‌های قابل انتقال
- **حساب‌رسی صداقت** قبل از تحویل: هر ادعا به پاسخ تو یا خط رزومه‌ی موجودت ردیابی می‌شه
- **پیشگیری از حس ترجمه‌ی AI در فارسی**: پنج الگوی ریتمی مشخص که فارسی AI رو لو می‌ده و باید اجتناب بشن
- **هماهنگی با پلتفرم‌های ایرانی**: جاب‌ویژن، جابینجا، ایران‌تلنت، کاربوم؛ هر کدوم نیاز متفاوتی دارن
- **تنظیمات RTL فنی** که توی Word و فرمت‌های ترکیبی فارسی-انگلیسی واقعاً درست رندر می‌شن
- **داشبورد آفلاین**: خروجی چت رو توی [`dashboard/index.html`](dashboard/index.html) پیست کن تا رزومه رو به شکل واقعی، کنار نقشه‌ی کلیدواژه‌ها و نکته‌های مصاحبه ببینی؛ کاملاً آفلاین، رزومه‌ت از کامپیوترت خارج نمی‌شه
- **طول رزومه بر اساس سنیوریتی**: تازه‌کار ۱ صفحه، میان‌رده ۱-۲، ارشد ۲، مدیر ۲-۳ (هم فارسی هم انگلیسی)
- **عبارات ممنوع به‌صورت دوزبانه**: انگلیسی (results-driven، hardworking) + فارسی («به تنهایی»، «از صفر»، «من ساختم»)
- **چارچوب‌های نوشتن بولت** بر اساس سطح تجربه (XYZ، STAR، CAR)
- **داستان‌سرایی در همه‌ی سطوح**: نه فقط ارشدها؛ جونیورها هم می‌تونن با نشون دادن طرز فکر در مقیاس کوچک متمایز بشن
- **پروفایل پیشینه (Background Profile)** , یه بار مصاحبه بده، خروجی پروفایل رو ذخیره کن؛ دفعه‌ی بعد فقط تفاوت‌ها پرسیده می‌شه، نه دوباره کل مصاحبه
- **مرحله‌ی نمایش شکاف‌های مهارتی** قبل از اقدام (اطلاعاتی، نه توصیه‌گر؛ هیچ‌وقت نمی‌گه «اقدام نکن»)
- **برنامه‌ی توسعه‌ی مهارت + آمادگی مصاحبه** بعد از تحویل رزومه (اختیاری)

### شروع سریع

۱. یه چت **کاملاً تازه** با Claude، ChatGPT، یا Gemini باز کن
۲. فایل مخصوص مسیرت رو انتخاب کن, برای رزومه‌ی فارسی معمولاً [`prompts/master-prompt-fa-full.md`](prompts/master-prompt-fa-full.md) (بازنویسی کامل) یا [`prompts/master-prompt-fa-quickfix.md`](prompts/master-prompt-fa-quickfix.md) (ویرایش سریع), متن کاملش رو کپی کن و توی چت پیست کن. راهنمای کامل انتخاب: [`prompts/README.md`](prompts/README.md). (فایل همه‌کاره‌ی [`prompts/master-prompt.md`](prompts/master-prompt.md) هم هست، ولی خیلی بلندتره و روی مدل‌های رایگان ممکنه جا نشه.)
۳. آگهی شغل و رزومه‌ی فعلیت رو وقتی پرسید بفرست
۴. به سؤال‌های مصاحبه‌ی اکتشاف صادقانه جواب بده
۵. رزومه‌ی متناسب‌سازی‌شده رو دریافت کن (و اگه خواستی، برنامه‌ی توسعه‌ی مهارت و آمادگی مصاحبه, کاملاً اختیاریه)

برای CV آکادمیک (PhD، پست‌داک، هیئت علمی): [`prompts/master-prompt-fa-academic.md`](prompts/master-prompt-fa-academic.md). هر فایل هم یه نسخه‌ی فشرده توی [`prompts/compressed/`](prompts/compressed/) داره، برای وقتی که مدلت پرامپت بلند رو کامل نگه نمی‌داره.

⚠️ **مهم:** حتماً یه چت معمولی و خالی باز کن. Custom GPT، Claude Project، یا Gemini Gem نباید فعال باشن، وگرنه با پرامپت تداخل می‌کنن.

برای مشارکت، گزارش باگ، یا درخواست فیچر، فایل [CONTRIBUTING.md](CONTRIBUTING.md) رو ببین. برای استفاده‌های فراتر از مجوز (کاربرد تجاری، ترجمه، یا انتشار نسخه‌های تغییریافته)، به [CONTACT.md](CONTACT.md) مراجعه کن.

---

<div align="center">

**If this helped you land an interview you could actually walk into with confidence, ⭐ star the repo so others find it.**

Built by **Reyhaneh Laam** · [GitHub](https://github.com/Reyhanehl) · [LinkedIn](https://www.linkedin.com/in/reyhaneh-l)

</div>
