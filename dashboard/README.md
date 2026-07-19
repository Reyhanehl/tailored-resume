# Dashboard, the visual viewer

> **[🇮🇷 نسخه‌ی فارسی](README.fa.md)**

A **local, offline viewer** for the prompt's output. You paste what the LLM gave you (the tailored resume, plus the Tailoring Report if you copied it too) and the page renders it as a real resume layout next to a small dashboard: keyword coverage, remaining gaps, and your interview talking points.

## How to use it

> 📥 **Opening it from GitHub:** clicking `index.html` on GitHub only shows its code, GitHub does not run web pages. Download the file first, on the repo's main page use **Code → Download ZIP** (or the **Download raw file** button on this file), then double-click `index.html`.

1. Open `index.html` in any browser (double-click it; nothing to install).
2. Finish a session with any prompt from [`../prompts/`](../prompts/), then copy the final resume output **including the Tailoring Report** from the chat.
3. Paste into the box and press **Render**.
4. Optional: **Print / Save PDF** or **Save Word (.doc)** exports exactly the rendered resume page; both downloads are automatically named with the Tailoring Report's suggested filename (Print also copies it to your clipboard for save dialogs that ignore page titles).
   - **To keep the contact links clickable in a PDF,** choose your browser's own **"Save to PDF"** (Firefox) or **"Save as PDF"** (Chrome) as the print destination. **"Microsoft Print to PDF" flattens the page and removes all links** (it also ignores the suggested filename). Turn off **"Headers and footers"** in the print dialog to drop the page numbers, date, and file path. The **Word (.doc)** export keeps links clickable regardless.
5. The parser tolerates real-LLM drift: preambles, code fences, bold-line headings, alternate bullet markers, and untagged json data blocks all parse.

Two built-in samples (English and Persian) show what the rendered result looks like; press "Load sample" to try the page without a real session.

## What it understands

- The resume structure the prompts produce: name-first header with the professional-title line, section headings, experience entries, bullets.
- The Tailoring Report sections: keywords embedded (shown as chips), gaps remaining, interview talking points, and the suggested filename. If no report is found, the resume still renders and the panel says what is missing.
- **The `resume-data` block** (v5.0.0+ prompts emit it right after the Tailoring Report; the V4 alternative architectures and older outputs do not): parsed into deeper insight cards with zero extra effort: a keyword-coverage meter (present/weak/missing out of 15), gaps grouped by priority, an honesty-audit summary, and the bullet-label-to-posting-keyword map. Sessions without the block still render the standard report cards.
- **Persian output:** detected automatically and rendered per the project's RTL rules, centered header, right-aligned body, Tahoma. Mixed Persian/English lines (GA4, Meta Ads and similar terms) render correctly.
- UI in English or Persian (toggle, top bar), light and dark theme.

## Privacy

The page makes **no network requests**. There is no server, no analytics, no tracking; your resume never leaves your computer. You can verify: it is one self-contained HTML file.

## Scope, honestly stated

This is a **viewer**, not an editor and not an LLM. It does not tailor, rewrite, or check honesty; that all happens in the prompt session. And the printed PDF from this page is for **reading and sharing**, not for ATS portals; for an ATS-safe file, put your content into the Word templates in [`../templates/`](../templates/).

> **For maintainers:** `index.html` is fully self-contained (inline CSS/JS, no CDN, no build step) so it works offline for every user. Keep it that way; do not add external dependencies. The project-wide ban on em/en dashes applies to its UI strings and samples.
