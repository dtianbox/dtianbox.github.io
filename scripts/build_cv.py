#!/usr/bin/env python3
"""Build the website CV page and its PDF from the Markdown source files."""
from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(args: list[str]) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=ROOT / "cv", help="Directory for index.html, cv.pdf, and cv.css")
    parser.add_argument("--font", default="Arial", help="Main font for the PDF")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)

    summary = ROOT / "cv-source" / "summary.md"
    cv_source = ROOT / "cv-source" / "cv.md"
    template = ROOT / "cv" / "site-template.html5"
    stylesheet = ROOT / "cv" / "cv.css"
    pdf_header = ROOT / "cv-source" / "pdf-header.tex"

    run([
        "pandoc", str(summary), "--from=markdown", "--to=html5", "--standalone",
        f"--template={template}", "--output", str(output / "index.html"),
    ])
    (output / "cv.css").write_bytes(stylesheet.read_bytes())

    markdown = cv_source.read_text(encoding="utf-8").replace("<!-- pdfbreak -->", "\\newpage")
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as temp:
        temp.write(markdown)
        temp_path = Path(temp.name)
    try:
        run([
            "pandoc", str(temp_path), "--from=markdown", "--pdf-engine=xelatex",
            f"--include-in-header={pdf_header}", "-V", "geometry:margin=0.62in",
            "-V", "fontsize=11pt", "-V", f"mainfont={args.font}", "-V", "papersize=letter",
            "-V", "colorlinks=true", "--output", str(output / "cv.pdf"),
        ])
    finally:
        temp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
