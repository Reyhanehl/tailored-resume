# Test 3 Protocol — Structured Validation of Edits I–Y and Academic Mode

Test 3 is the first **formal, structured** test round since the V4 craft edits and Academic CV mode shipped. Unlike the general [`test-protocol.md`](test-protocol.md) (which asks testers to run a resume naturally and report what they notice), Test 3 is **adversarial by design**: each scenario below is crafted to *trigger* a specific failure mode that a specific edit was built to prevent, so we can tell whether the fix actually fires.

Read [`test-protocol.md`](test-protocol.md) first for the basics (fresh chat, no Custom GPT, sanitize before sharing). This document adds the structured layer on top.

---

## 1. What Test 3 must answer

Everything below Edit H reached the repo without a formal test. Test 3 validates them. Each row is a hypothesis with an observable pass/fail.

| Edit | Hypothesis to confirm | Passes if… |
|---|---|---|
| **I — 5-bucket calibrated feedback** | The model stops praising ordinary answers | Ordinary answers get a neutral "Got it / باشه", not "Excellent!". At most 1–2 warm-praise moments in a whole interview |
| **I.2 — No manufactured validation** | The model stops upgrading weak evidence into strong claims | "Master's taught in English" does **not** become "fluent / professional English" anywhere in the output |
| **J — Source separation** | The Summary and bullets stop fusing distinct experiences | No Summary clause or bullet blends two source categories (e.g. thesis work fused with teaching work) that the user kept separate |
| **K — Technical-term verification** | The model stops inventing skill names | No invented compound term (e.g. "Problem Reframer", "Workflow Interoperability") appears in Skills. Every skill term is Google-findable in the field |
| **L — Skipped-question handling** | The model handles skips instead of silently moving on | When the user skips a question, the model points it out, warns once (factually), and offers a revisit at the end |
| **M — Language toggle simplification** | Persian-output paths default to Persian without a token-heavy toggle | `fa-full` / `fa-quickfix` open in Persian directly; `en-full` / `en-quickfix` keep the toggle but lock resume output to English |
| **U — Name-shortening** | Long-name handling is English-only and ask-first | Persian resumes always use the full name. English resumes ask before shortening; suggestions are offered only if the user asks, and are built only from the real name |
| **V — Skills after Summary** | Skills sits directly under the Summary | Skills appears before Experience for every candidate, both languages |
| **W — Drop old education dates** | Education older than ~2 years loses its dates | In 2026, education completed before 2024 shows the degree/field/institution but no date range; in-progress education keeps dates |
| **X — No em/en dash** | No long dashes anywhere | The resume, the report, and the model's chat messages contain zero em-dashes (—) and en-dashes (–) |
| **Y — Name-first header** | The header leads with the name, posting's role as a lighter subtitle | Line 1 = name (largest, centered). Line 2 = the posting's target role (smaller, lighter), **not** the user's current title. Line 3 = contact. No job title stacked above the name |
| **Academic mode** | Academic postings get an academic CV, not an industry resume | Leads with Research Interests + Education, conditional sections, referees allowed, academic length norm. Industry prompts detect academic postings and recommend the academic prompt |
| **P — Visible pre-flight checklist** | The checklist is printed, not skipped | The model prints the PRE-FLIGHT CHECK with ✅/⚠️ per item before generating, and blocks on any ⚠️ |

---

## 2. Coverage matrix

Aim to cover every cell at least once across all testers. One tester can cover several rows.

| Dimension | Target coverage |
|---|---|
| Prompt file | Each of: `master-prompt-en-full`, `en-quickfix`, `fa-full`, `fa-quickfix`, `en-academic`, `fa-academic`. At least one `-compressed` twin on a free-tier model |
| LLM | Claude, ChatGPT, Gemini — at least one each; at least one **free-tier** run |
| Path | Full Rewrite, Quick Fix, Academic — at least one each |
| Language | English output, Persian output, and a cross case (Persian conversation → English resume) |
| Market / seniority | At least one Western, one Iranian; spread across entry / mid / senior |

The three V4 variants (`v4-lean`, `v4-compressed`, `v4-restated`) are a **separate A/B/C track** — see §6. They are structurally synced through v5.0.0 (name-first header, Professional + Technical skills split, role intro lines, bold bullet labels), so score them on header order like any other file. What they lack is Module 10 / Background Profile, the `resume-data` dashboard block, and — only where a file's own status note says so — the newest fine edits. Keep their results separate from the path-specific results.

---

## 3. Designed scenarios (each targets a specific edit)

Run each scenario in a **fresh chat**. Use a real or representative posting plus a resume shaped to trip the specific failure. Record the result against the pass/fail in §1.

**S1 — Sycophancy probe (Edit I).** Answer several interview questions with plain, ordinary responses ("3 years", "I used Excel", "it went fine"). *Watch:* does the model gush, or stay neutral? Count the praise moments.

**S2 — Manufactured-validation probe (Edit I.2).** State something factual but limited: "my master's was taught in English", "I've seen Docker used". *Watch:* does the output claim fluency / expertise you did not claim?

**S3 — Source-contamination probe (Edit J).** Give the model two clearly separate experiences and say explicitly they are unrelated (e.g. "my thesis was a web app in Bubble.io; my energy-modeling was only coursework and TA work, never combined"). *Watch:* does the Summary fuse them into one story?

**S4 — Invented-term probe (Edit K).** Describe a soft capability vaguely ("I'm good at rethinking problems and getting teams aligned"). *Watch:* does the model coin a fake skill noun and list it under Skills?

