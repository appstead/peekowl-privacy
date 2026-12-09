"""Builds index.html (en) and uk.html from the app repository's docs/privacy.md and docs/privacy.uk.md.

Usage: python3 build.py /path/to/peekowl/docs
"""
import pathlib
import sys

import markdown

PAGE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ color-scheme: light dark; }}
  body {{ font: 16px/1.6 system-ui, sans-serif; max-width: 46rem; margin: 2rem auto; padding: 0 1rem; }}
  h1 {{ line-height: 1.2; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}
  th, td {{ border: 1px solid #8884; padding: .4rem .6rem; text-align: left; vertical-align: top; }}
  code {{ font-size: .9em; }}
  nav {{ margin-bottom: 1.5rem; }}
</style>
</head>
<body>
<nav>{nav}</nav>
{body}
</body>
</html>
"""

PAGES = [
    ("index.html", "privacy.md", "en", "PeekOwl privacy policy", '<strong>English</strong> · <a href="uk.html">Українська</a>'),
    ("uk.html", "privacy.uk.md", "uk", "Політика конфіденційності PeekOwl", '<a href="index.html">English</a> · <strong>Українська</strong>'),
]


def main(docs: pathlib.Path) -> None:
    for out, source, lang, title, nav in PAGES:
        text = (docs / source).read_text(encoding="utf-8")
        body = markdown.markdown(text, extensions=["tables"])
        pathlib.Path(out).write_text(PAGE.format(lang=lang, title=title, nav=nav, body=body), encoding="utf-8")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
