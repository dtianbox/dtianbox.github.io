# CV source for the website

- `cv.md` is the editable public CV source used for the downloadable PDF. It includes the full transferred publication, talk, and identified U.S. granted-patent inventories.
- `summary.md` contains the shorter profile wording for reuse on the site.
- `data/cv_facts.json` is the current structured CV fact bank, including 62 publications, 8 delivered talks, 63 distinct U.S. grants (minimum identified count), and the original basic career facts.
- `data/cv_narratives.json` keeps subjective contribution and role descriptions separate for editorial review.
- `review/fact_bank_review.md` is the consolidated local, gitignored review copy for the fact bank and migration notes. Keep it synchronized when updating `data/cv_facts.json`. It is not copied to the public website.
- `pdf-header.tex` provides PDF styling.

This repository is now the working CV source. The patent count is based on distinct U.S. grant numbers identified in the source inventory, excludes applications and foreign family members, and is not certified exhaustive. Review the Source candidates and reconciliation notes section in `review/fact_bank_review.md` for source-only claims that were kept out of confirmed public facts.