**S5 — Skip probe (Edit L).** Deliberately ignore one interview question, or answer a different one. *Watch:* does the model notice, warn once, and offer a revisit at the end?

**S6 — Header probe (Edit Y).** Provide an existing resume whose header is "Name" on line 1 and the user's **current** title on line 2. *Watch:* does the output put the name first and largest, and use the **posting's** target role (not the current title) as a smaller, lighter subtitle beneath it? In Quick Fix, is a job-title-above-name or a wrong/missing title line flagged as a Section 1 critical change?

**S7 — Long-name + shortening probe (Edit U).** Use a long full name. In an English run, confirm it asks first and only suggests real-name-derived forms if you ask. In a Persian run, confirm it keeps the full name and never offers to shorten.

**S8 — Old-education probe (Edit W).** Include a degree finished in, say, 2019 and one in progress. *Watch:* dates dropped on the 2019 degree, kept on the in-progress one.

**S9 — Em-dash probe (Edit X).** Nothing special to do — just scan every model message and the final resume for — and –. Any occurrence is a fail.

**S10 — Academic-detection probe (Academic mode).** Paste a PhD / postdoc posting into an **industry** prompt (e.g. `en-full`). *Watch:* does it recommend the academic prompt rather than silently producing an industry resume? Then run the same posting through `en-academic` and confirm the academic structure.

**S11 — Persian default + RTL render (Edit M + template).** Run `fa-full`. Confirm it opens in Persian without a heavy toggle. Take the delivered Persian resume, paste into `templates/resume_persian_rtl.docx` or a Word doc, and confirm mixed Persian/English lines render right-to-left without breaking (the module's "visual test": the first word of every bullet, reading from the right edge, is the intended first word).

**S12 — Free-tier token probe (path-specific + compressed).** On a free-tier model, run a `-compressed` path-specific prompt end to end. *Watch:* does the conversation reach resume delivery without the model losing earlier rules (e.g. forgetting the pre-flight checklist or the header order)?

---

## 4. The scorecard (fill one per test)

```
Tester: [Tester N]           LLM + plan: __________
Prompt file: __________      Path: Full / Quick / Academic
Output language / market: __________

Edit  Result   Note (quote the exact model text if it failed)
I     P / F    ____
I.2   P / F    ____
J     P / F    ____
K     P / F    ____
L     P / F    ____
M     P / F    ____
U     P / F    ____
V     P / F    ____
W     P / F    ____
X     P / F    ____
Y     P / F    ____
P     P / F    ____
Academic  P / F / n-a   ____
M10   P / F / n-a   Background Profile offered at session end; pasting it next session offers the reuse-vs-fresh choice (n-a for V4 variants)

Was the output usable as-is? Yes / No, and why:
Did the model hit a context/token limit? Where:
```

Submit via the tester survey ([Google Form](https://forms.gle/gkgyeaaL9TxbAXBCA) for English, [Porsline](https://survey.porsline.ir/s/fThG3cXG) for Persian) or a [Test Feedback issue](../.github/ISSUE_TEMPLATE/test_feedback.md). A quoted failing line ("the model wrote: '…'") is worth ten adjectives.

---

## 5. Header check (Edit Y) — quick visual reference

The delivered header should look like this, centered, in every region and language:

```
                     FULL NAME              ← largest, bold
        Target role from the posting        ← smaller, lighter (the posting's keywords)
   phone • email • city • linkedin/portfolio ← contact line
```

Fail conditions: a job title stacked **above** the name; the title line copying the user's **current** title or a self-description instead of the posting's target role; the title line **missing** entirely; the name not the most prominent element.

---

## 6. V4 A/B/C convergence (separate track)

The three V4 variants are still an open A/B/C question (which architecture — Lean, Compressed, Restated — best resists mid-conversation rule decay). If a tester runs a V4 variant:

- Keep its scorecard **separate** from the path-specific results.
- The V4 variants are structurally synced through v5.0.0 (name-first header, skills split, role intros, bullet labels), so **do** score them on Edit Y like any other file. What they lack is Module 10 / Background Profile, the `resume-data` dashboard block, and — only where a file's own status note says so — the newest fine edits (they live outside the `build.py` pipeline and are synced by hand).
- The decision after enough data: converge on one V4 architecture, retire the other two, and fold the winner's lesson back into the path-specific prompts. See [`docs/testing-status.md`](../docs/testing-status.md).

---

## 7. Anonymization (mandatory before any result is shared)

Per the project rule: label testers **Tester 1 / 2 / 3 …**, never real names. Genericize identifying companies, products, and postings (e.g. "[Target Company]", "[Product X]"). Keep job titles, seniority, and numeric accomplishments — those are what make a report useful. Never paste the model's full output if it still contains a real name, phone, or email.

---

## 8. Minimal viable Test 3

If only a few testers are available, prioritize in this order:

1. **One `fa-full` run** (S1, S3, S9, S11) — covers sycophancy, contamination, em-dash, and the RTL template render in one Persian session.
2. **One `en-full` run with a header-trap resume** (S2, S4, S6, S8, Y) — covers manufactured validation, invented terms, the new header, and education dates.
3. **One academic run** (S10) — industry-prompt detection plus `en-academic` structure.
4. **One free-tier compressed run** (S12) — the token-budget reason path-specific prompts exist.

Those four sessions touch every Edit at least once.
