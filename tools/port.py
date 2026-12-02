#!/usr/bin/env python3
"""Port a NEBULA content repo to one generator's native format.

    python3 tools/port.py {quarto,hugo,starlight} OUT [--content DIR]

This is the one-time migration tool: its output is what a lesson repository
would contain after moving off NEBULA. Changes, the same for all three:

- the module's first page, if it is an `info` page (the learning
  objectives), is merged into the module's index page, which becomes the
  module's landing page; the index body (the thumbnail's photo credit)
  follows it as a "Thumbnail:" line
- frontmatter uses the generator's own fields (see the per-generator
  writers below)
- NEBULA's root-absolute links (/modules/<m>/<page>, /main/<page>) become
  relative links to the ported files; links to modules that are not in the
  content go to the module's current NEBULA site
- exercise pages get the generator's own box (Quarto callout, Starlight
  aside); in Hugo, `type: exercise` selects a layout
- slides stay reveal.js Markdown; only their frontmatter changes
- media/ folders are copied as-is

The ported tree is written into OUT (existing files of the same name are
replaced; nothing else is touched).
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nebula_content import (  # noqa: E402
    Module, Page, Source, load, rewrite_site_links, thumbnail_credit, yaml_str,
)

REPO = Path(__file__).resolve().parent.parent
SIBLING_LINK = re.compile(r'(?P<pre>\]\(|href=")(?P<stem>[\w-]+)\.md(?=[#)"])')


# --- shared ------------------------------------------------------------------

@dataclass
class Target:
    """A ported file and the URL other pages use to link to it."""
    file: str   # path in OUT
    link: str   # what a link points at (file for Quarto/Hugo, URL for Starlight)


def landing(mod: Module) -> Page | None:
    """The page merged into the module's index: its first page, if `info`."""
    return mod.pages[0] if mod.pages and mod.pages[0].type == "info" else None


def front(fields: dict[str, object]) -> str:
    """YAML frontmatter; nested dicts one level deep."""
    def val(v: object) -> str:
        if isinstance(v, bool):
            return "true" if v else "false"
        if isinstance(v, (int, float)):
            return str(v)
        if isinstance(v, list):
            return "[" + ", ".join(val(x) for x in v) + "]"
        return yaml_str(str(v))

    lines = ["---"]
    for k, v in fields.items():
        if isinstance(v, dict):
            lines.append(f"{k}:")
            lines += [f"  {kk}: {val(vv)}" for kk, vv in v.items()]
        else:
            lines.append(f"{k}: {val(v)}")
    return "\n".join(lines + ["---", ""])


def num(meta: dict, key: str = "order", default: float = 0) -> int | float:
    try:
        f = float(meta.get(key, default))
    except ValueError:
        return default
    return int(f) if f.is_integer() else f


