# dtianbox.github.io

Personal website and CV workspace.

## CV workflow

- `cv-source/summary.md` is the short website profile.
- `cv-source/cv.md` is the editable public CV source.
- `cv-source/data/cv_facts.json` contains the selected public source records used by the CV skills in `.agents/skills/`.
- `cv/` contains the generated `/cv/` profile page, stylesheet, and downloadable PDF.
- Local review exports belong in `cv-source/review/`; Git ignores that directory. Do not put private review notes in the public repo.

After changing the summary or CV source, run:

```sh
python3 scripts/build_cv.py
```

The script requires Pandoc and XeLaTeX. It rebuilds `cv/index.html` and `cv/cv.pdf`. The PDF uses the Markdown source and a small styling header; the original LaTeX CV is not needed. This repository does not deploy automatically from the local build script.
