#!/usr/bin/env python3
"""Starlight pre-build (npm `prebuild`): decks and study views.

A deck is `_<name>.md` in a module folder (Astro skips files starting with
`_`, so the deck source is not a page itself). For each deck,
tools/build_study.py writes:

- public/modules/<m>/<name>.deck.html, the presentation, with the module's
  media/ next to it (the deck's relative image paths)
- src/content/docs/modules/<m>/<name>.md, the study view as a page; its
  "Edit this page" (editUrl) opens the deck source

shared/study.css is copied to src/styles/. Generated paths are git-ignored.
"""

from __future__ import annotations

import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "tools"))
import build_study  # noqa: E402

DOCS = HERE / "src" / "content" / "docs"
PUBLIC = HERE / "public" / "modules"
EDIT = re.search(r"baseUrl: '([^']+)'", (HERE / "astro.config.mjs").read_text()).group(1)


def main() -> int:
    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    decks = sorted(DOCS.glob("modules/*/_*.md"))
    for deck in decks:
        mod = deck.parent
        out = PUBLIC / mod.name
        meta, _ = build_study.parse_frontmatter(deck.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            deck_html, study = build_study.build(deck, Path(tmp))
            out.mkdir(parents=True, exist_ok=True)
            shutil.copy2(deck_html, out / deck_html.name)
            body = build_study.parse_frontmatter(study.read_text(encoding="utf-8"))[1]
        if (mod / "media").is_dir() and not (out / "media").exists():
            shutil.copytree(mod / "media", out / "media")
        edit = EDIT + deck.relative_to(HERE).as_posix()
        (mod / f"{deck.stem[1:]}.md").write_text(
            "---\n"
            f"title: \"{meta.get('title', deck.stem[1:])}\"\n"
            f"sidebar:\n  order: {meta.get('order', 0)}\n  badge: slides\n"
            f"editUrl: {edit}\n"
            "---\n\n" + body, encoding="utf-8")
    shutil.copy2(REPO / "shared" / "study.css", HERE / "src" / "styles" / "study.css")
    print(f"prebuild.py: {len(decks)} decks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
