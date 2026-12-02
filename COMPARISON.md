# Replacing NEBULA: Quarto, Hugo and Astro Starlight compared

## What this is about

[NEBULA](https://github.com/esciencecenter-digital-skills/NEBULA) is the
Netherlands eScience Center's platform for teaching material. It is a Nuxt
application that turns a lesson repository (for example
[research-software-support](https://github.com/esciencecenter-digital-skills/research-software-support))
into a website: a hub with one card per module, and per module a set of
pages (information, reading, exercises) and reveal.js slide decks in the
eScience Center's theme (`escience_theme`). Lesson authors write Markdown
with a small frontmatter (`title`, `type`, `order`) and need no knowledge of
the platform.

NEBULA is custom code that has to be maintained. This repository tests
whether an off-the-shelf static site generator can do the same job.

Once a generator is chosen, the lessons will be **ported**: converted once
into that generator's own format, using its own navigation, frontmatter
and exercise boxes, and no longer readable by NEBULA. This document
compares the generators from that angle. Authors will learn the syntax
from an example repository that shows every feature they need.

Each generator builds the same site twice from the same three modules of
research-software-support (software licenses, the research software
landscape, generative AI) plus its About, Contribute, Workshops and Yellow
Pages pages:

| | Ported lessons | NEBULA-style |
|---|---|---|
| Content | converted by `tools/port.py` into the generator's format | NEBULA's files, unchanged, adapted per generator |
| Layout | the generator's own: a module opens on its learning objectives, the generator's navigation lists its pages | as NEBULA: a module opens on its first page, a bar lists all its pages |
| Quarto 1.10 | https://olemussmann.github.io/NEBULA_2.0/quarto-ported/ | https://olemussmann.github.io/NEBULA_2.0/quarto/ |
| Hugo 0.170 | https://olemussmann.github.io/NEBULA_2.0/hugo-ported/ | https://olemussmann.github.io/NEBULA_2.0/hugo/ |
| Astro Starlight 0.43 | https://olemussmann.github.io/NEBULA_2.0/starlight-ported/ | https://olemussmann.github.io/NEBULA_2.0/starlight/ |

The NEBULA-style variants were built first. They show that the content
runs on all three generators unchanged, and they are how a lesson
repository can be served by NEBULA and its successor at the same time
until it is ported. The ported variants show what is left to maintain
after porting.

**Status:** all six variants are built, deployed and checked. Everything
below was observed, except where a passage says it is an estimate. Those
estimates were made on 2026-12-02 from reading the code; they were not
built. This document does not contain a recommendation yet.

## What every variant had to do

The same automated browser test (`tools/verify_site.py`) checks these on
every build: 67 checks per NEBULA-style variant, 58 per ported one (the
page-bar checks do not apply).

- **Hub:** modules grouped by category, each with thumbnail and abstract.
- **Module navigation:** all pages of a module in order. NEBULA-style: a
  page bar with a type icon per page, as in NEBULA. Ported: the
  generator's own navigation.
- **Slides:** the deck runs with the eScience theme; `S` opens the speaker
  view with notes; `?annotations` shows notes under the slides.
- **Study view:** every deck also appears as a normal web page, with each
  slide followed by its notes, a stable anchor per slide and a "present
  from slide N" link into the deck. Readable in light and dark mode (text
  contrast is measured).
- **Links into slides:** a text page can link to a slide by its id.
- **Search**, **"Edit this page"** links to the source on GitHub, and
  photo credits for the module thumbnails.
- **Hosting:** static files on GitHub Pages, served from a sub-path.
- **Authoring without tools:** a typo fix made in the GitHub web editor
  gets a preview of the whole site, linked from the pull request.

All of these hold for all six variants.

Some parts are shared and not generator-specific, so they say nothing about
the generators:

| Shared part | Lines | What it does |
|---|---|---|
| `tools/build_study.py` | 277 | turns a slides file into a deck page and a study-view page; warns about inline colours in slides |
| `tools/port.py` | 337 | the migration tool (see [Migration](#migration)); used once per lesson repository |
| `tools/nebula_content.py` | 180 | reads a NEBULA lesson repository; used by the migration tool and the NEBULA-style variants |
| `shared/study.css` | 97 | look of the study view |
| `.github/workflows/` | 96 | build, test and deploy; PR previews |
| `tools/verify_site.py` | 537 | the browser test |

## The variants at a glance

| | Quarto | Hugo | Astro Starlight |
|---|---|---|---|
| Generator-specific code, ported | 189 lines: config (66), hub page (42), pre-render script (73), CSS | 357 lines: Go templates (148), CSS (150), config (22), pre-build script (37) | 263 lines: config (46), pre-build script (62), JS/TS/Astro (100), CSS (40), `package.json` |
| Ported + NEBULA's page bar (estimate, 2026-12-02) | ~250 | ~375 | ~300 |
| For comparison: NEBULA-style | 342 | 483 | 572 |
| Tools to install | Quarto (one install) + Python | Hugo (one binary) + Python; Node only for search | Node + npm (288 packages) + Python |
| Build (laptop, via `make`) | 8 s | 1 s | 5 s (half of it `npm ci`) |
| Search | built in | added (Pagefind) | built in |
| "Edit this page" | built in; position varies (see below) | own template (one line) | built in |
| Light/dark mode switch | built in | own code (~30 lines JS) | built in |
| Table of contents per page | built in | built in, placed by own template | built in |
| Module navigation | built in (sidebar from the folder) | own templates: page list, breadcrumb, previous/next | built in (sidebar from the folder) |
| Frontmatter errors | Quarto's own fields are type-checked (`order: two` fails with file, line and field); a misspelled `category` is not | never reported | every field is checked against a schema; fails with file and field |
| Upgrade risk | low | medium: Hugo removes options and template functions often | medium: Starlight is pre-1.0 and has broken config between minor versions |

Line counts include comments and leave out the PoC's own info page and
`package-lock.json`. Build times are for this small site (22–28 pages)
and say little about large sites; all are fast enough, and the
NEBULA-style variants take about as long.

## Findings that apply to any generator

- **The module's index page becomes its landing page.** In NEBULA a
  module's `index.md` is metadata (hub card) plus the thumbnail's photo
  credit, and the module opens on its first page, the learning objectives.
  Ported, the learning objectives move into the index page, which every
  generator handles natively as the module's own page; the photo credit
  goes below them. The NEBULA-style variants needed generator-specific
  workarounds to read `index.md` without making it a page.
- **Thumbnail credits move from the footer to the module page.** One click
  from the thumbnail instead of on every page. Whether that is enough for
  the CC BY-SA photo has not been checked.
- **Decks are not pages.** Each generator needs a rule that keeps the deck
  source from being rendered as an ordinary page, and something that runs
  `build_study.py` before the build. Quarto: decks are `.md`, pages `.qmd`,
  and only `.qmd` is rendered. Hugo: `type: slides` selects a layout that
  shows the study view. Starlight: decks are named `_slides.md`, which
  Astro skips.
- **Slides shown outside the deck.** The study view puts slide HTML on an
  ordinary web page. The eScience theme sets text colours per slide
  background; a box that sets only an inline background colour
  (`style="background: lightgray"`) keeps the surrounding text colour and
  becomes unreadable on a dark slide or on a page in dark mode. This was
  solved in the theme and the content rather than per site:
  - `escience_theme` 0.4.0 provides its layout classes (`.card`,
    `.columns`, `.stepper`, `.muted`) as a separate `components.css` that
    also works outside a deck; the study views load it and follow the
    site's light or dark mode.
  - The gen-ai lesson was rewritten to use these classes instead of inline
    colours. This change is a pull request in research-software-support;
    it can be merged once NEBULA uses theme 0.4.0. The PoC already uses it.
  - `build_study.py` warns about inline text or background colours in
    slides, and the browser test measures text contrast on every slide (in
    the deck with all fragments shown, and in the study view in light and
    dark mode). Not measured: text over background images.
- **Study-view headings collide with slide ids.** A slide titled "About
  copyright" has the id `about-copyright`, and so would its heading.
  Every variant, ported or not, gives study-view headings their own ids:
  Quarto in its pre-render script, Hugo in a heading render hook,
  Starlight in a Markdown plugin.
- **The study view loses some of the deck.** Background images and videos
  are not shown, all fragments are expanded, and a deck's `<style>` blocks
  end up on the page. Whether reveal.js's own scroll view (the rendered
  slides as a scrolling page) would be a better study view has not been
  tried.
- **PR previews work for branches, not forks.** Every pull request is
  built and published under `/NEBULA_2.0/pr-preview/pr-<n>/`, with a link
  posted on the pull request and removed when it closes. Pull requests
  from forks get a read-only token and cannot publish a preview. Edits in
  the GitHub web editor by people with write access create a branch in the
  repository, so they do get one.
- **The serving path must be a build setting.** Previews live one level
  deeper than the site. Quarto writes only relative links and works under
  any path unchanged. Hugo and Starlight write absolute paths into every
  page and take the path as a build parameter.
- **GitHub Pages needs a `.nojekyll` file**, or its default Jekyll
  processing drops folders starting with `_` (Astro's `_astro/`).

## Migration

`tools/port.py` converts a NEBULA lesson repository into one generator's
format. It is meant to run once per lesson repository, before that
repository is switched over. In this PoC it runs on every build, from the
unchanged `content/`, so the ported variants follow upstream changes and
the tool is tested on each build.

What it changes, for all three generators:

- **Links.** NEBULA links are root-absolute and extension-less
  (`/modules/softwarelandscape/slides`, `/main/yellowpages`). They become
  relative links: Quarto and Hugo to the target's source file, which the
  generator resolves (Quarto warns about a link to a missing file),
  Starlight to the target's URL, which the build does not check. Links to
  modules that are not in the repository go to the module's current NEBULA
  site.
- **Frontmatter.** Each generator's own fields:

  | NEBULA | Quarto | Hugo | Starlight |
  |---|---|---|---|
  | `order` | `order` | `weight` (order + 1: Hugo ignores 0) | `sidebar.order` |
  | `type: exercise` | callout box in the text | `type: exercise` (selects a layout) | aside in the text; `sidebar.badge` |
  | `type: slides` | deck stays `.md` | `type: slides` (selects a layout) | deck renamed `_<name>.md` |
  | `abstract` | `description` | `description` | `description` |
  | `thumbnail` | `image` | `params.thumbnail` | `thumbnail` (an image the build checks and optimises) |
  | `category` | `category` | `params.category` | `category` |
  | `visibility: hidden` | `draft: true` | `draft: true` | `draft: true` |
  | `config.json` `categoryOrder` | order of the hub listings and sidebar sections | `params.categoryOrder` | `CATEGORIES` in `src/site.mjs` |

- **Learning objectives** are merged into the module's index page, with
  the thumbnail credit below them.
- **Slides** stay reveal.js Markdown; only their frontmatter changes.
- **Media** folders are copied as they are.

What it does not cover:

- It has been run on one lesson repository only. Other repositories may
  use content this one does not (for example, a module without an info
  page, or a hidden module); untested.
- The "Edit this page" links of the ported variants point to where the
  file would be in a ported lesson repository. In this repository those
  files are generated at build time, so on the live site the links lead
  to a missing file.
- Ported content can no longer be read by NEBULA, so each lesson repository
  needs a cutover date, planned around its workshops. Until then the
  NEBULA-style variant of the chosen generator can serve the unported
  repository next to NEBULA.

## Quarto

### How it works, ported

The repository is a Quarto website project:

```
_quarto.yml                   site, navbar, sidebar (one line per module)
index.qmd                     hub: one card grid per category
prerender.py                  decks and study views
modules/<m>/index.qmd         title, description, image, category, order;
                              learning objectives, thumbnail credit
modules/<m>/<page>.qmd        title, order
modules/<m>/slides.md         reveal.js deck (title, order)
modules/<m>/media/
main/<page>.qmd
```

- **Hub:** one Quarto listing per category, each filtered to its category
  (`include: {category: ...}`) and sorted by `order`. A new module appears
  without changes; a new category means a new listing.
- **Navigation:** the sidebar has one section per category with one entry
  per module (`auto: modules/<m>`). Quarto makes the module's index page
  the section's title and lists the module's pages under it in `order`.
  Adding a module means adding one line here.
- **Exercises** are callout boxes, written in the page.
- **Decks:** `prerender.py` runs `build_study.py` on every deck and adjusts
  the study view for Quarto (next section).
- Search and "Edit this page" are Quarto features. No templates, Lua
  filters or JavaScript were written.

### What was awkward

- **Markdown dialect.** Quarto's default is Pandoc Markdown, which reads
  raw HTML differently from CommonMark: in the gen-ai "Let them fight"
  exercise, indented lines inside an HTML block broke the exercise's
  callout ("Div unclosed"). The project keeps `from: commonmark_x`,
  CommonMark with Pandoc's extensions, which includes the `:::` syntax
  for callouts. Converting the content to Pandoc Markdown is possible
  (`pandoc -f commonmark_x -t markdown`) but rewrites the authors'
  formatting and gains nothing here.
- **Study views need three adjustments,** made by `prerender.py`:
  - `section-divs: false`: Quarto wraps headings in `<section>` elements
    that overlap the study view's own; its HTML post-processing then
    closes the wrappers early and the slide boxes end up empty.
  - explicit heading ids: turning automatic ids off crashes Quarto's
    filters, and `id-prefix` has no effect.
  - its own "Edit these slides" link: Quarto's "Edit this page" would
    point at the generated study-view file. Quarto has no per-page edit
    URL.
- Files and folders starting with `_` are silently ignored.

Only for the NEBULA-style variant (gone after porting): a 277-line script
that copied the content into the project while mapping frontmatter,
rewriting links and wrapping exercises; generated listing files, where
`path` is resolved relative to the listing file but `image` relative to
the page; generated navbar and footer entries.

### Upgrade risk

Low. Everything used is a documented option (listings with `include`
filters, `auto` sidebar entries, `from:`, `section-divs`, `repo-actions`).
One workaround depends on a detail that could change: how Quarto treats
overlapping sections.

### Open issues

- **The edit link moves.** Quarto puts "Edit this page" under the table of
  contents. On a page without table-of-contents entries it moves to the
  page footer, where it is easy to miss: the modules' index pages (no
  headings) and exercise pages (next point).
- **Exercise headings are missing from the table of contents**, because
  Quarto leaves out headings inside callout boxes. A possible fix for both:
  an own edit link at the top of every page, and the exercise frame as a
  styled block instead of a callout.
- Study views appear in the sidebar as "Software Licensing (study view)":
  the deck's title plus "(study view)".
- A misspelled `category` leaves a module off the hub without an error
  (follows from the listing filter; not tested).
- Quarto itself emits a few duplicate element ids (theme `<link>`s, figure
  ids in one study view); harmless so far.

### With NEBULA's page bar (estimate, 2026-12-02)

Quarto has no place to put HTML built from other pages' frontmatter into a
page, short of a Lua filter or a pre-render step that reads the sibling
files and writes the bar: about 60 more lines. The sidebar already lists
the module's pages, so the bar would duplicate it.

## Hugo

### How it works, ported

The repository is a Hugo project; content is in `content/`, and each
module is a Hugo *branch bundle*:

```
hugo.toml                       site, categoryOrder, link resolution
layouts/                        page templates (Hugo ships no theme)
prebuild.py                     decks and study views
static/css/site.css             the look
content/modules/<m>/_index.md   title, description, weight, params.category,
                                params.thumbnail; learning objectives, credit
content/modules/<m>/<page>.md   title, weight, type (exercise, slides)
content/modules/<m>/media/
content/main/<page>.md
```

- **Hub:** a template groups the modules by `params.category` in the
  order of `params.categoryOrder`. The thumbnail is a resource of the
  module's bundle.
- **Navigation:** the module page lists the module's pages; every page
  shows a link back to the module, a table of contents and links to the
  previous and next page. All built-in Hugo functions, but each placed by
  an own template.
- **Links** are relative paths to `.md` files, resolved by Hugo's built-in
  link render hook.
- **Exercises and slides:** `type: exercise` and `type: slides` select
  their own layouts. The slides layout reads the study view that
  `prebuild.py` generates.
- The look, the light/dark switch and "Edit this page" are own templates
  and CSS; search is Pagefind, run after the build.

### What was awkward

- **API churn, again:** the option that turns on Hugo's built-in link
  resolution (`enableDefault`) was removed in Hugo 0.148; the build fails
  and names the replacement (`useEmbedded`). Most examples online use the
  old form. Earlier, four other options or functions used by the
  NEBULA-style variant had been removed or deprecated.
- `uglyURLs` is needed so `copyright.md` becomes `copyright.html` next to
  the module's `media/` folder and relative image paths in raw HTML (study
  views, decks) work.
- Inside nested template blocks, `.` and `$` refer to different pages;
  loops need named variables.

Only for the NEBULA-style variant (gone after porting): mounting the
content from outside the project, where the first matching file filter
wins (exclusions must come first; undocumented); a *content adapter*,
because a folder with `index.md` is a leaf bundle whose other pages Hugo
does not render, and mounts cannot rename it; `list: always` on unrendered
module pages, although the documentation gives it as the default; a link
render hook for NEBULA's links.

### Upgrade risk

Medium. The templates use only public functions, but Hugo removes options
and functions often, and the build fails until they are updated. Pin the
Hugo version and expect small template changes on upgrades.

### Open issues

- No frontmatter checks: `weight: three` builds without a message.
- The top navigation wraps to two lines at 1280 px width.
- Module navigation is plainer than in the other two (no sidebar); a
  sidebar would be another template.

### With NEBULA's page bar (estimate, 2026-12-02)

The NEBULA-style variant's page-bar partial (18 lines) and the shared
`module-nav.css` (65 lines) work for ported content unchanged; the
breadcrumb and previous/next links could then go. About 20 more lines of
own code.

## Astro Starlight

### How it works, ported

The repository is an Astro project with Starlight; the lessons are in
`src/content/docs/`, where Starlight expects them:

```
astro.config.mjs                     site, sidebar, Markdown plugin
src/site.mjs                         serving path, category order
src/content.config.ts                frontmatter schema
src/pages/index.astro                hub
prebuild.py                          decks and study views
src/content/docs/modules/<m>/index.md       title, description, category,
                                            order, thumbnail, sidebar;
                                            learning objectives, credit
src/content/docs/modules/<m>/<page>.md      title, sidebar (order, badge)
src/content/docs/modules/<m>/_slides.md     reveal.js deck (title, order)
src/content/docs/modules/<m>/media/
src/content/docs/main/<page>.md
```

- **Frontmatter validation.** Starlight's schema, extended by three
  module fields. A typo fails the build and names the file and field:
  ```
  docs → modules/licenses/copyright data does not match collection schema.
    sidebar.order: Expected type "number", received "string"
  ```
  The thumbnail is checked too: a misspelled file name fails the build,
  but the message names the hub page, not the module file.
- **Navigation:** the sidebar has one group per category and one
  collapsible group per module, its pages generated from the folder in
  `sidebar.order`, with their type as a badge. `astro.config.mjs` reads
  each module's title and category from its `index.md`, so a new module
  needs no configuration change.
- **Hub:** a 28-line page that lists the modules from the content
  collection, with optimised thumbnails.
- **Exercises** are Starlight asides (`:::tip[Exercise]`), written in the
  page.
- **Decks:** `prebuild.py` runs `build_study.py` on every `_<name>.md` and
  writes the study view as the page `<name>.md`, whose "Edit this page"
  opens the deck source (`editUrl`). The deck and the module's media go to
  `public/`.
- Search (Pagefind), "Edit this page", light/dark mode, the table of
  contents and previous/next links are Starlight features. Markdown images
  are optimised to WebP.

### What was awkward

- **Version churn, again:** Starlight 0.39 removed autogenerated sidebar
  groups with a label; the build fails with the replacement form.
  Astro 7 replaced its Markdown processor (now Sätteri); `rehypePlugins`
  need an extra package (`@astrojs/markdown-remark`), so the study-view
  heading-id plugin (26 lines) is written for Sätteri's own plugin API.
- `build.format: 'file'` keeps `copyright.html` next to `media/`, so
  relative image paths in raw HTML (study views) work; a module's index
  page is then `modules/<m>.html`, one level up from its pages.
- Raw HTML images (study views, decks) are not optimised and need the
  media folder copied to `public/`; Markdown images are optimised.

Only for the NEBULA-style variant (gone after porting): a custom content
loader (216 lines), because content outside `src/content/docs/` bypasses
several Starlight features. Automatic sidebars found no pages, callouts
and heading anchors needed `markdown.processedDirs`, Markdown images
needed `assetImports` (undocumented for custom loaders, found by reading
Astro's source), and new pages appeared in the development server only
after a restart.

### Upgrade risk

Medium. Everything used is documented, and the custom loader with its
undocumented dependency is gone. Starlight is 0.x and has broken config
between minor versions; Astro 7 changed the Markdown pipeline. Versions
are pinned exactly; updates would come as pull requests (Renovate or
Dependabot) and be checked through their previews.

### Open issues

- A misspelled `category` leaves a module off the hub and the sidebar
  without an error (not tested); `category` could be limited to the known
  categories in the schema.
- A new module appears in the sidebar of a running development server
  only after a restart, because the configuration reads the module list
  at startup (not tested).
- Harmless build warning (no `i18n` collection).

### With NEBULA's page bar (estimate, 2026-12-02)

A replacement for Starlight's page-title component that lists the
module's pages from the content collection: about 35 more lines. The
sidebar already lists the same pages; a Starlight site would keep only one
of the two.

## How an author adds an exercise

In all three: on GitHub, open the module's folder, choose "Add file →
Create new file", write the page, then "Commit changes" → "Create a new
branch and start a pull request". The pull request gets a preview link.
What the file looks like differs:

**Quarto**, `modules/<module>/my_exercise.qmd`:

```markdown
---
title: My exercise
order: 8
---

::: {.callout-tip icon=false title="Exercise"}
## Exercise 3: ...
:::
```

**Hugo**, `content/modules/<module>/my_exercise.md`:

```markdown
---
title: My exercise
weight: 9
type: exercise
---

## Exercise 3: ...
```

**Starlight**, `src/content/docs/modules/<module>/my_exercise.md`:

```markdown
---
title: My exercise
sidebar:
  order: 8
  badge: exercise
---

:::tip[Exercise]
## Exercise 3: ...
:::
```

A wrong value type fails the preview build with a readable message in
Starlight (any field) and Quarto (its own fields, such as `order`); Hugo
builds without a message.

Adding a module: a folder with an index page in all three. Quarto also
needs one sidebar line in `_quarto.yml`; Hugo and Starlight pick it up
from the folder. A new category: a new hub listing and sidebar section in
Quarto, one entry in `categoryOrder` (Hugo) or `CATEGORIES` (Starlight).
