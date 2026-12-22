---
name: claim-evidence-checker
description: Audit CV, bio, and professional-profile claims against the curated website CV source bank.
---

# Claim and Evidence Checker

Compare each material factual claim in the supplied draft with `cv-source/data/cv_facts.json`, then check `cv-source/cv.md` or the public source URLs in the record. This bank is curated and selected, so absence means “not found in the supplied source,” not that the user lacks the qualification. No narrative bank or original LaTeX source was migrated. Report findings in a compact table with the claim, evidence, status (supported, partly supported, unsupported, or needs clarification), and a suggested correction when appropriate.

When the user asks to fact-check the basic-facts bank or requests an `.md` fact-check copy, create a Markdown inventory of every record currently in `cv-source/data/cv_facts.json` and label it a selected public subset, not a complete career inventory. In all generated Markdown fact-check or review files, sort dated records chronologically (earliest to latest) within each section or list, using the date most meaningful for each record; sort date ranges by their start date and place undated records last. Keep subjective contribution claims in a separate section or file, never mixed into basic facts. Preserve all entries and source references in this curated bank; do not silently deduplicate. Use headings for the factual groups present in the bank. For each record, include its stable ID, factual fields, and source reference where present. Mark missing or ambiguous fields as such. Write the file where the user requests, or use a clear name such as `cv_facts_fact_check.md` in `cv-source/review/` if no location is specified. Do not edit the JSON bank during export.

For incremental maintenance of existing review files, remove a resolved discrepancy or user-rejected candidate from both the review and its matching candidate/reconciliation record when asked. Do not leave empty headings or empty candidate arrays. When the user confirms a claim, treat the user's confirmation as evidence, promote the claim to the appropriate factual record, and remove the duplicate candidate entry. Keep contributions and impact descriptions outside basic-fact exports; request evidence before adding them to the public source bank.

- Check dates, role titles, organizations, committee names, award wording, publication status, author order, patent identifiers, counts, and attribution.
- For patent claims, count distinct granted patent numbers rather than bibliography rows; separate grants from applications and foreign family members. Treat a patent record as externally verified only when its relevant fields have been checked against an official USPTO record, and distinguish a minimum identified count from an exhaustive total.
- Distinguish directly stated facts from narrative or impact descriptions marked for review.
- When checking against a job description, map each requirement to evidence and keep "not found in the supplied sources" distinct from "the candidate does not have this qualification." Do not manufacture a gap or a match.
- Treat the CV and bibliography as the available evidence, not independent verification. Say when a claim is source-supported but externally unverified.
- Flag duplicate `record_id` values or repeated publication and patent records; do not count duplicate records twice.
- Suggest the smallest accurate rewrite for unsupported or overstated language. Do not silently change the user's draft or research outside the supplied sources unless requested. Store local review exports in `cv-source/review/`; this directory is gitignored and must not be copied into the public site.