class Porter:
    """Generator-independent walk; subclasses say where things go and how
    frontmatter, exercises and links look."""

    name = ""

    def __init__(self, src: Source, out: Path) -> None:
        self.src, self.out = src, out

    # where things go
    def module_index(self, mod: Module) -> Target: raise NotImplementedError
    def page(self, mod: Module, p: Page) -> Target: raise NotImplementedError
    def main_page(self, p: Page) -> Target: raise NotImplementedError

    # what they contain
    def index_front(self, mod: Module) -> dict: raise NotImplementedError
    def page_front(self, mod: Module, p: Page) -> dict: raise NotImplementedError
    def main_front(self, p: Page) -> dict:
        return {"title": p.meta.get("title", p.stem), "order": num(p.meta)}

    def exercise(self, body: str) -> str:
        return body

    def relative(self, target: str, from_file: str) -> str:
        """Link from the ported file `from_file` to `target` (both in OUT)."""
        return posixpath.relpath(target, posixpath.dirname(from_file))

    # --- the walk
    def resolve_links(self, body: str, from_file: str) -> str:
        def resolve(path: str) -> str | None:
            parts = path.strip("/").split("/")
            if parts[0] == "main" and len(parts) == 2:
                p = next((q for q in self.src.main_pages if q.stem == parts[1]), None)
                if p:
                    return self.relative(self.main_page(p).link, from_file)
            elif parts[0] == "modules" and len(parts) >= 2:
                mod = self.src.module(parts[1])
                if mod is None:
                    return self.src.upstream_site + path
                p = None if len(parts) == 2 else next(
                    (q for q in mod.pages if q.stem == parts[2]), None)
                if p is None or p is landing(mod):
                    return self.relative(self.module_index(mod).link, from_file)
                return self.relative(self.page(mod, p).link, from_file)
            print(f"port.py: unresolved link {path} in {from_file}", file=sys.stderr)
            return None

        return rewrite_site_links(body, resolve)

    def write(self, target: Target, meta: dict, body: str, mod: Module | None = None) -> None:
        f = self.out / target.file
        f.parent.mkdir(parents=True, exist_ok=True)
        if mod is not None:   # relative links to a sibling page: reading.md
            body = SIBLING_LINK.sub(rf"\g<pre>/modules/{mod.slug}/\g<stem>", body)
        body = self.resolve_links(body.strip() + "\n", target.file)
        f.write_text(front(meta) + "\n" + body, encoding="utf-8")

    def port_module(self, mod: Module) -> None:
        idx = self.module_index(mod)
        first = landing(mod)
        body = first.body.strip() if first else ""
        credit = thumbnail_credit(mod)
        if credit:
            body += f"\n\n*Thumbnail:* {credit}\n"
        self.write(idx, self.index_front(mod), body, mod)
        for p in mod.pages:
            if p is first:
                continue
            body = self.exercise(p.body) if p.type == "exercise" else p.body
            self.write(self.page(mod, p), self.page_front(mod, p), body, mod)
        self.copy_media(mod.dir / "media", self.out / posixpath.dirname(idx.file) / "media")

    def copy_media(self, src: Path, dest: Path) -> None:
        if src.is_dir():
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(src, dest)

    def run(self) -> None:
        for mod in self.src.modules:
            self.port_module(mod)
        for p in self.src.main_pages:
            self.write(self.main_page(p), self.main_front(p), p.body)
        main_media = self.src.root / "main" / "media"
        self.copy_media(main_media, self.out / posixpath.dirname(
            self.main_page(self.src.main_pages[0]).file) / "media")
        n = sum(len(m.pages) + 1 - bool(landing(m)) for m in self.src.modules)
        print(f"port.py: {self.name}: {len(self.src.modules)} modules, {n} module pages, "
              f"{len(self.src.main_pages)} main pages -> {self.out}")


# --- Quarto ------------------------------------------------------------------
# Pages become .qmd (Pandoc Markdown); decks stay .md and are not rendered
# (the project renders *.qmd only). Module frontmatter feeds the hub's
# listings: description, image, category, order.

class QuartoPorter(Porter):
    name = "quarto"

    def module_index(self, mod):
        f = f"modules/{mod.slug}/index.qmd"
        return Target(f, f)

    def page(self, mod, p):
        if p.type == "slides":
            # the study view, generated next to the deck by the pre-render step
            return Target(f"modules/{mod.slug}/{p.stem}.md",
                          f"modules/{mod.slug}/{p.stem}.study.md")
        f = f"modules/{mod.slug}/{p.stem}.qmd"
        return Target(f, f)

    def main_page(self, p):
        f = f"main/{p.stem}.qmd"
        return Target(f, f)

    def index_front(self, mod):
        m = mod.meta
        meta = {"title": m.get("title", mod.slug), "description": m.get("abstract", ""),
                "category": m.get("category", "Other"), "order": num(m)}
        if mod.thumbnail:
            meta["image"] = mod.thumbnail
        if not mod.visible:
            meta["draft"] = True
        return meta

    def page_front(self, mod, p):
        return {"title": p.meta.get("title", p.stem), "order": num(p.meta)}

    def exercise(self, body):
        return f'::: {{.callout-tip icon=false title="Exercise"}}\n\n{body.strip()}\n\n:::\n'


# --- Hugo --------------------------------------------------------------------
# Modules are branch bundles (_index.md); `weight` orders pages (Hugo treats
# weight 0 as "none", hence order + 1); `type` selects the exercise and
# slides layouts. Links point at the .md files; Hugo's link render hook
# resolves them.

