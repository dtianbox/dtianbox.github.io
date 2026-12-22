---
name: cv-tailor
description: Render the website CV PDF or tailor the workspace CV to a specific job or audience, mapping requested qualifications to supported evidence while preserving the user's chosen format.
---

# CV Tailor

Use `cv-source/data/cv_facts.json` as the source for confirmed experience, service, awards, education, and bibliography. Check evidence and source references when wording, dates, attribution, or publication details matter. No narrative bank or original LaTeX source was migrated. The source CV is Markdown at `cv-source/cv.md`; the fact bank is a curated public subset, not a complete career record.

For a job-specific request, work from the supplied job description or posting. If only a URL is given, inspect the current posting when available; do not infer requirements from the company name alone. For general audience or length changes, skip job analysis.

1. Identify the role's core requirements and any explicit hard gates. Map each important requirement to relevant evidence in `cv-source/data/cv_facts.json`; label it supported, partial, or not found. Do not treat missing evidence as proof the user lacks a qualification.
2. Select relevant records and preserve exact titles, organizations, dates, and authorship. Treat entries marked for review as unconfirmed wording until checked against their source or confirmed by the user. For event roles, include the confirmed event year and location when useful; distinguish virtual or hybrid format from the host city.
3. Reorder and rephrase only to make relevant evidence clearer. Do not add JD keywords as skills unless supported, invent metrics, upgrade publication status, or imply sole ownership of collaborative work.
4. Preserve the existing Markdown structure and visual conventions. Do not impose a one-page or ATS-specific format unless requested. Keep complete bibliographies separate from selected works and state selection criteria when useful.
5. After drafting, check each changed claim against the fact bank and source, and check dates, role chronology, author order, and any counts. If rendering is requested and available, inspect the resulting PDF for overflow, truncation, and reading order; verify extracted text preserves the content.
6. Return the tailored draft and a concise change/evidence summary, including hard gates or requirements without found evidence. Flag missing or conflicting details rather than guessing. Do not alter `cv-source/data/cv_facts.json` unless asked.

For the personal website, maintain the editable Markdown source at `cv-source/cv.md` and render the review PDF and summary page with `python3 scripts/build_cv.py`. Select representative experience, standards, academic service, awards, education, publications, and patents; preserve exact titles, dates, author order, and patent attribution. Omit private contact details such as a street address, and inspect the final PDF for page flow, clipping, extracted text, and metadata before delivery. Do not deploy or publish changes unless asked.

Whenever you update `cv-source/data/cv_facts.json`, update the consolidated gitignored local review copy `cv-source/review/fact_bank_review.md` in the same change. Keep the corresponding review section synchronized with the fact bank.

For `cv/cv.pdf`, use separate Markdown sections in this order:
- `## Standards Service` for standards development, specification editing, working groups, and reference software coordination.
- `## Academic Service` for conference roles, journal and editorial boards, professional society committees, and Fellow evaluation.

Order entries within each section by descending start year. Preserve each role once. Let Publications follow Academic Service without a forced page break.

In the web summary (`cv-source/summary.md`), include a location for every job in the Career list, using the confirmed location in `cv-source/data/cv_facts.json`. Omit section intro notes that only state record counts, source completeness, or list ordering. Keep the CV Profile brief and avoid repeating the detailed topics in Areas of Work, while retaining the top-level phrase “artificial intelligence and compression” in the Profile. Organize Areas of Work hierarchically so AI-based methods and compression topics are grouped as appropriate instead of presented as unrelated peers. On first mention in web summary or CV text, spell out Mitsubishi Electric Research Laboratories and introduce its acronym as “Mitsubishi Electric Research Laboratories (MERL)”; do the same for University of Science and Technology of China as “University of Science and Technology of China (USTC)”. Use the acronyms for later mentions when appropriate.
