# Changelog

All notable changes to Tailored Resume are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Changed
- **New tagline, chosen by the owner.** English: "Every job gets its own resume. Every line stays true." Persian: «هر آگهی رزومه‌ی خودش رو می‌گیره و هیچ خطش بی‌پشتوانه نیست». It replaces "One resume per posting. Every line defensible in the interview." and its Persian line, which read like a translation. Updated in the README banner (light and dark), the banner's alt text in both READMEs and the Persian summary in README.md.

## [5.1.0] - 2026-12-21

### Added (lessons from a real tailoring session, 2026-12-16)
Triggered by lessons from real use of the system. Every rule is written generally, with no personal details.
- **Quick Rewrite, a third path at the Depth Choice.** One message with three short questions per role (what was yours, one result, the tools used), a question about the posting's missing keywords and two optional closing questions, answered all at once, then a full new resume with every audit. For a resume that undersells the user when there is no time for the full interview; the option text says when to choose it and what it trades away. Industry resumes, in the full and universal prompts (Modules 00, 01, 06).
- **Honesty now runs both ways.** A new 🔼 Undersold status and underselling check, an ownership probe in the interview ("which part was yours?") and a printed checklist line (Modules 00, 01, 05). The Persian humility calibration now says "modest, never false": solo work is never turned into team work (Module 04B).
- **Status words, metric names, tools being learned.** Designed is not ran, proposed is not implemented, in design is not launched, enrolled is not admitted; a metric name only where the user defined, tracked or designed for it, never with an implied value; a new [learning] tag, with "(familiar)" only once the user can explain the tool, and a readiness list for a tool the user plans to learn before an interview (Modules 03, 05, 10).
- **Market terms that change meaning.** Tables in Modules 04A and 04B for Persian market terms such as «ریتارگتینگ» and «کمپین ۳۶۰», which mean something narrower in English CRM language.
- **Summary rules.** No employer names or bullet repeats in the summary; soft skills only through what the user did; one optional closing line in the user's own voice, placed last for senior roles; a new highlights format (Format B); 2 or 3 drafts to choose from before the rest of the resume is built (Module 07).
- **Tense by status; AI-assisted work.** Tense follows each piece of work (finished, ongoing, planned), not only the role. AI-assisted work is written as the user's own ("built through AI-assisted development"), never as "only directed" (Module 03).
- **Private things stay private; the user's own edits win.** An optional intake item for confidential details feeds a do-not-disclose list. When the user sends back an edited version, their cuts stay out and their additions stay in, in every later version (Modules 00, 06). The Background Profile gains "Do not disclose" and "Standing decisions" sections, and a returning user's resume is written fresh from their facts, not edited from an earlier tailored version (Modules 06, 10).
- **Application letters with a length limit.** For online forms such as an Iranian «انگیزه‌نامه» field: ask for the limit, write just under it and state the count, write in the form's language, and, if the user is open to another role, say so in one confident sentence (Module 09).
- **Claude skill.** `build.py` now also generates one skill, `skills/tailored-resume/`: SKILL.md holds the orchestrator, the other modules are reference files read only when their step comes up, and the Word templates are bundled as assets. `build.py --check` covers it, and `python build.py --zip` packages `dist/tailored-resume.zip` for upload (a release download; zip files are git-ignored). Install steps in both READMEs and the FAQ.
- **Automatic checks and skill release.** Two GitHub workflows, both using only GitHub's own tools with the checkout step pinned to an exact commit. `check.yml` runs `build.py --check` on every push and pull request (read-only), so a stale generated file can never sit on the main branch. `release-skill.yml` runs when a version tag such as `v5.1.0` is pushed: it stops unless CHANGELOG.md has a section for that exact version, stops if anything is out of date, packages the zip, and creates that version's GitHub release with the CHANGELOG section as its notes and `tailored-resume.zip` attached; only this job can write to the repository. New `build.py --release-notes vX.Y.Z` prints a version's section and fails if it is missing. A new `.gitattributes` marks the generated prompts and the skill folder as generated, so GitHub collapses them in change views and leaves them out of language statistics, and `SKILL.md` now opens with a "generated, do not edit" note.
- Not added, by the owner's decision: a match report with percentages and interview-chance estimates. Outcome predictions stay forbidden.

### Removed
- **The styleB pair is retired.** `modules/00_master_orchestrator_styleB.md` and `modules/07_output_format_styleB.md` were reference-only copies in no build recipe; keeping them in step by hand kept failing (they drifted again within this release), so they are deleted, dropped from `build.py`, and removed from the module counts and tables in `modules/README.md` and both how-it-works guides (14 modules now). The short imperative audit style they mirrored still lives inside the frozen test variant `v4-lean.md`; the testing-status docs say so.

