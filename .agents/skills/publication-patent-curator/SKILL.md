---
name: publication-patent-curator
description: Curate the CV fact bank, including papers, delivered talks, patents, other career facts, and human-readable review exports.
---

# Publication and Patent Curator

Treat `cv-source/data/cv_facts.json` as the curated public source bank for basic career facts. It contains selected records only. No narrative bank or full bibliography/patent inventory was migrated. Do not put evaluative descriptions or impact claims in the basic-facts bank. Keep publications, delivered talks, and patents distinct. Publication records use `publication_type` (journal article, conference paper, or book chapter); book chapters store the container in `book_title`, not a venue field. Preserve title, author order, venue or book title, year, patent identifier, DOI, and other factual metadata; do not silently repair apparent errors.

Store confirmed personal profile URLs (for example, Google Scholar and LinkedIn) under `person.online_profiles` in `cv-source/data/cv_facts.json`. Keep user-confirmed links in local review copies, and use the profile URLs as the actual hyperlink targets in CV renderings.

For talks, keep the year in `year`, an event name in `venue_or_organization` when one is known, and the city or location in `location`. Do not repeat the year in the event name. Store month separately when available. Use `organization` only for a distinct host organization; omit it when it merely repeats the event name. If the record identifies only a host organization, omit the event/venue field rather than duplicating the host there.

When selecting works, use the user's topic, audience, date range, or requested count. State the selection rule and distinguish selected items from a complete bibliography. Do not call a work published, accepted, or granted unless the evidence supports that status.

For confirmed roles and positions, use structured `start_year`/`end_year` or `start_date`/`end_date` fields as supported by the evidence. Do not duplicate these with a `period_as_stated` field. Keep the source's message or document date attached to the evidence when it is not known to be the actual role start date. Use `date_note` only for meaningful precision caveats; for unverified source-only claims, use `reported_period` in the candidate section.

For conference and workshop service, keep the role, event year, and location clear. Record city and country when known; record virtual or hybrid format separately or in the location note when it changes how the place should be described. Use the official committee title when an event source supplies one. For a paper award, preserve the award category and runner-up placement exactly, and link to the related publication by its stable record ID when available.

When a user confirms a candidate claim, promote it into the appropriate canonical fact record and remove its duplicate from the candidate section in the local review export. When a candidate claim is removed at the user's request, remove both copies. Do not retain resolved discrepancies as active review notes; omit candidate or discrepancy headings and empty JSON arrays when they contain no entries.

## Fact-bank review exports

When the user asks to review or fact-check the bank, maintain local Markdown review copies under `cv-source/review/` alongside `cv-source/data/cv_facts.json`. This directory is gitignored and must not be copied to the public website:

For every generated review `.md` file, order records chronologically from earliest to latest wherever a meaningful date exists, within each relevant section or list. Choose the date appropriate to the record (for example publication year, event date, grant date, or role start date); for date ranges, sort by start date. Put undated records after dated records and preserve the existing section grouping and field conventions.

- `publications.md` covers publications only; show each author's name separated by semicolons, keep year in its own field, and display a book chapter's containing book as **Book**, not **Venue**.
- `patents_granted.md` covers the granted-patent inventory and its count caveats.
- `talks_delivered.md` covers delivered talks only. Show year and month separately; use **Event / venue** for a specific event and **Host organization** only when distinct. Keep location separate and omit an event/venue value when only the host is known.
- `basic_facts.md` covers factual professional-profile statements, positions, service and leadership, awards, education, skills, and languages. Do not include a `professional_profile` section or a personal-profile `Source` note in `basic_facts.md`; broad self-descriptors belong outside the basic-facts review. Include useful external source and evidence links, but omit `cv-source/cv.md` line references from the review export and fact bank; preserve substantive external evidence. Put unverified Drive claims and source conflicts in a clearly separate candidate/reconciliation section; do not present them as established facts. Remove resolved notes when the user asks, and omit empty candidate/reconciliation sections.
- `contributions_and_descriptions.md` reviews subjective contribution narratives and impact claims stored in the optional narrative bank (not present in this repository). Keep these out of the basic-facts review and label them for editorial/evidence review.

