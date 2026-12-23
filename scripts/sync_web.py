"""Copy the scanner's Python files into docs/try/ so the in-browser version on
swatva.org runs exactly the same code as the command line tool, and rebuild the
sample report shown on the website.

    python scripts/sync_web.py

tests/test_web_copy.py fails if this has not been run after a change.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULES = ["__init__.py", "detectors.py", "sources.py", "scanner.py", "report.py"]

# Link preview tags for the sample report on swatva.org only. Reports people
# make on their own machines stay free of them.
SAMPLE_REPORT_META = (
    '<link rel="canonical" href="https://swatva.org/sample-report.html">'
    '<meta name="description" content="A sample Swatva report for a fake college: which tables and columns hold personal data, with every value masked.">'
    '<meta property="og:type" content="website">'
    '<meta property="og:site_name" content="Swatva">'
    '<meta property="og:title" content="Sample Swatva report for a fake college">'
    '<meta property="og:description" content="Which tables and columns hold personal data, with every value masked.">'
    '<meta property="og:url" content="https://swatva.org/sample-report.html">'
    '<meta property="og:image" content="https://swatva.org/og-card.png">'
    '<meta property="og:image:width" content="1200">'
    '<meta property="og:image:height" content="630">'
    '<meta name="twitter:card" content="summary_large_image">'
)


def sync() -> None:
    dest = ROOT / "docs" / "try" / "swatva"
    dest.mkdir(parents=True, exist_ok=True)
    for name in MODULES:
        shutil.copyfile(ROOT / "swatva" / name, dest / name)
    shutil.copyfile(ROOT / "examples" / "student_list_sem3.xlsx", ROOT / "docs" / "try" / "student_list_sem3.xlsx")
    print(f"Copied {len(MODULES)} modules and the sample workbook to {dest.parent}")

    sys.path.insert(0, str(ROOT))
    from swatva.report import to_html, to_markdown
    from swatva.scanner import scan

    result = scan([str(ROOT / "sample_data")])
    page = to_html(result, home_url="./").replace("</title>", "</title>" + SAMPLE_REPORT_META, 1)
    (ROOT / "docs" / "sample-report.html").write_text(page, encoding="utf-8")
    (ROOT / "docs" / "sample-report.md").write_text(to_markdown(result), encoding="utf-8")
    print("Rebuilt docs/sample-report.html and docs/sample-report.md")


if __name__ == "__main__":
    sync()
