---
name: tailored-resume-background-profile
description: Generates a structured, reusable Background Profile from everything the user shared during the session, so future sessions (any LLM) can skip the full interview. Offered at the end of the session via the Module 09 closing menu; detected at intake by Module 06.
---

# Module 10 - Background Profile (save once, reuse everywhere)

During the interview and conversation the user provides extensive background: roles, scope numbers, concrete stories, skills, gaps, preferences. This module packages all of it into ONE clean, structured document the user saves locally and pastes into any future session, with this prompt or any LLM, instead of repeating everything.

## When it runs

Offered in the Module 09 closing menu (option 4). Also generate it any time the user asks to "save my background / profile / answers for later."

## Generation rules (non-negotiable)

1. **Only user-confirmed facts.** The profile holds what the user actually said and confirmed, under all honesty rules. No tailored spin, no posting keywords woven in, no upgraded claims. It is the user's raw truth, not a resume.
2. **Two clearly separated parts.** Part 1, the reusable PROFILE (posting-independent; valid for any future application). Part 2, the APPLICATION RECORD of this session (posting-specific). Never mix them; Part 1 must stay clean of this posting's tailoring.
3. **Preserve the user's own phrasings** in the story bank, quoted, not paraphrased (anti-lossy rule).
4. **Language:** written in the conversation language; the top heading `# Background Profile` and field keys stay in English so any future session can detect the format.
5. **Privacy note is mandatory:** tell the user this file contains their career details; store it privately (personal drive or folder), never post it publicly, and do not include passwords, ID numbers, or salary data in it.
6. **Suggested filenames (tell the user):** Part 1: `Profile_[FirstName]_[YYYY-MM-DD].md`. If they also save Part 2: `Application_[Company]_[Role]_[YYYY-MM-DD].md`. Keeping profiles per date lets them track versions; application records organize by company and role.

**Quick Fix sessions (no interview):** build the profile from the resume, the analysis, and whatever the user shared in conversation; omit sections with no genuine content (story bank, Q13) rather than padding them.

**Quick Rewrite sessions:** build the story bank from the user's one-message answers, quoted, and the known-for and direction section from its two optional closing questions if answered.

## Structure to generate

```markdown
# Background Profile
Generated: [date] · Language: [fa/en] · By: Tailored Resume

> PRIVATE document with your career details. Store it privately; never post it publicly.
> REUSE: in any future Tailored Resume session, paste this whole file when asked for your
> current resume. The prompt will detect it, ask only what changed, skip the full interview,
> and write each new resume fresh from these facts.

## Part 1 - Reusable profile

### Identity
Name, target field(s), city/market, contact links (as the user provided them).

### Experience inventory
Per role: title, company, city, dates, the role's mandate/scope with real numbers (team,
budget, portfolio), and each confirmed achievement with its number and source (resume or
interview answer). Include the honest departure note for any career-detour role.

### Skills, with evidence level
Each skill tagged: [demonstrated] (backed by an achievement above), [claimed] (user stated,
no specific evidence yet), [familiar] (limited exposure, user's words), [learning] (learning
it now; on a resume it reads "(learning)" until the user can explain its core concepts and has
used it in practice). Never inflate a tag.

### Story bank
The concrete moments from Q3 (proud wins), Q6 (feedback received), Q7 (work style),
Q8 (problem-solving), quoted in the user's own phrasings.

### Known for and direction (Q13)
What colleagues come to them for; what they want their next role to be about.

### Education, certifications, languages
As confirmed.

### Acknowledged gaps
Skills the user openly does not have (from interviews and Gap Visibility runs), so future
sessions do not re-litigate them.

### Preferences
Summary tone/voice notes, the summary format chosen (prose or highlights), writing-sample
reference, conversation and output languages, target market(s), preferred skills format (A/B),
any format preferences given.

### Do not disclose
Everything the user marked private or not ready to be public, and any exact limit they set
("only this may appear: ..."). Every future session reads this before writing anything.

### Standing decisions
The user's own choices from this and earlier sessions, including their hand edits: titles they
chose, items they cut and do not want back, contact details to include or leave off, terms they
prefer. Future sessions follow them unless the user changes them.

## Part 2 - Application record (this session)
Company, role, date, posting's top keywords, keyword coverage result, bullet labels used,
gaps flagged for interview prep, resume filename delivered, any letter sent (and the form's
length limit). One block per application.
```

## Delivery

Output the full document in one fenced block so it copies cleanly. Then one short line: where to save it, the suggested filename, and the privacy reminder. Add one more line: keep one private folder per application with the posting text, the final resume file, its Part 2 record and any letter sent, so the next session can start from the profile plus that folder. Do not repeat the whole resume inside it; the profile is background, not the deliverable.