Keep each local review copy under `cv-source/review/` synchronized with the fact bank when its underlying records change. This directory is excluded from Git because it may contain private review notes. The committed source bank is curated and selected, not exhaustive; do not imply complete publication or patent coverage. Do not invent omitted records; ask for the source material when the user requests a complete inventory. A review export is for user checking; do not treat it as an independent source or add import-only BibTeX keys, source-line IDs, or copied-from-source status fields back into the canonical fact bank.

Format for the requested output (CV, bio, application, web profile, or citation style). For missing or inconsistent metadata, mark the field for review rather than inferring it. Do not rely on legacy BibTeX keys or source-line references; no original BibTeX file was migrated. Remove local source-file line locators from `cv-source/data/cv_facts.json` and review exports; retain public evidence links and meaningful provenance.

## Paper-list maintenance

When asked to update or fact-check the paper list:

- Search Google Scholar for candidate papers when available, following the user's preference to use its title record when found. Confirm bibliographic details against the publisher's article page or DOI record when available; for IEEE work, check IEEE Xplore. Treat Scholar and other aggregators as discovery sources, not conclusive evidence of publication status.
- Match candidates using DOI where available; otherwise compare title, author list, venue, year, coauthors, and topic. Do not merge a conference paper, journal extension, preprint, or same-title work solely because their titles are similar. Preserve ordered authors and the publication's exact title.
- Keep author names as separate items in the JSON `authors` array. In flattened Markdown, separate authors with semicolons because names may themselves use commas (`Family, Given`).
- Preserve a BibTeX `organization` separately from `venue_or_organization` when both are present, even when the organization appears redundant (for example, a venue already names IEEE). This keeps source metadata available for later export.
- Keep publication year in the numeric `year` field. Do not include that year in `venue_or_organization`; use a consistent venue name across editions, and preserve meaningful distinctions such as a workshop qualifier in a separate field.
- Identify book chapters explicitly (for example, `publication_type: "book_chapter"`). Store the containing book in `book_title`, not `venue_or_organization`; keep chapter title, book title, editors, publisher, and publication year in their respective fields.
- Distinguish published, accepted, in-press, preprint, and submitted status only when the evidence supports it. Mark title or metadata mismatches and likely same-name papers for review rather than guessing.
- Reconcile candidates with the curated fact bank using stable `record_id` values. Keep external evidence links when they support verified facts; do not reintroduce source-file paths, legacy BibTeX keys, or import-status fields into records.
- For a requested inventory or fact-check export, include the search date, selection/count basis, title, ordered authors, venue, year/date, DOI, and evidence links where available. Show year as its own field in publication review exports. State when Scholar did not return a usable record or when a candidate could not be independently confirmed.

## Patent inventory maintenance

When asked to update or fact-check the patent list:

- Treat each distinct U.S. grant number as one grant record. Deduplicate by patent number, not title; related continuations with different grant numbers count separately. Keep applications and foreign family members out of a U.S. granted-patent count.
- Use USPTO grant records (Official Gazette entries or grant PDFs) as the primary source for patent number, title, inventors, issue date, and assignee. Use sources such as Google Patents or Justia to discover candidates and cross-check details, but label records according to the evidence actually reviewed.
- Reconcile patent records in `cv-source/data/cv_facts.json` with the normalized grant inventory. Do not count talk records, malformed patent notes, or duplicate bibliography records as grants. Maintain the grant records in the curated fact bank; never characterize its selected grants as a complete inventory; generate citation-format outputs from these facts only when requested.
- For candidate identity, compare assignees, co-inventors, organizations, and relevant career dates. Keep uncertain same-name matches out of the confirmed list and record them as unresolved candidates instead of silently including or discarding them.
- Record each grant's stable patent number, title, ordered inventors, issue date, assignee as listed, and source URLs. Distinguish a source-listed record from one whose bibliographic fields were checked against the USPTO record.
- Report the search date and the exact count basis. If coverage is based on name searches or incomplete sources, describe the total as a minimum identified count, not exhaustive. Do not imply that grant count indicates current enforceability.
- When the user asks to maintain the list, update both the structured bank and its existing or requested Markdown inventory when available. The Markdown should expose the count caveat, source links, and unresolved identity questions for review. Do not modify a connected Drive copy unless the user requested the list update there or otherwise authorized the write.
