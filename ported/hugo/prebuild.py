#!/usr/bin/env python3
"""Hugo pre-build: decks and study views.

For every page with `type: slides`, tools/build_study.py writes
static/<section>/<name>.deck.html (the presentation) and
static/<section>/<name>.study.md, which layouts/slides/single.html renders
as the page. shared/study.css is copied to static/css/. Generated paths are
git-ignored.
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

CONTENT = HERE / "content"
SLIDES = re.compile(r'^type:\s*"?slides"?\s*$', re.M)


def main() -> int:
    decks = [p for p in CONTENT.rglob("*.md") if SLIDES.search(p.read_text(encoding="utf-8"))]
    for deck in decks:
        build_study.build(deck, HERE / "static" / deck.parent.relative_to(CONTENT))
    shutil.copy2(REPO / "shared" / "study.css", HERE / "static" / "css" / "study.css")
    print(f"prebuild.py: {len(decks)} decks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
