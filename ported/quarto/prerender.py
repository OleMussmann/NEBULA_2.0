#!/usr/bin/env python3
"""Quarto pre-render: decks and study views.

Decks are the project's .md files (pages are .qmd). For each deck,
tools/build_study.py writes <name>.deck.html (the presentation) and
<name>.study.md (slides and notes as a page), which Quarto then renders.
The study view gets the frontmatter it needs in Quarto:

- `section-divs: false`: Quarto's heading sections would overlap the study
  view's own <section>s, and its HTML pass would then close them early
- explicit heading ids: automatic ones would repeat the slide ids
- its own "Edit these slides" link (the page's source is generated)

Generated files are git-ignored.
"""

from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "tools"))
import build_study  # noqa: E402

CONFIG = (HERE / "_quarto.yml").read_text(encoding="utf-8")
REPO_URL = re.search(r"repo-url:\s*(\S+)", CONFIG).group(1)
SUBDIR = re.search(r"repo-subdir:\s*(\S+)", CONFIG).group(1)
EDIT = f"{REPO_URL}/edit/main/{SUBDIR}/"

SECTION = re.compile(r'<section class="study-slide" id="([^"]+)">')
ATX = re.compile(r"^(#{1,6}[ \t]+.+?)[ \t]*$", re.M)
FRONT_END = re.compile(r"\A(---\n.*?\n)---\n", re.S)


def heading_ids(body: str) -> str:
    out, sid, n = [], "study", 0
    for part in re.split(r'(?=<section class="study-slide")', body):
        if m := SECTION.match(part):
            sid, n = m.group(1), 0

        def sub(h: re.Match) -> str:
            nonlocal n
            n += 1
            return f"{h.group(1)} {{#{sid}--{n}}}"

        out.append(ATX.sub(sub, part))
    return "".join(out)


def main() -> int:
    decks = [p for p in HERE.glob("modules/*/*.md") if not p.name.endswith(".study.md")]
    for deck in decks:
        _, study = build_study.build(deck, deck.parent)
        text = study.read_text(encoding="utf-8")
        head, body = FRONT_END.match(text).group(1), text[FRONT_END.match(text).end():]
        edit = EDIT + deck.relative_to(HERE).as_posix()
        body = body.replace('<p class="study-intro">',
                            f'<p class="study-intro"><a href="{edit}">Edit these slides</a> · ', 1)
        study.write_text(head + "section-divs: false\nrepo-actions: false\n---\n"
                         + heading_ids(body), encoding="utf-8")
    shared = HERE / "_shared"
    shared.mkdir(exist_ok=True)
    shutil.copy2(REPO / "shared" / "study.css", shared / "study.css")
    print(f"prerender.py: {len(decks)} decks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
