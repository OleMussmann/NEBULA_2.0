# Shared build steps for all three variants.
#
#   make study     generate <stem>.deck.html + <stem>.study.md next to every
#                  slides file in content/ (build artefacts, git-ignored)
#   make quarto    build the Quarto variant into quarto/_site
#   make hugo      build the Hugo variant into hugo/public (+ Pagefind index)
#   make starlight build the Starlight variant into starlight/dist
#   make <variant>-ported  the same lessons, ported to the generator's own
#                  format by tools/port.py (the migration tool), built from
#                  ported/<variant>/
#   make site      build all six, assemble _site$(SITE_PATH)/<variant>/ as
#                  GitHub Pages will serve it (+ landing page)
#   make serve     make site, then serve it on http://localhost:$(PORT)$(SITE_PATH)/
#   make verify-<variant>   browser checks (run in `nix develop .#verify`)
#   make content   re-import content/ from upstream (REF=<commit|branch>;
#                  CONTENT_REPO=<path or URL> for another source)
#   make clean     remove generated decks, study views and variant outputs

PYTHON ?= python3
PORT   ?= 8000
PAGEFIND ?= npx --yes pagefind@1.3.0
REF    ?= main

# Where the site is served: $(SITE_ORIGIN)$(SITE_PATH)/<variant>/. Hugo and
# Starlight build absolute paths from these; Quarto's output is relative.
# PR previews override SITE_PATH (/NEBULA_2.0/pr-preview/pr-<n>).
SITE_ORIGIN ?= https://olemussmann.github.io
SITE_PATH   ?= /NEBULA_2.0
export SITE_ORIGIN SITE_PATH

# Every Markdown file whose frontmatter says `type: slides`. Generated study
# views carry `type: study`, so they never match.
SLIDES := $(shell grep -l -E '^type:[[:space:]]*slides[[:space:]]*$$' content/modules/*/*.md 2>/dev/null)

.PHONY: study content clean site serve quarto hugo starlight verify-quarto verify-hugo verify-starlight \
        quarto-ported hugo-ported starlight-ported \
        verify-quarto-ported verify-hugo-ported verify-starlight-ported

study:
	$(PYTHON) tools/build_study.py $(SLIDES)

content:
	tools/import_content.sh $(REF)

quarto:
	cd quarto && quarto render

hugo: study
	cd hugo && hugo --gc --cleanDestinationDir --baseURL "$(SITE_ORIGIN)$(SITE_PATH)/hugo/"
	$(PAGEFIND) --site hugo/public

starlight:
	cd starlight && npm ci --no-audit --no-fund && npm run build

# Ported variants: the content is generated from content/ on every build,
# as the migration would produce it once.
quarto-ported:
	rm -rf ported/quarto/modules ported/quarto/main
	$(PYTHON) tools/port.py quarto ported/quarto
	cd ported/quarto && quarto render

hugo-ported:
	rm -rf ported/hugo/content/modules ported/hugo/content/main ported/hugo/static/modules
	$(PYTHON) tools/port.py hugo ported/hugo/content
	$(PYTHON) ported/hugo/prebuild.py
	cd ported/hugo && hugo --gc --cleanDestinationDir --baseURL "$(SITE_ORIGIN)$(SITE_PATH)/hugo-ported/"
	$(PAGEFIND) --site ported/hugo/public

starlight-ported:
	rm -rf ported/starlight/src/content/docs/modules ported/starlight/src/content/docs/main
	$(PYTHON) tools/port.py starlight ported/starlight/src/content/docs
	cd ported/starlight && npm ci --no-audit --no-fund && npm run build

site: quarto hugo starlight quarto-ported hugo-ported starlight-ported
	rm -rf _site && mkdir -p _site$(SITE_PATH)
	cp -r quarto/_site _site$(SITE_PATH)/quarto
	cp -r hugo/public _site$(SITE_PATH)/hugo
	cp -r starlight/dist _site$(SITE_PATH)/starlight
	cp -r ported/quarto/_site _site$(SITE_PATH)/quarto-ported
	cp -r ported/hugo/public _site$(SITE_PATH)/hugo-ported
	cp -r ported/starlight/dist _site$(SITE_PATH)/starlight-ported
	cp shared/index.html _site$(SITE_PATH)/index.html
	touch _site$(SITE_PATH)/.nojekyll   # Pages would drop _astro/ etc. otherwise

serve: site
	@echo "Serving on http://localhost:$(PORT)$(SITE_PATH)/  (Ctrl-C to stop)"
	$(PYTHON) -m http.server $(PORT) --bind 127.0.0.1 --directory _site

# THEME_DIR=<escience_theme checkout>: decks and study views load the theme
# from there instead of jsDelivr (for an unreleased theme version).
VERIFY_THEME = $(if $(THEME_DIR),--theme $(THEME_DIR))

verify-quarto:
	$(PYTHON) tools/verify_site.py quarto --site quarto/_site $(VERIFY_THEME)

verify-hugo:
	$(PYTHON) tools/verify_site.py hugo --site hugo/public $(VERIFY_THEME)

verify-starlight:
	$(PYTHON) tools/verify_site.py starlight --site starlight/dist $(VERIFY_THEME)

verify-quarto-ported:
	$(PYTHON) tools/verify_site.py quarto-ported --site ported/quarto/_site $(VERIFY_THEME)

verify-hugo-ported:
	$(PYTHON) tools/verify_site.py hugo-ported --site ported/hugo/public $(VERIFY_THEME)

verify-starlight-ported:
	$(PYTHON) tools/verify_site.py starlight-ported --site ported/starlight/dist $(VERIFY_THEME)

clean:
	find content -name '*.deck.html' -delete -o -name '*.study.md' -delete
	rm -rf quarto/_site quarto/.quarto quarto/main quarto/modules quarto/hub \
	       quarto/_shared quarto/index.qmd quarto/_generated.yml \
	       hugo/public hugo/resources/_gen hugo/.hugo_build.lock \
	       starlight/dist starlight/.astro starlight/public/modules \
	       starlight/src/styles/study.css starlight/src/styles/module-nav.css _site \
	       ported/quarto/_site ported/quarto/.quarto ported/quarto/modules ported/quarto/main \
	       ported/quarto/_shared \
	       ported/hugo/content/modules ported/hugo/content/main ported/hugo/static/modules \
	       ported/hugo/static/css/study.css ported/hugo/public ported/hugo/resources/_gen \
	       ported/hugo/.hugo_build.lock \
	       ported/starlight/src/content/docs/modules ported/starlight/src/content/docs/main \
	       ported/starlight/public/modules ported/starlight/src/styles/study.css \
	       ported/starlight/dist ported/starlight/.astro
