---
name: career-bio-writer
description: Draft professional bios, speaker introductions, and profile summaries from the workspace CV fact bank.
---

# Career Bio Writer

Use `cv-source/data/cv_facts.json` as the source for career facts. It is a curated public subset, not a complete CV bank. No narrative bank was migrated; avoid unverified impact or contribution claims unless the user supplies supporting evidence. Ask for the intended audience, length, and tone only when the request does not make them reasonably clear; otherwise make a concise draft and state the assumed format.

- Keep names, positions, organizations, dates, awards, and service titles faithful to the source.
- Select details that fit the requested audience. Do not turn a publication or patent count into an impact claim without support.
- Treat narrative descriptions and claims flagged for review as draft material, not verified fact. Avoid superlatives unless explicitly requested and supported.
- Keep collaborative work collaborative; do not imply sole authorship or leadership beyond the record.
- Provide the finished bio directly and identify any material ambiguity that needs user confirmation.
- When asked to create or revise the website profile summary, save it as `cv-source/summary.md` unless the user specifies another location. Run `python3 scripts/build_cv.py` to regenerate the page and PDF under `cv/`. Do not deploy or publish changes unless asked.