### Removed (tester surveys, 2026-12-21)
- **No more surveys: feedback works like any open-source project.** The owner decided the project does not need a survey. Removed: the English Google Form and the Persian Porsline form links everywhere (both READMEs, CONTRIBUTING, the FAQ, the testing guide, both test protocols, Testing status, the issue chooser), and the two reference copies of the survey questions (`testing/tester-survey-en.md`, `-fa.md`). The Test Feedback issue form is no longer a 15-question questionnaire: it asks what the tester used (AI tool, prompt file or skill, languages, path), what worked, what went wrong (with the AI's exact line where possible) and any suggestions, with a reminder to remove personal details since issues are public. Two survey changes from July that were still unreleased (a new Q11 and the move to a Google Form) are dropped from this section with it. Owner step outside the repository: close or delete the Google Form and the Porsline form.

### Removed (V4 alternative prompts, 2026-12-21)
- **The three V4 prompts are gone** (`prompts/alternative-architectures/`: `v4-lean.md`, `v4-restated.md`, `v4-compressed.md`, the maintainer notes for the compressed one, and the folder's two READMEs). The owner decided they were no longer worth keeping: the module-built prompts do everything they did and stay current, while the V4 files were frozen at v5.0.0 and missed every later rule. They were kept only for a Test 3 architecture comparison that never ran and would no longer be fair. Also removed: the V4 question in the FAQ, the V4 sentence in both READMEs' project status, the alternative-architectures sections and table rows in the prompts guide (now 14 prompt files), the V4 variant sections and test-plan items in Testing status, the V4 track (old section 6) in the Test 3 protocol (Anonymization and Minimal viable Test 3 are now sections 6 and 7), the V4 pointer in the testing guide, and the V4 file names in the bug and test-feedback forms. Kept as history: the V4 craft improvements (now part of the current prompts), the record of the informal Gemini test that used V4-Compressed, and older changelog entries. Git history keeps the files.

### Changed (skill for any tool, retired feature names, 2026-12-21)
- **The skill is no longer Claude-only.** Claude, ChatGPT and Codex, the Gemini app and Gemini CLI, GitHub Copilot and others now load skills in the same open Agent Skills format. The skill text no longer says "packaged for Claude", and `build.py --zip` leaves hidden files out of the zip, which the Gemini app refuses. The Gemini app does accept the Word templates, so one zip serves every tool; ChatGPT takes it as an upload (Business, Enterprise, Healthcare and Edu plans), while Codex, Gemini CLI and Copilot read the folder. A build check enforces the format's name rules. Both READMEs keep the install section short, as popular skill repositories do: one line for chat apps (upload the zip from the latest release, with links to the Claude and ChatGPT help pages) and one for coding agents (ask the agent to install the skill from the repository link, or run `npx skills add Reyhanehl/tailored-resume`). The step-by-step for each tool sits in a fold-out section, with a note that only Claude has been tested and the other steps come from each tool's official documentation (checked on 2026-12-21). The FAQ says the same.
- **Retired feature names removed.** OpenAI retired Custom GPTs on 2026-12-11 (some Enterprise and FedRAMP workspaces keep them until 2027-02-28), and Google is replacing Gemini Gems with skills (Gems removed on 2026-12-17), both per their help pages, checked on 2026-12-21. The fresh-chat warnings, FAQ, How it works, the modules guide, the universal prompt's header and both test plans now name Claude and ChatGPT Projects, Gemini skills or "similar features of other tools"; the modules guide's Custom GPT and Gem sections became one "ChatGPT Project" section.

### Fixed (completeness pass after today's changes, 2026-12-21)
- **Every file checked against today's changes; the misses are fixed.** The Persian FAQ still said the analysis ran «بی‌صدا»; it no longer does. The follow-up cap stays in the prompts and the skill only; the READMEs and docs do not describe it (owner decision). The fresh-chat warnings in both READMEs now name "similar features of other tools" too, and both test plans accept any other assistant testers use. The 14 paste-in prompt files (full and compressed) still told users to paste them into "Claude / ChatGPT / Gemini" in their hand-kept headers; they now say any AI chat assistant. Checked and left as they are: "silently" where it means something else ("silently weakened a claim", "calculated silently but never shown"), the FAQ line that most AI tools write Persian like a translation (the 2026-12-21 research still supports it), and the old prompts in `prompts/archive/`, kept as history.

### Changed (interview follow-ups and wording, 2026-12-21)
- **At most two follow-ups per point.** The interview asked a follow-up for a thin or overstated answer and did not move on, with no limit, so it could stay stuck on one question. Now: one follow-up, a second only when a real ambiguity is left that stops a defensible bullet (what the user personally did, where a number comes from), naming what is unclear; then it moves on and writes only what the answers support. "I don't know" closes the point, and the same thing is never asked again in other words. In Module 01, its compressed twin, the academic interview (both versions) and the orchestrator. Quick Rewrite keeps its own limit (one message, at most three questions).
- **Keywords: as many as the posting has, at most 20, instead of a fixed 15.** A fixed count padded short postings with generic words (which then crowded the resume) and cut off the 16th keyword of a dense one even when it mattered. Phase 1 now takes every must-have (listed as required, named in the title, or repeated), up to five nice-to-haves (including Persian «مزیت محسوب می‌شود»), at most 20 in all, and never pads to a number; generic words, boilerplate and benefits are never keywords. Above 20, the rest are named once in the brief as lower priority. The brief shows must-haves and nice-to-haves apart, and a nice-to-have the user lacks is never forced into the resume. In Module 06 (rule and both brief formats), its compressed twin, Quick Fix (must-haves first), the keyword density check in the orchestrator, both READMEs and How it works. The 20 and 5 are a design judgment (room on a resume, no stuffing), not a figure from research.
- **"Silently" dropped from the docs.** "Silently extracts the top 15 keywords" read as "secretly". The analysis only skips narrating its steps; its results show in the brief, the gap snapshot and the Tailoring Report. The adverb and the Persian «خاموش» and «بی‌سروصدا» are gone from both READMEs, the flowcharts, How it works and the FAQ. The module's own "do not narrate the steps" instruction stays.

### Removed (offline dashboard, 2026-12-21)
- **The offline dashboard is gone.** The owner decided the project no longer needs it. Removed: the `dashboard/` folder (`index.html` and its two READMEs), the preview image `docs/assets/dashboard-preview.svg`, the dashboard section, table row, links and pointers in both READMEs, the two roadmap entries (v1 shipped, v2 planned), and the dashboard component in the bug-report template. The `resume-data` JSON block that Module 07 asked the AI to print after the Tailoring Report existed only to feed the dashboard, so it is removed from Module 07 and its compressed twin, the skill note about it is gone, and every generated prompt was rebuilt. Earlier changelog entries keep their history.

### Removed (comparison with other resume tools, 2026-12-21)
- **The comparison with other AI resume tools is gone.** A check of current tools on 2026-12-21 (Teal, Rezi, Kickresume, Jobscan, Enhancv, Resume Worded, Huntr, Careerflow, Jobright, Final Round AI, LinkedIn, Indeed, ChatGPT, Gemini, open-source Claude resume skills, and Persian and Iranian resume builders) found that of the 22 rows in "What makes it different", 4 were no longer true and 11 were overstated. Many tools now rewrite bullets for the posting, show skill gaps, prepare interviews, reuse a saved profile and promise not to invent; ChatGPT has a free resume tailor; several open-source Claude resume skills exist. The section "The problem with current AI resume tools" no longer held as written either. Both sections are removed from both READMEs, and the Persian summary in README.md has a plain heading instead of one claiming to set the project apart. The project's own strengths (natural Persian, right-to-left Word output, regional calibration, pushback on vague answers, matching the user's voice, page length by seniority) stay described under "Features in detail", without claims about other tools.

### Changed (any AI tool, 2026-12-21)
- **Not tied to three AI tools.** The quick start, the prompts guide, the FAQ, the testing guide, CONTRIBUTING and How it works (English and Persian) named only Claude, ChatGPT and Gemini, as if those were the only choices. They now say the prompts work in any AI chat assistant, with Copilot, Grok and DeepSeek among the examples. The skill install section still covers Claude only.

### Fixed (skill description limit, 2026-12-21)
- **Skill description limit corrected.** `build.py` said claude.ai accepts at most 200 characters in the skill description and stopped the build above that. The real limit is 1,024 characters, as the Agent Skills format and Claude's own help pages say (checked on 2026-12-21). The check now uses 1,024 and also refuses `: ` and ` #`, which would break the unquoted YAML frontmatter. The description now also says when to use the skill: job, PhD, postdoc and faculty applications, ATS, the cover letter, length-limited motivation letter and interview prep that follow, and the Persian words people search with (رزومه, سی‌وی, نامه پوششی, انگیزه‌نامه).

### Fixed (same session)
- Module 07 named template files that do not exist (`Resume_Template_SingleColumn.docx`, `Resume_Template_TwoColumn.docx`, `Resume_Template_Persian_RTL.docx`); it now names the real files in `templates/` and says they are single-column.
- The compressed output module still showed the contact details on two lines; it now shows the one-line rule, like the full module.
- **Found by a test run of the skill** (a full session on a made-up candidate), now fixed: Quick Rewrite also asks for missing basics (start months, education, languages, links) and skips the interview's opening steps; the Pre-Generation Audit runs after the template and summary choices (Module 07 said before them, while the checklist checks those choices); the chosen summary and any line the user rewrote go through the Honesty Audit; the audit's status list names all five statuses; the Gap Visibility opener names all three paths; an edited version whose addition claims too much keeps the honest wording until the user confirms; Format B labels and metric-based skills need the user's own evidence; the skill's notes send English resumes for the Iranian market to Module 04A (plus 04B's humility section) and explain the repository leftovers.

### Fixed (consistency review, 2026-12-16)
Triggered by a read-only review of the repo on 2026-12-16; each point was confirmed against the files before editing. Prompts regenerated with `build.py`; `build.py --check` clean.
- **Date ranges now use "to" / «تا» everywhere.** Module 04A showed "March 2021 - June 2023" and Module 04B (and its compressed twin) «فروردین ۱۴۰۲ - شهریور ۱۴۰۳», while Module 07, both Word templates and the dashboard sample already used "to" / «تا», as the punctuation rule in Module 02 prefers. Both region modules now say "joined with to / «تا», never a dash"; the date examples in README, README.fa and the FAQ were aligned.
- **Duplicate banned-words row merged.** Module 02 listed "Visionary / Strategic thinker" twice with two different replacements; one row now carries both.
- **Intake wording (Module 06).** The vague-posting step said "two options" (English and Persian) but lists three; now "three". The brief no longer ends with "Ready to start the discovery interview? I'll ask you 12 questions", which promised an interview before Gap Visibility and the Depth Choice (where the user may pick Quick Fix); it now names those next steps.
- **styleB pair re-synced by hand (outside the build).** The styleB orchestrator still said "Stay under 14 questions" and asked the output-language question right after Q12, skipping Q13 and the Confirmation Gate; both now match the main orchestrator. Its silent audit was missing seven checks the main printed checklist has (no em/en dash, banned words, decorative skill bars, photo by region, honest scope labels, bullet-level trimming, known-for sentence only if answered) and treated Quick Fix like Full Rewrite on the honesty pass; it now has twelve checks, and the styleB output module's Step 0 lists the same twelve. The styleB templates lost their spaced-hyphen separators ("FULL NAME - largest", "Company Name - City", "Month Year - Present") and now show the one-line contact rule.
- **"SKILL.md format" claim corrected.** `modules/README.md` and the FAQ (English and Persian) said the modules are SKILL.md-formatted. They are flat files with a name/description header like the one Agent Skills use, not skill folders, and the compressed twins have no header; the docs now say so and explain how to turn one into a real skill.
- **README dashes removed.** The project bans em and en dashes, but `README.md` still had 67 in its prose (the build only sweeps generated prompts). All replaced by commas, colons, parentheses or "to"; `modules/README.md` lost its 3 as well. Other public docs still contain dashes (about 600, mostly in README.fa, how-it-works and the FAQ pair); whether to sweep them is the owner's call.

---

## [5.0.0] - 2026-07-19

The release that made the resume itself structurally different from v4: recruiter-style bold-labeled bullets with role intro paragraphs, the skills split with keyword-sourced craft rules, the personal Summary ending, the Background Profile, the redesigned insight dashboard, and the full bilingual typography and terminology overhaul (including the owner's native Persian corrections).

### Fixed (pre-publication release audit, 2026-07-19, after the version stamp)
A six-lens release-readiness review (product, UX, prompt-engineering contradiction scan, compressed-twin parity, documentation, software engineering) ran before the public upload; everything it found was fixed in place, still as v5.0.0, since no copy had shipped:

- **Canonical modules:** removed a stale V4 section-order sentence in Module 07 (and styleB/V4 copies); the academic CV templates now put the candidate's name first (they carried a position-first header violating the project's own rule); the academic path gained closing Module 09/10 offers; every template now shows the ONE-line contact rule; Module 07 names all five audits (Source contamination included); Q13 and the Confirmation Gate are sequenced into the orchestrator's flow and the language-question timing; question-count arithmetic aligned everywhere (12 questions, Q13 outside the cap, 14 hard max); the printed pre-flight checklist gained career-detour, optional-sections, known-for-guardrail, scope-label/soft-skill, and ask-before-cutting lines; the title-line weight rule matches the 14pt-bold typography; the file-conversion reminders restate the full 26/14/14/11/10 scale; quickfix and academic builds no longer offer modules they don't contain (honest fallbacks; the Quick Fix closing menu gained coaching and Background Profile options); four banned-word rows added (proven track record, think outside the box, fast-paced, visionary/strategic thinker); Scope honesty and Soft-skill mapping promoted from the compressed twin into full Module 03; journey duration unified at 20-40 minutes (15-30 for the interview alone).
- **Compressed twins (parity restored):** the canonical 12-question list (the twin had drifted to a different question set); Quick Fix's never-invent-numbers + template/flag rules; compressed 09 reversed to canon (fully written interview scripts, STAR limit 5, interviewer questions, prep checklist; it previously commanded the opposite); Jalali dates, humility calibration, and the religion/politics/ethnicity prohibition in the 04B twin; evidence-quoting, domain-term protection, the 5-layer counter-evidence scan, vague-posting options, and the Gap Visibility choice in the 06 twin; the visible audit table + pause + DO-NOT-INCLUDE status in the 05 twin; Step 1.5 tone ask, talking points, the filename rule, template options, summary length constants, and canonical Persian headings in the 07 twin; kickoff + conversation-language recheck in the 00 twin.
- **styleB pair and V4 variants:** styleB re-synced by hand (v5 Persian template, duplicate skills block removed, checklist completed); the three V4 variants' Persian templates synced to the v5 structure their English layers already had; their README now honestly discloses the missing Module 10 and resume-data block.
- **Dashboard:** closed two paste-content XSS sinks (numeric fields from resume-data are now coerced before rendering; link hrefs use attribute escaping); exports disable on Back-to-input so a stale render can never be printed/saved; a malformed resume-data block now shows an explanatory card instead of silently vanishing; pasting only a report yields guidance instead of a blank page; Persian placeholder scaffold and browser-tab title localize; the Persian mobile header keeps the product name; insight cards follow the content's direction and use Persian digits with Persian content; the export caveat names both export buttons and the FA Word button is labeled (.doc); small-text contrast raised to the muted tone; focus lands on Back after render and the filename toast's live region exists from load; footer separator cleanup.
- **Docs and testing:** size claims recomputed from the real files everywhere (path-specific prompts are 21-49% smaller than the universal ~3,600 lines); testing docs retargeted at Test 3, including removing a false claim that the V4 variants still carry the old header (it would have corrupted Test 3 scoring) and adding Background Profile rows to the scorecard and checklists; the Background Profile is now visible in the README (feature row + explainer) and FAQ; module maps list all 16 modules with styleB/academic guidance; the Persian quick start now leads with the path-specific files and mentions the academic and compressed variants; FAQ gained the academic rows, the dedicated-Project nuance, aligned question-channel guidance (Discussions), and the corrected 14-question survey reference; CONTRIBUTING leads test feedback with the Porsline survey; CITATION.cff's abstract uses the v5 phrasing; ROADMAP's dashboard entries match what actually shipped; issue templates stamped v5.0.0 and given a component line; GitHub-relative links made absolute; templates README fixed its RTL cross-reference and documents that regeneration is content-identical but not byte-identical (zip timestamps); Persian survey register and terminology unified (v5 heading, «حساب‌رسی صداقت», «پرس‌لاین»).
- **Repo hygiene:** .gitignore gained `__pycache__/`, `*.pyc`, and `.claude/`.

### Added (bilingual documentation) and Fixed (owner-requested follow-ups, 2026-07-19)
- **Full Persian documentation.** Every user-facing doc now has a `.fa.md` Persian sibling (README, FAQ, how-it-works, design-principles, examples, testing-status, ROADMAP, CONTRIBUTING, CONTACT, CODE_OF_CONDUCT, and the five folder READMEs plus testing/README), joined by reciprocal top-of-file language switchers. Native-translator standard; 0 broken links, switcher reciprocity verified across all 16 pairs.
- **Academic path honestly framed as less mature.** The `*-academic` workflow is documented, in the README (a callout at file-selection, a "maturity by path" note, and a contribution invitation), in prompts/README, how-it-works, CONTRIBUTING (a "Help improve the academic path" section), all Persian mirrors, and inside the academic prompt's own end-of-report note, as newer and less-tested than the industry path (built from a single case study), asking users to review carefully and have output checked by an advisor. Contributions to mature it are invited via the standard Issue/PR flow.
- **Dashboard, PDF and mobile.** The print note and the on-print toast now guide users to (a) pick the browser's own "Save to PDF" / "Save as PDF" destination rather than "Microsoft Print to PDF", which flattens the page and strips the contact hyperlinks (and ignores the suggested filename), and (b) turn off the browser's "Headers and footers" so the exported PDF has no page numbers, date, or file path (both are browser-side behaviors the page cannot override); the Word export keeps links clickable regardless and gained explicit clean page margins. The rendered resume is now genuinely mobile-responsive: a fixed-A4-width bug that forced horizontal scrolling on phones is fixed (width cascade corrected, screen-only font scaling added), verified at 375px in English and Persian while desktop and print stay unchanged. The dashboard README (EN + FA) documents the print-destination and links behavior.
- **Persian terminology + doc accuracy.** "Entry-level" in the Persian page-length guidance changed from «کارآموز» (intern) to «تازه‌کار» (accurate) across the README, its Persian mirror, and the Persian survey. The FAQ's explanation of why English prompts are smaller now states it precisely (the English build swaps the ~320-line Iranian-market module for the ~90-line Western one, about 230 lines lighter) instead of the loose "~300 lines of Persian RTL rules"; fixed in both languages.

### Changed (README header badges)
- Replaced the shields.io badge row with custom glassy SVG badge pills (docs/assets/badge-*.svg + build_badges.py generator): rounded corners, soft translucent palette, visible spacing between each label and its value, light/dark theme pairs. The Status badge returned by owner decision as a glassy pill linking to this CHANGELOG; its version text lives in build_badges.py and regenerating the badges is now part of the release-stamp checklist (the badge always shows the latest CUT release; [Unreleased] work does not change it). Values and links retargeted: Works with now says "Any LLM chat" and links to the new "Which LLM tier?" heading (paid-model guidance) in prompts/README; Languages links to "The three axes"; the quick-nav "Which prompt?" now opens the Quick decision guide in prompts/README. The universal prompt is now described as "the all-in-one fallback" to stop sharing the word "alternative" with the V4 Alternative architectures.

### Added (dashboard: LLM output drift tolerance)
- The parser now accepts the common ways real LLMs (especially free tiers) drift from the Module 07 output contract, without any prompt changes: chat preamble before the resume is dropped; whole-output code fences are stripped; bold-only lines used as section headings (**PROFESSIONAL SUMMARY**) are recognized as headings; the Tailoring Report is detected in bold-line form as well as any heading level; ***, ___ and --- all count as rules; *, •, – and numbered (1. / 1)) bullets all parse; setext (underlined) names become the name heading; and a resume-data block emitted as plain ```json (untagged) is recognized by its schema. Verified against a deliberately messy synthetic free-tier output exercising every case at once; the clean samples are unaffected.

### Added (maker credit)
- Owner credit with GitHub and LinkedIn links added to the dashboard footer (bilingual) and the README footer; `CITATION.cff` completed with the real GitHub username (Reyhanehl). The filename card and download naming were also live-verified as fully adaptive to any candidate (nothing sample-specific is hardcoded).

### Added (dashboard: downloads auto-named from the Tailoring Report)
- Print environments that ignore the page title (embedded panes, the Microsoft Print to PDF printer) get a fallback: pressing Print also copies the suggested filename to the clipboard and shows a bilingual toast ("Filename copied. Paste it in the save dialog: X.pdf"), so the name is one paste away in any save dialog. Verified live.
- The PDF (via print, using the document title the browser adopts as the default filename) and the Word export are now automatically named with the Tailoring Report's suggested filename (Sara_Mesali_Digital_Marketing.doc), falling back to candidate name + title line, then "resume", with the correct suffix per format. The FILENAME card stays as reference. (A patch-tooling escape bug briefly broke the page script; caught by verification, repaired, and Node-syntax-checked.)

### Added (Edit AR, working hyperlinks end to end)
- **Prompt side (Module 07 + twin, V4-compressed):** links the user provides are delivered as real, working hyperlinks in every output format: markdown link syntax in markdown output (so any renderer makes them clickable), embedded hyperlinks in Word drafts; display text stays clean; only the user's exact URLs, never guessed.
- **Dashboard side:** the contact line is now auto-linkified, markdown links, emails (mailto:), and bare domains (linkedin.com/in/x and similar) become real anchors, styled invisibly (inherit color, no underline) so the document look is unchanged, and the links survive into both the printed PDF and the Word export. Contact line-height tightened so a long line wraps cleanly. Verified: EN and FA samples both produce mailto: and https:// anchors on one merged line. Extended to any valid domain (GitHub, portfolio sites, .dev/.ai and every other TLD), scoped to the contact line so plain text (city names) is never falsely linkified; samples now demonstrate LinkedIn + GitHub + a portfolio domain.

### Added (Edit AQ, optional extra sections) + refinements
- **Edit AQ (Module 07 + twin):** substantive material beyond certifications and languages is never crammed into Additional Information. Conditional own-titled sections, only with genuine content, placed by relevance and trimmed first when off-posting: Volunteer Experience («فعالیت‌های داوطلبانه», experience-style with labeled bullets when substantial), Awards & Recognition («افتخارات و جوایز», compact; a role-tied award becomes a labeled bullet in that role), Research & Publications («پژوهش و انتشارات», industry-compact, with a pointer to the academic prompt when research dominates), Projects («پروژه‌ها»). Additional Information stays the home of compact one-liners.
- **Edit AN refinement:** Persian labels whose clean Persian phrasing is uncommon enough to read as AI-translated keep the Persian first and append the English phrase in parentheses inside the label («تحویل پرفورمنس (Performance Delivery):»). Applied to Modules 03/07 + twins, all V4 variants (which also received the base Persian-labels rule they had missed), and the dashboard sample.
- **Word export fix (two rounds):** first the export stylesheet gained the heading underline, then, since Word's HTML importer unreliably honors stylesheet borders (the surviving contact rule was a real hr element all along), the export switched to the proven mechanism: it clones the rendered page and inserts a real thin hr under every section heading, styled once. Verified: 6 sections, 6 underlines, on the renamed headings.

### Changed (Edit AP, native Persian section names)
- **Owner (native-speaker) terminology correction, applied everywhere:** the Persian summary heading is «درباره من» (the Iranian-market standard, matching platform profiles), not «خلاصه حرفه‌ای»; the competencies section is «مهارت‌های تخصصی», not «مهارت‌های حرفه‌ای» («مهارت‌های فنی» unchanged). 28 replacements across Modules 04B/07 + twins, styleB, both large V4 variants, the Persian Word template generator (both docx regenerated), and the dashboard sample. This is the first slice of the pending native-Persian review actually landing.

### Changed (Edit AO, one typography system + compact adaptive spacing)
- **Unified pt-based type scale, BOTH languages, everywhere:** name 26pt bold, professional-title line 14pt bold, section headings 14pt bold, body 11pt regular, contact 10pt regular; default unless the user or template overrides, minor adjustments allowed for page fit (Module 07 + twin, all four Word templates regenerated, dashboard preview now renders in pt). This also fixes the Word-export fidelity problem: the exported .doc previously carried its own mixed px/pt stylesheet, so sizes drifted from the dashboard and PDF; export, preview, print, and templates now share one scale and compact spacing.
- **Space and length optimization (Module 07 + twin, dashboard):** all contact information on ONE 10pt line with " | " separators directly above the first rule line (the dashboard renderer now merges multi-line contact input); compact header and Additional Information spacing; when strong content runs long, spacing is optimized before anything else, and the page-length rule stands (2 pages usually suffice after tailoring; 3 rare for senior/expert).

### Added (Edit AN, Persian-only labels and headings)
- **Edit AN (Modules 03, 07 + twins, V4s, dashboard sample).** In Persian resumes, every title, section heading, sub-heading, bullet lead-in label, and skills category label is written in Persian; English phrases are allowed only in body text (the translation test still keeps GA4, Meta Ads and similar terms English there). Labels for English-named practices get Persian competency phrasings («ردیابی تبدیل:» instead of «Conversion Tracking:»). The Persian dashboard sample corrected accordingly. A consistency audit in the same pass also brought the last company-first experience headings in the styleB module and the V4 variants' structure templates in line with Edit AJ (role first, bold).

### Added (Module 10, Background Profile: save once, reuse everywhere)
- **New Module 10** in every recommended prompt (full, quickfix, academic, universal + compressed twins; wired into `build.py` recipes). At the end of a session (new option 4 in the Module 09 closing menu, or on request) the prompt generates a structured **Background Profile**: Part 1, a reusable posting-independent profile (identity, experience inventory with scope numbers and sourced achievements, skills tagged [demonstrated]/[claimed]/[familiar], the story bank in the user's own quoted phrasings, known-for and direction, education, acknowledged gaps, preferences); Part 2, this session's application record (company, role, date, keywords, coverage, labels). Only user-confirmed facts, no posting spin; mandatory privacy note; suggested filenames `Profile_[Name]_[date].md` / `Application_[Company]_[Role]_[date].md`. **Module 06 now detects a pasted profile at intake** and runs a short delta interview (what changed since [date] + this posting's specifics) instead of the full 12 questions; the live user always outranks the profile and tags never upgrade without fresh confirmation. Quick Fix sessions build a thinner profile from resume + analysis, omitting empty sections. A paste-in prompt cannot write to disk, so "saved locally" means: the LLM emits the finished document + filename and the user saves it in one copy-paste.

### Added (Edits AJ, AK, AL: heading order, Persian register, Persian typography) + dashboard refinements
- **Edit AJ, Experience heading order (Modules 03, 07 + twins, V4s, templates, dashboard samples).** Every experience entry now leads with the JOB TITLE, bold, on its own line; company, city, and dates follow on the next line, not bold, separated by " | ". Additional Information sub-headings (Certifications, Languages / گواهینامه‌ها، زبان‌ها) are bold at body size, both languages.
- **Edit AK, Persian register consistency (Module 04B + twin).** The entire Persian resume holds ONE register: formal, polished written Persian that reads naturally; colloquial spoken verb forms never mix in, no section drifts casual. Preserved nuance: the Summary reflects the candidate's authentic voice per Step 1.5 while staying formal and professional.
- **Edit AL, Persian default typography (Module 07 + twin, Persian templates).** Default scale unless the user or template overrides: name 26pt bold, main section headings 16pt bold, body 12pt regular, contact/minor 10pt regular; minor adjustments allowed for readability or page fit. Persian Word templates regenerated on this scale; all four templates carry the role-first heading structure.
- **Dashboard refinements:** sub-headings and RTL bold labels now render bold (IranSans for RTL bold elements), RTL section headings at 16px, pipe separators modeled in the sample skills lines, and a **Save Word (.doc)** export button beside Print, in both UI languages, generating an offline Word-compatible file of exactly the rendered resume (RTL-aware, typography embedded). Still zero network requests.

### Changed (dashboard v2, Claude Design port)
- **Dashboard redesigned** from the owner's Claude Design project (imported via DesignSync and ported by hand onto the existing logic, which is unchanged and re-verified). New visual language: document-workspace shell, true-A4 white paper preview (white even in dark mode), analysis rail with coverage donut, priority chips, and numbered talking points; two client-side views (input, result) with an always-visible Back control; segmented EN/فارسی switch; Print disabled until a result exists. Owner-specified typography contract applied with offline-safe fallback stacks: English resume Arial Nova (name bold 26px, title bold 14px) with Calibri body/contact, headings Arial Nova 12pt; Persian resume IranSans bold for name/headings with B Nazanin body, Tahoma fallback. Still one self-contained file: zero network requests, no webfonts, no em/en dashes; all parsing, RTL, i18n, a11y, print, and resume-data insight logic preserved (70-check harness + live browser verification). Design reference and v1 backup archived outside the repo.

### Added (dashboard insights, the resume-data block)
- **Machine-readable `resume-data` block (Module 07 + compressed twin).** Right after the Tailoring Report, the prompt now emits a small fenced JSON block containing only analysis it already performed during the session: keyword coverage (present/weak/missing across the top 15, with per-keyword sections), gaps with Gap Visibility priorities, honesty-audit counts, calibration (seniority, pages, chosen skills format), and the bullet-label-to-keyword map. Values are never invented; inapplicable fields are omitted; keys stay English in Persian sessions. The dashboard parses the block into new insight cards, a coverage meter, priority-grouped gap chips, an honesty summary, and the label map, with zero extra user effort. Outputs without the block degrade gracefully. Recommended (module-built) prompts only; the V4 variants keep the human-readable report without the block.

### Added (craft improvement, Edit AI, career-detour handling)
- **Edit AI, Honest framing for a recent off-industry role (Modules 03, 07, 08 + twins, V4 variants).** For candidates returning to their main field after a detour (e.g. cyber security analyst who ran a bakery), the off-industry role is never hidden or deleted (timeline integrity first). Its role intro carries one honest, factual departure sentence sourced from the user's answers ("Temporarily stepped away from [field] to [what/why]"), its bullets compress to the 1 to 3 most transferable achievements, and the target-industry roles get the depth: bullet count follows relevance to the posting, not recency. Quick Fix recommends the same instead of deletion. The title line under the name may also carry two closely related role phrasings separated by " | " (Cyber Security Specialist | Senior SOC Analyst) when the field genuinely names the role both ways. Inspired by a recruiter career-change example; its multi-column checkmark skills grid was reviewed and rejected again (breaks ATS parsing).

### Added (craft improvements, Edits AF, AG, AH)

- **Edit AF, Skills craft rules, two skills formats, and the skills-to-labels chain (Modules 00, 03, 07 + twins, templates).** Skills entries are now articulated as 1 to 3 word noun-phrase competencies ("Budgeting & Forecasting", "Process Improvement"), never sentences or adjectives, with a sourcing target: **at least ~70% of skills entries should be keywords from the posting or their direct competency phrasings, only where genuinely held**, never fabricated to reach the target. Bullet lead-in labels now preferentially ECHO entries from the skills sections, so the resume reads as claim (skills entry) then proof (labeled bullet); outcome-category labels (Awards & Recognition) stay legitimate. Two presentation formats, asked with the Template Choice question: **Format A** (default), the flat Professional Skills + Technical Skills sections; **Format B**, one skills section of categorized lines with bold category labels drawn from the posting's own domains (Strategy:, Creative:, Analytics:). Both single-column and ATS-safe; multi-column skills grids and checkmark tables are explicitly banned (they scramble in parsers, whatever influencer templates show). Word templates now ship in both formats per language (4 files). Standard separator between skills entries, in the contact line, and in the dual-phrasing title line is the ASCII pipe " | " in both languages (safest across encodings and parsers; the bullet dot stays acceptable for direct-to-human documents; in Persian both are BiDi-neutral and render correctly under the mandatory RTL settings).
- **Edit AG, Persian is never a literal translation (Module 04B + twin).** When a resume is first produced in English and Persian is requested later (the highest-risk path for stiff output), the Persian version must be re-expressed as a professional native Persian translator and editor would write it: natural Persian sentence shapes carrying exactly the same facts, numbers, and keywords, with the Natural Persian prose rules, translation test, and balance metric re-run on the result. Same standard in reverse. Fluency never licenses meaning drift (anti-lossy-paraphrasing applies across languages).
- **Edit AH, Contact links, hyperlink reminder, and email display cleanup (Module 07 + twin).** At delivery the prompt asks the user for their real links (email, LinkedIn, site, GitHub, certificates) and never invents URLs; if the user declines, a one-time reminder that these should be clickable hyperlinks in the final document. If the email contains a birth year (Example1995@gmail.com), the prompt offers a cleaner DISPLAYED text with the real mailto underneath, always paired with a mandatory warning: ATS portals and plain-text parsing read the displayed text, not the link target, so the cleaned display is only safe for PDF/DOCX sent directly to a human; portal submissions must display the real address; an email alias is suggested as the permanent fix.

### Changed (documentation: model guidance, review disclaimers, survey refresh)
- **Model-tier guidance** added to README, prompts/README, and the FAQ: paid models (Claude Opus / Fable tier, paid ChatGPT/Gemini) generally produce higher-quality results; on free models prefer path-specific prompts over the universal one and standard versions over compressed, using compressed only for the universal prompt, context-window limits, or when the standard version misbehaves.
- **Review-before-use disclaimer** added across user-facing docs (README "Before you send anything" block, FAQ, how-it-works closing note, prompts/README): the first generated resume is never ready to submit; expect refinement iterations; the user is responsible for verifying accuracy, since any model can make mistakes or hallucinate and bad input produces bad output.
- **Tester surveys refreshed** (testing/tester-survey-en.md and -fa.md): a new "Section 2b" covers what the old survey could not see — which prompt file/variant was used, whether the v4.2+ structure rendered (name-first header, role intros, bold labels, skills format), the label-to-keyword connection, the honesty of the new Summary ending, dashboard usage, and literal-translation detection for bilingual outputs. Porsline form update is a manual owner step.

### Changed (README wording)
- The project description no longer says it "interviews you" (confusable with a job interview): now "learns your background through a real conversation" in the intro, commitments, and comparison table, and in the universal prompt's preamble. References to real job interviews (interview prep, talking points) are unchanged.

### Added (craft improvements, Edits AB, AC, AD, AE, resume structure upgrade)

A structure review against high-performing recruiter resume examples produced four connected edits, applied to all industry prompts (path-specific, universal, compressed twins, and hand-synced to the three V4 variants and styleB modules). Academic CVs are explicitly carved out: the academic output module keeps its own section set and entry format.

- **Edit AB, Summary: "known for" sentence + honest direction close (Modules 01, 07).** A new two-part Q13 (asked after Q12, outside the question cap) collects (1) what the candidate is best known for at work, optional, and (2) what they genuinely want their next role to be about. The Summary structure gains: an OPTIONAL known-for sentence (concrete and evidence-flavored, never a personality self-claim, never "Passionate about" openers; omitted entirely if Q13 part 1 was skipped, never invented) and a closing direction sentence built from the part 2 answer, phrased to also mirror the outcomes the posting is hiring for, but ONLY where those genuinely overlap with what the candidate said; no overlap means no forced alignment. Historical check confirmed no prior version (v2.4 through v4.2.0) ever put interests or a known-for line in the Summary.
- **Edit AC, Role intro paragraphs (Modules 03, 07).** Every Professional Experience entry now opens with a 1 to 3 line role intro between the title/dates line and the first bullet: the mandate and scope of the role, sized with sourced numbers (team, budget, portfolio). Intro carries scope and context; bullets carry achievements; no duplication; all honesty rules apply.
- **Edit AD, Bold lead-in bullet labels (Modules 03, 07).** Every experience bullet opens with a bolded 1 to 3 word label ending in a colon, naming the competency or outcome the bullet demonstrates (Revenue Growth, Creative Testing, «رشد درآمد:»). Label wording mirrors a posting keyword whenever the bullet content truthfully supports it, making the keyword match visually scannable; labels vary (no repeats within a role) and obey banned-words and term-verification rules. Distinct from the still-parked inline keyword bolding (see ROADMAP): labels are structure, not mid-sentence emphasis.
- **Edit AE, Professional / Technical skills split restored (Modules 00, 04A, 04B, 07, 08).** Reverses Edit T's single-Skills merge per owner decision: skills now appear as two sections directly after the Summary, **Professional Skills** (methods, practices, competencies) then **Technical Skills** (tools, software, platforms). The guardrail that motivated the old merge survives in full: Professional Skills holds only concrete, demonstrable practices, personality adjectives stay banned, and character traits are still demonstrated through experience bullets. Omit a section rather than pad it. Quick Fix Mode checks all of AC/AD/AE on existing resumes and provides ready-to-paste fixes; the Pre-Generation checklist gained matching line items; the Word template generators and dashboard samples were updated to model the new structure.

### Changed (dashboard accessibility and polish pass)
- **Dashboard audited against the ui-skills rulebooks** (baseline-ui, fixing-accessibility, fixing-motion-performance; MIT, by ibelick) and fixed: the paste textarea is now properly labeled (`aria-labelledby`/`aria-describedby`); the empty-input error moved from a blocking `alert()` to an inline message next to the field with `aria-invalid` and auto-clear on typing; a polite live region announces when rendering completes; heading hierarchy corrected (app title is the page `h1`, dashboard cards use `h2`); visible `:focus-visible` ring on all controls; muted-text and green-heading colors darkened in the light theme to pass WCAG contrast; `100dvh` viewport height; `text-wrap: balance/pretty` typography; meta description and an inline SVG favicon (offline-safe data URI). Motion audit found nothing to fix: the page has no animations, scroll listeners, or `will-change`. Still one self-contained file with zero network requests.

### Added (dashboard v1)
- **Local offline dashboard** (`dashboard/index.html`): a single self-contained HTML page (no server, no network requests, no dependencies). Paste the LLM's final output and it renders the resume in a real layout (name-first header with the professional-title line, section styling) next to dashboard cards parsed from the Tailoring Report: keyword coverage as chips, gaps remaining, interview talking points, and suggested filename. One-click print/save-PDF of the rendered page. Persian output is auto-detected and rendered per the project's RTL rules (centered header, right-aligned body, Tahoma); the UI itself is bilingual (English/Persian toggle) with light and dark themes. Built-in English and Persian samples. Documented in `dashboard/README.md`; ROADMAP item moved from Exploring to Shipped.

### Changed (visual README)
- **README visual makeover.** New dark/light-aware SVG banner (`docs/assets/banner-light.svg`, `banner-dark.svg`) and dashboard preview illustration (`docs/assets/dashboard-preview.svg`); centered header with badge row and quick-nav; emoji section anchors; the long "Features in detail" section reorganized into collapsible blocks; new dashboard section; explicit HTML anchors for reliable in-page navigation. Content unchanged except the Persian intro paragraph, which now leads with the tailoring-first positioning.

### Added (craft improvement, Edit AA, cover-letter expert-review disclaimer)
- **Edit AA, Mandatory expert-review disclaimer for letters and academic documents (Modules 09, 07-academic + compressed twins).** The Module 09 closing menu offers "help writing the cover letter", but this project's rulebook is built for resumes and CVs and has no dedicated letter-structure rules. Rather than removing the (genuinely useful) offer, the prompt now delivers a mandatory disclaimer BEFORE drafting any cover letter or application letter: the result is a first draft with the honesty rules applied, not a vetted document, and the user should have it reviewed by a trusted human before sending. For academic applications the warning is stronger and repeated in the academic tailoring report: the CV and every accompanying document (cover letter, research statement, proposal) should be checked by a professor, advisor, or trusted expert in the candidate's field, because academic conventions vary by field and country and no prompt can verify them. Bilingual (English + Persian) scripts added to Module 09; a hard rule blocks drafting any letter without the disclaimer. Also hand-applied to `v4-lean` and `v4-restated` (which carry the same closing menu); `v4-compressed` has no letter-writing offer. FAQ and how-it-works updated to state the caveat.

### Triggered by
- Owner review: the academic path references cover letters and research statements, but the project never defined letter structure, so users could mistake an unvetted LLM letter draft for a finished document.

### Changed
- **Prompts folder reorganized for clarity.** `prompts/` now shows only the 7 decision-guide files; the 7 compressed twins moved to `prompts/compressed/` and the 4 V4 files to `prompts/alternative-architectures/`, each with a short README. `build.py` now writes compressed twins to `prompts/compressed/`. No prompt content changed.

### Deferred (researched, decision parked)
- **Selective bold emphasis of posting keywords.** Researched 2026-07-18: ATS strips formatting (no parsing effect either way); restrained bolding of metrics/achievements is endorsed by resume professionals, but aggressive per-keyword bolding is disliked by part of recruiters and is becoming an AI-generated tell. Decision: no rule change until Test 3 provides real-world data. See ROADMAP.

### Testing
- Three V4 alternative single-file architectures (V4-Lean / V4-Compressed / V4-Restated) available as a secondary option; formal structured testing (Test 3) not yet run
- Path-specific prompts under real-world feedback collection

---

## [4.2.0] — 2026-07-18

Consolidates every change since 4.1.0 into a tagged release and prepares the project for public release on GitHub. Highlights: the dedicated Academic CV mode, the module build system (`build.py`) with compressed prompt variants, a large batch of craft improvements (Edits G through Z), and the name-first header with a job-tailored professional-title subline (Edit Y). Repository cleanup for public launch: refreshed the universal prompt preamble, reconciled the documentation with the current rules, and added an English ATS template, a roadmap, and a citation file.

### Added (craft fix, Edit Z, region-module section-order reconciliation)

- **Edit Z, Region modules aligned to the single-Skills-after-Summary order (Modules 04A, 04B).** Modules 04A and 04B still carried the pre-Edit-T/V section order: a Skills section split into "Professional Skills" plus "Technical Skills" and placed low (after Experience and Education). Module 00 Audit B and Module 07 already had the corrected order, so a built prompt stated the rule twice with two different answers. Both region modules now match Module 07: a single Skills section directly after the Summary and before Experience; Education calibrated (after Experience for experienced candidates, directly after Skills for new graduates and credential-gated roles); Certifications, Languages, and Interests grouped at the end as Additional Information ("اطلاعات تکمیلی" in Persian). Also cleaned up two stale em-dash references in Module 04B prose (a "scope expansion with em-dash" instruction and a malformed "dashes , ," fragment in the RTL punctuation note) that contradicted Edit X. The compressed twins already had the corrected order, so only the full modules changed; 7 built prompts regenerated via `build.py`.

### Triggered by
- Internal consistency review during Edit Y: the region modules had not been updated when Edits T and V changed the section order elsewhere.

### Added (craft improvement, Edit Y, header reorder to name-first)

- **Edit Y, Name-first header with a tailored professional-title subline (Modules 00, 04A, 04B, 07, 07-academic, 08).** Reverses the previous rule that placed the target job title on line 1, above the name. The header now leads with the candidate's full name, centered at the top, bold and the largest text on the page. Directly beneath it, above the contact line, sits the professional title in a smaller and lighter font. That title is the target role from the job posting, phrased with the posting's role keywords (not the user's current title or self-description), so a tailored resume still signals the role match at a glance. The contact line follows. Order is invariant across regions and languages, and the header block stays centered. Updated: Module 00 Audit A, the printed Pre-Flight checklist, and the Persian RTL header-centering note; Module 04A and 04B "top of page" order; the Module 07 English and Persian output templates; the Module 07-academic header note and section-order block. Module 08 Quick Fix inverted its header check, name-first is now correct, and the flagged failures are now a title stacked above the name, the user's current title or a self-description used instead of the posting's target role, or a missing professional-title line. All 14 built prompts were regenerated via `build.py`.
  - **On the reversal.** The earlier job-title-first rule (Edits R and T) came from the `cvtest.pdf` review, where a name-first header was flagged. That failure was really about the tailoring signal being lost, or the user's current title being copied over, not about name placement itself. The new design keeps the tailoring signal (the posting's target role as a distinct subtitle) while using the conventional, recruiter-expected name-first layout.
  - **Now also applied by hand to** the three V4 test variants (`v4-lean`, `v4-compressed`, `v4-restated`) and the styleB module sources (`00_master_orchestrator_styleB`, `07_output_format_styleB`), which sit outside the `build.py` pipeline. Both the name-first header (Edit Y) and the single-Skills-after-Summary section order (Edit Z) were propagated to them via targeted string replacement, so every prompt in the repo is now consistent. The styleB output template also gained the Skills section it was missing.

### Triggered by
- Owner decision (Reyhaneh) to adopt the conventional name-first resume header with a job-tailored professional-title subline.

### Added (craft improvements — Edits G and H)
- **Edit G — ICDL / MOS / verified productivity-tool credentials handling (Module 02).** Replaced the blunt "Microsoft Word / basic Office → OMIT" rule with a nuanced three-factor decision tree (region + posting + seniority). Self-claimed Office proficiency still gets omitted; verified credentials like ICDL (recognized in Iran/GCC/Europe) and MOS (recognized in US/Canada/UK/AU) are included for entry-level users or when the posting requires. Also added a mandatory "break ICDL/MOS into concrete capabilities" rule — instead of "ICDL Certified", show what the user can actually do ("Excel: VLOOKUP, PivotTables for financial reporting"). Validated against 2024-2025 Iranian sources confirming ICDL's continued strong recognition for entry-level/administrative roles in Iran, particularly the Fanni-Herfei (فنی‌حرفه‌ای)–issued variant.
- **Edit H — No decorative skill bars / star ratings / level indicators (Module 02).** New explicit rule banning visual proficiency indicators (progress bars, star ratings ★★★★☆, percentage fills, filled-dot scales, color blocks, gauge graphics, per-skill "Beginner/Intermediate/Advanced/Expert" labels). Three rationales: unverifiable/meaningless, ATS-unfriendly, signals junior/student template. Replacement pattern: list tool by name only, demonstrate proficiency through experience bullets. Particularly relevant for Persian users since many popular Persian templates default to skill bars.

### Triggered by
- User feedback that the previous "Microsoft Word / basic Office → OMIT" rule was too blunt and missed legitimate ICDL/MOS cases
- User observation (with example image) that many Iranian resume templates default to decorative skill bars that don't communicate concrete capability

---

### Added (craft improvements — Edits I, J, K, L, M from PhD-applicant Gemini test)

A second Gemini Pro test revealed five new failure modes that triggered these edits:

- **Edit I — Calibrated feedback (5-bucket response framework, Module 01).** Previous rule was a blunt "forbidden empty praise" list. Replaced with explicit 5-bucket classification (extraordinary / strong / adequate / incomplete / overstated) with concrete response patterns for each. Most answers default to Bucket 2 (neutral acknowledgment, no praise). Praise must be earned, not given reflexively. Bucket 0 (warm praise) is rare — hard limit of 1-2 per interview. Bucket 4 (overstated claim) gets polite reframe, never harsh dismissal.

- **Edit I.2 — No manufactured validation (Module 01).** New rule banning the LLM from inventing logical chains that turn a user's factual statement into a stronger claim ("master's in English → professional fluency proven"). The model may confirm what the user actually said, or ask for stronger evidence, or state an inference clearly as inference — but never present the leap as confirmation.

- **Edit J — Source separation (Modules 01, 07, 05, 00).** New rule: track each user-provided experience by source category (work / academic / teaching / side project / certification / interest / supplementary) and never merge categories during generation. Highest-risk location is the Professional Summary, where the model defaults to writing "coherent narratives" by fusing distinct experiences. Module 07 gets explicit "each clause from one source" rule. Module 05 audit gets cross-source contamination check. Module 00 Pre-Generation Audit gets new Audit E (source contamination + manufactured validation + invented terms). Triggered by the test where the user explicitly said "thesis = web/Bubble.io, NO energy; energy = courses + teaching only" — but the Summary still wrote "designed digital twin logic linking Revit and EnergyPlus to web applications," fusing thesis and teaching work.

- **Edit K — Technical-term verification (Module 02).** New rule extending existing domain-term protection and number-sourcing: before listing any technical skill name, verify via four checks (in user's resume? / in posting? / user used it? / clear standard industry definition?). Forbidden pattern: invented-sounding compound neologisms like "Problem Reframer," "Qualitative Synthesizer," "Workflow Interoperability" — terms the model coined during interview rather than standard industry terminology. Test: "if a recruiter pasted this term into Google, would they find it being used in this field?" If not, don't put it on the resume.

- **Edit L — Unanswered/skipped question handling (Module 01).** New protocol: when the user doesn't answer a question (deliberately or accidentally), the model must (a) explicitly point it out and ask if they want to answer or skip; (b) if they skip, deliver a one-time factual warning that skipped questions create gaps in the resume; (c) at end of interview, offer one more chance to revisit skipped questions. Tone: factual, not guilt-trip.

- **Edit M — Language toggle simplification for path-specific files.** Persian-output path-specific files (fa-full, fa-quickfix) now default to Persian conversation without asking (with a small note about switching to English if desired). English-output path-specific files (en-full, en-quickfix) keep the toggle but make it explicit that resume output is locked to English. Universal master-prompt.md and V4 variants keep the original Phase 0 unchanged.

### Triggered by
- PhD-applicant Gemini Pro test (Aalborg University application) where the model: (a) showered the user with praise on ordinary answers; (b) extrapolated "master's in English" into "professional English fluency proven"; (c) fused the user's thesis (web/Bubble.io) with energy work (coursework/teaching assistantship) in the Summary; (d) invented technical-skill terms ("Problem Reframer", "Workflow Interoperability") and listed them as Skills.

---

### Added (craft improvements — Edits P, Q, R, S, T)

A third Gemini Pro test (the resume reviewed in `cvtest.pdf`) plus a rule-enforcement review triggered these:

- **Edit P — Visible pre-output checklist (rule enforcement, Module 00).** The Pre-Generation Audit was previously an internal "mentally tick each item" check that LLMs skip under long-prompt salience decay. It is now a **mandatory visible checklist the LLM must PRINT** before generating any resume or Quick Fix report — each item marked ✅ or ⚠️, with generation blocked until all are ✅. This is the single most reliable enforcement mechanism available in a paste-in prompt: printing converts an easily-skipped internal step into a concrete output the model must produce token by token, and gives the user a visible point to catch errors. It does not make compliance 100% certain — an LLM can still mark an item ✅ incorrectly — but it substantially raises compliance.

- **Edit Q — Long-name shortening option (Module 06).** New optional rule: if the user's full name is very long, the prompt offers a shortened form on the resume (recognizably related to their real name, never an invented alias), with a one-time reminder that full legal name is needed later for contracts, background checks, and HR onboarding. Verified against 2025-2026 career-services sources confirming a resume is not a legal document and preferred/shortened names are acceptable.

- **Edit R — Quick Fix path parity (Module 08).** Quick Fix Mode now runs the same structural checks as the Full Rewrite: header order (job title first), photo recommendation (region-aware — remove for Western markets, keep for Iranian), full tailoring discipline (remove non-matching content), and skill-bar removal. Previously these were only enforced in the Full Rewrite path.

- **Edit S — Bullet length: tighten, don't split (Module 03).** Added word-count guidance per seniority level (entry ~10–18, mid ~15–25, senior ~20–30, executive ~25–35 words). When a bullet runs long, the fix is to cut padding words — NOT to split one accomplishment into two bullets, which is an AI-tell. Splitting is allowed only when a bullet genuinely merges two distinct accomplishments. Relevant keywords, tools, and metrics are never dropped to save length.

- **Edit T — Section order calibration + single Skills section (Module 07).** Section order is now explicitly calibrated by seniority and posting rather than fixed: experienced candidates in skills-driven roles get Skills before Education; new graduates and credential-gated roles (PhD, academia) keep Education before Skills. Certifications, Languages, and Interests group at the end as "Additional Information". The old split into separate "Professional Skills" and "Technical Skills" sections is replaced by a single Skills section — soft skills are demonstrated through experience bullets, not listed as self-claims. Summary length now has explicit word-count guidance (~60–100 words English, ~80–120 Persian).

### Triggered by
- A resume produced by Gemini Pro (`cvtest.pdf`) that showed: name-first header (job title should lead), an over-long Summary, over-long bullets, invented skill terms in a "Professional Skills" section, and source contamination — most of which were violations of rules that already existed, prompting Edit P to make rule-enforcement visible and harder to skip.

---

### Added (craft improvements, Edits U, V, W, X)

A follow-up review of the `cvtest.pdf` correction round produced four more edits:

- **Edit U, Name-shortening refined: English resumes only, ask-first flow (Module 06).** The long-name handling rule (Edit Q) now applies ONLY to English-language resumes, Persian resumes always use the user's full name, since name shortening is a Western/English resume convention with no benefit in the Iranian market. The flow also changed: when a name is long, the prompt now asks the user first whether they have a preferred short form; it proposes names only if the user explicitly says they are unsure and asks for suggestions, in which case it generates 10 options, each built strictly from elements of the user's real name.

- **Edit V, Skills section moves up (Module 07).** The Skills section now sits directly after the Professional Summary and before Professional Experience, for every candidate and both languages. Previously Skills sat lower (after Experience or after Education). A recruiter scanning the resume hits the skills match right after the summary. Education placement remains the one calibrated decision: after Experience for experienced candidates, or right after Skills for new graduates and credential-gated roles.

- **Edit W, Drop dates on older education (Module 07).** Completed education that ended more than about two years before the current year now has its start and end dates removed, the degree, field, institution, grade, and thesis all stay, only the date range is dropped. This is a rolling window tied to the current year (in 2026, education before 2024 loses dates; in 2027, before 2025; and so on). Education currently in progress keeps its dates. Applies to both languages.

- **Edit X, Ban the em-dash and en-dash in all output (Module 02).** Heavy long-dash use is one of the most recognizable signs of AI-generated text, and a resume that reads as AI-generated loses the candidate credibility. The em-dash and en-dash are now banned everywhere in generated output, resumes, reports, and conversational messages. The ordinary hyphen is kept, but only inside genuine compound words ("self-centered", "human-centric") and as a separator where one is genuinely needed. Where a long dash would have been a separator, the prompt now uses a comma, the word "to", or a sentence break. All thirteen modular files and every prompt variant were swept to remove existing em-dashes and en-dashes from the prompt text itself, so the instruction text does not model the very habit it bans.

### Triggered by
- Review of the `cvtest.pdf` correction, plus the observation that em-dash-heavy output is an instant AI-generated tell on a resume.

---

### Added (Academic CV mode, build script, compressed variants)

This release adds a dedicated academic-application path, a build system, and compressed prompt variants.

- **Academic CV mode.** PhD, postdoc, fellowship, and faculty applications now have dedicated prompts, `master-prompt-en-academic.md` and `master-prompt-fa-academic.md`. An academic CV is a different document from an industry resume: it leads with Education and Research Experience, uses an academic section set (Research Interests, Research Experience, Publications, Teaching, Awards, Presentations, Academic Service, Referees), follows the academic length norm (2 pages typical for a new researcher, up to 4 with a substantial publication record), and treats professional employment as secondary unless it supports the research. Two new modules support this: `07_academic_output.md` (academic CV output format with conditional sections, the academic length norm, and the referees carve-out) and `01_academic_interview.md` (a 12-question academic discovery interview covering research interests, methods, publications, teaching, and program fit).
  - **Conditional sections:** every section below the header appears only when the candidate genuinely has content for it. A PhD applicant with no publications gets no Publications section, rather than an empty heading.
  - **Referees carve-out:** the industry rule banning "References available on request" does NOT apply to academic CVs, which may name referees with contact details or use the "available on request" line.
  - **Detection:** industry prompts detect academic-sounding postings and recommend the academic prompt instead of silently switching. The universal prompt includes a lighter academic branch and points users to the dedicated academic files for serious applications.

- **Build script (`build.py`).** Every master prompt is now generated from the shared modules by a build script, rather than hand-assembled. Editing a module and running `python build.py` regenerates all prompts consistently. `--check` verifies prompts are up to date; `--list` shows the module recipe per prompt. This removes the manual cross-file propagation that previously risked inconsistency and breakage.

- **Compressed prompt variants.** Every master prompt over ~500 lines now has a compressed twin (same filename with `-compressed` before the extension). The compressed variant keeps every rule but strips worked examples, rationale, and repetition, roughly one fifth the length of the full prompt. Compressed variants are for LLMs that lose earlier instructions on long prompts (free-tier models, smaller context windows, long sessions). The full prompt remains preferred when the LLM can handle it, since its examples help the model apply the rules. Compressed module sources live in `modules/compressed/`.

- **Documentation.** `prompts/README.md` rewritten with a decision guide and the full prompt inventory (industry, academic, universal, compressed, V4). Main `README.md` Quick Start updated with the academic prompts and compressed variants.

### Triggered by
- A real EngD application test (academic posting run through an industry prompt) that surfaced the need for a distinct academic-CV document type, and the recurring observation that long prompts degrade LLM reliability mid-conversation.

---

## [4.1.0] — 2026-05-18

### Added — path-specific prompts (recommended approach)

Free-tier and Pro LLMs were hitting context limits mid-conversation with the long universal prompt. Real-world test from Gemini Pro showed token-burn even before the user could finish the interview. Path-specific prompts solve this by excluding content irrelevant to the user's specific use case.

Four new prompt files:

- **`prompts/master-prompt-en-full.md`** (~1,600 lines, 27% smaller than universal) — English resume + Full Rewrite Journey. Excludes Module 04B (Iranian conventions), Persian banned words, Persian RTL rendering, Persian output format, Quick Fix Mode.
- **`prompts/master-prompt-en-quickfix.md`** (~1,280 lines, 42% smaller) — English resume + Quick Fix Mode. Excludes the 12-question interview, Honesty Audit, full generation flow, and all Persian content.
- **`prompts/master-prompt-fa-full.md`** (~2,020 lines, 8% smaller) — Persian resume + Full Rewrite Journey. Excludes Module 04A (Western conventions) and Quick Fix Mode. Smaller savings because Persian outputs need the full Module 02 (bilingual banned words), full Module 04B, and full Module 07 (with both output formats).
- **`prompts/master-prompt-fa-quickfix.md`** (~1,560 lines, 29% smaller) — Persian resume + Quick Fix Mode. Excludes the 12-question interview, Honesty Audit, full generation flow, and Module 04A.

The universal `master-prompt.md` (~2,200 lines) stays as the comprehensive fallback for users who want all paths in one file or cross paths mid-conversation.

### Changed
- README.md Quick Start section restructured around path selection
- `prompts/README.md` rewritten with a decision tree and full file inventory
- `docs/how-it-works.md` and `docs/faq.md` updated to mention path-specific approach

### Triggered by
- Real-world Gemini Pro test (V4 variant) hitting context limits early in the conversation
- User feedback that even Claude Pro and Gemini Pro hit token limits with the universal prompt
- Need for a free-tier-friendly approach that doesn't sacrifice rules

---

## [4.0.0] — 2026-05-15

### Changed (research-backed corrections)
- **Page length rule is now seniority-calibrated, not language-calibrated.** Previous rule said English = 1 page, Persian = 1–2 pages. Research from Jobvision (2 pages standard since 2022), IranTalent (1 page is for entry-level only), and 2025 Western surveys (82% of HR prefer 1–2 pages, 51% explicitly prefer 2) showed the same seniority calibration applies regardless of language. New rule: entry = 1, mid = 1–2, senior = 2 typical, executive = 2–3. Avoid 1.5 pages (worst length per multiple sources).

### Added (craft improvements)
- **Universal storytelling principle** in Module 03. Bullets carry voice and judgment at every seniority level — junior bullets show small-scope thinking, mid-level shows scope of judgment, senior+ shows strategic approach. Previously framed as senior-specific.
- **Explicit AI-tells list** in Module 07 Step 1.5. Parallel structure overuse, predictable adjective chains, generic transitions ("Furthermore"), compulsive action-verb sentence starts, formal-register-when-casual-fits, buzzword soup. Was buried inline; now structured and prominent.
- **Senior-level summary craft note** in Module 07 Step 1.5. For 7+ years experience, summary should hint at HOW the person thinks (philosophy, approach, judgment) — not just deliverables. Use Q8 answer as raw material.
- **Story material usage instruction** at end of Module 01. Tells LLM that Q3/Q6/Q7/Q8 collect concrete moments and the user's actual phrasings; resume must weave these in, not flatten them into generic claims.
- **Natural Persian prose section** in Module 04B — the most significant V4 addition. Addresses the empirical observation that v3.1 Persian outputs felt AI-generated even when no banned word appeared. Lists five specific rhythm patterns to avoid (parallel-structure with noun-form verbs, formal register where casual fits, English-syntax mirroring, predictable summary openers, اضافه chains). Encourages emphatic ask for user's Persian writing sample at Step 1.5. Adds harder iteration loop for Persian summaries.
- **Module 02 pointer note** clarifying that banned-words catches vocabulary, not rhythm — points to Module 04B for Persian-specific rhythm guidance and Module 07 for AI-tells.
- **Gap Visibility step in Module 06 (Edit F).** New informational step that fires after the Phase 1 brief and before the Depth Choice question. Surfaces hard-skill gaps from silent keyword classification, tagged by priority (🔴 Must-have / 🟡 Nice-to-have / 🟢 Implied) with rough time estimates and demonstration paths. **Strictly informational and non-advisory** — acknowledges applying with gaps is normal, never says "don't apply" or "you're not ready," never makes outcome predictions. User can proceed to tailoring directly or preview Module 09 Part A's full plan first. Either path continues to Depth Choice. This is a preview snapshot, NOT a duplicate of Module 09 Part A — that step still fires opt-in after resume delivery with the full development plan, specific learning paths, and demonstration options. Module 09 Part A gains a cross-reference note explaining the relationship.

### Architecture — three V4 variants for A/B/C testing
- **V4-Lean** (~2,257 lines): full v3.1 content + V4 craft edits + compressed Style B audit. Tests "less is more on the audit specifically."
- **V4-Compressed** (~442 lines + 461-line separate documentation): actions-only prompt + maintainer-only companion file. Tests "imperative-only beats verbose."
- **V4-Restated** (~2,354 lines): full content + V4 edits + phase-boundary recaps before Modules 01, 07, 08. Tests "redundancy at the right moment."

### Triggered by
- Reyhaneh's external research with Persian recruiters confirming the seniority-based page length rule
- Web research validating across credible Iranian platforms (Jobvision, IranTalent) and Western sources (2025 HR survey n=1013, ResumeGo, Monster/Kim Isaacs, techinterview.org)
- Empirical observation that v3.1 Persian outputs felt AI-generated (the rhythm issue)
- The two-fold storytelling principle from a recruiter's Twitter post: "show how you think" + "storytelling matters"

---

## [3.1.0] — 2026-05-12

### Added
- **Pre-Generation Audit** — mandatory checklist that runs before any resume output (Module 00)
- Persian/English mixing rules with translation test and balance metric (Module 04B)
- RTL technical rendering rules for docx/HTML output (Module 04B)
- Persian banned-word additions: «به تنهایی», «از صفر», «من ساختم», «تسلط کامل» (Module 02)
- Persian action verb format note clarifying Form A (noun-form) and Form B (conjugated) (Module 02)
- English banned-word additions: World-class, Visionary, Strategic thinker, Spearheaded (Module 02)
- Down-calibration guardrail preventing over-trimming of senior experience (Pre-Generation Audit)

### Triggered by
- Informal testing by Tester 2 (backend dev applying to HE Space Italy posting)
- Failures observed: wrong header, over-translation, RTL rendering breakage, CTO-flavored content for mid-level role

---

## [3.0.0] — 2026-05-08

### Added
- **Evidence Rule** — every keyword classification must quote the source line (Module 06)
- **Domain-Term Protection** — distinguishes empty self-praise from legitimate field terminology (Module 06)
- **Counter-Evidence Scan** — must scan all resume layers before declaring industry mismatch (Module 06)
- **Universal Copy-Pasteable Rule** — every suggestion in Quick Fix Mode must include a ready-to-paste template (Module 08)
- **Number-Sourcing Rule** — every specific number must trace to resume / answer / placeholder / flag (Module 08)
- **Source-from-Resume-First Rule** — scan resume for missing values before asking user (Module 08)
- **Anti-Lossy-Paraphrasing Rule** — preserve user's original specificity (Module 08)
- **Iranian Platform Submission Guidance** — Jobvision, Jobinja, IranTalent, Karboom, E-Estekhdam (Module 04B)

### Triggered by
- Formal Test 1 with Tester 1 (social media manager applying to [Target Company] posting on Jobvision)

---

## [2.4.0] — 2026-04-30

### Added
- Adaptive language detection at conversation start
- Vague-posting handling with web-search offer
- Vertical (single-column) default for markdown output
- Summary tone-and-voice preference step with iteration
- Opening honesty encouragement before interview
- Strong disclaimers for honesty audit and course recommendations

---

## [2.3.0] — 2026-04-22

### Added
- Module 09 — opt-in post-resume coaching (skill plan + interview prep)

---

## [2.2.0] — 2026-04-15

### Added
- Adaptive Question Customization Layer in interview

---

## [2.1.0] — 2026-04-08

### Added
- Quick Fix Mode as an alternative to Full Rewrite Journey

---

## [2.0.0] — 2026-04-01

### Added
- Bilingual modular architecture
- Eleven SKILL.md modules
- Hybrid single-file version for sharing

---

## [1.0.0] — 2026-03-15

### Added
- Initial prompt with single-column and two-column DOCX templates
- Basic English-only resume tailoring