class HugoPorter(Porter):
    name = "hugo"

    def module_index(self, mod):
        f = f"modules/{mod.slug}/_index.md"
        return Target(f, f)

    def page(self, mod, p):
        f = f"modules/{mod.slug}/{p.stem}.md"
        return Target(f, f)

    def main_page(self, p):
        f = f"main/{p.stem}.md"
        return Target(f, f)

    def index_front(self, mod):
        m = mod.meta
        meta = {"title": m.get("title", mod.slug), "description": m.get("abstract", ""),
                "weight": num(m) + 1,
                "params": {"category": m.get("category", "Other")}}
        if mod.thumbnail:
            meta["params"]["thumbnail"] = mod.thumbnail
        if not mod.visible:
            meta["draft"] = True
        return meta

    def page_front(self, mod, p):
        meta = {"title": p.meta.get("title", p.stem), "weight": num(p.meta) + 1}
        if p.type in ("exercise", "slides"):
            meta["type"] = p.type
        return meta

    def main_front(self, p):
        return {"title": p.meta.get("title", p.stem), "weight": num(p.meta) + 1}


# --- Astro Starlight -----------------------------------------------------------
# Pages go to src/content/docs/. A module's index.md is its landing page
# (sidebar label "Learning objectives"); `sidebar.order` and `sidebar.badge`
# are Starlight's own. Decks are `_<name>.md`: Astro skips files starting
# with `_`, and the pre-build step writes the study view as `<name>.md`.
# Links are URLs (build.format: 'file', so pages end in .html).

class StarlightPorter(Porter):
    name = "starlight"

    def module_index(self, mod):
        return Target(f"modules/{mod.slug}/index.md", f"modules/{mod.slug}.html")

    def page(self, mod, p):
        url = f"modules/{mod.slug}/{p.stem}.html"
        if p.type == "slides":
            return Target(f"modules/{mod.slug}/_{p.stem}.md", url)
        return Target(f"modules/{mod.slug}/{p.stem}.md", url)

    def main_page(self, p):
        return Target(f"main/{p.stem}.md", f"main/{p.stem}.html")

    def relative(self, target, from_file):
        # from the page's URL, not its file: modules/m/index.md is modules/m.html
        if from_file.endswith("/index.md"):
            url = from_file[: -len("/index.md")] + ".html"
        else:
            url = from_file.replace("/_", "/")[: -len(".md")] + ".html"
        return posixpath.relpath(target, posixpath.dirname(url))

    def index_front(self, mod):
        m = mod.meta
        first = landing(mod)
        meta = {"title": m.get("title", mod.slug), "description": m.get("abstract", ""),
                "category": m.get("category", "Other"), "order": num(m)}
        if mod.thumbnail:
            meta["thumbnail"] = f"./{mod.thumbnail}"
        if not mod.visible:
            meta["draft"] = True
        meta["sidebar"] = {"order": 0, "label": first.meta.get("title", "Overview")
                           if first else "Overview"}
        return meta

    def page_front(self, mod, p):
        if p.type == "slides":           # deck: read by the pre-build step only
            return {"title": p.meta.get("title", p.stem), "order": num(p.meta)}
        sidebar: dict = {"order": num(p.meta)}
        if p.type in ("reading", "exercise"):
            sidebar["badge"] = p.type
        return {"title": p.meta.get("title", p.stem), "sidebar": sidebar}

    def main_front(self, p):
        return {"title": p.meta.get("title", p.stem), "sidebar": {"order": num(p.meta)}}

    def exercise(self, body):
        return f":::tip[Exercise]\n{body.strip()}\n:::\n"


PORTERS = {"quarto": QuartoPorter, "hugo": HugoPorter, "starlight": StarlightPorter}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("generator", choices=PORTERS)
    ap.add_argument("out", type=Path, help="where the ported content goes")
    ap.add_argument("--content", type=Path, default=REPO / "content",
                    help="NEBULA content repo (default: content/)")
    args = ap.parse_args(argv)
    PORTERS[args.generator](load(args.content), args.out).run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
