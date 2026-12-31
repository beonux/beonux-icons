# SPDX-FileCopyrightText: 2026 Sebastien Rousseau
# SPDX-License-Identifier: LicenseRef-beonux-All-Rights-Reserved
#
# beonux-icons: generate, check and install the beonux icon themes.
# `make check` is the single gate: every check CI runs except the GTK check
# (make gtk, which needs the system's PyGObject) and the external link
# check (make linkcheck, which needs the network and lychee).

UV      ?= uv
PY      := $(UV) run --frozen python
NPX     ?= npx --yes
MDLINT  := markdownlint-cli2@0.24.2
VERSION := $(shell sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml)
OUT     ?= themes
BUILD   := build
PREFIX  ?= $(HOME)/.local/share/icons
DIST    := $(BUILD)/beonux-icons-$(VERSION).tar.gz
# The Design System's Fold wallpapers; not kept in this repo.
WALLPAPER_LIGHT ?= $(HOME)/Downloads/beonux-fold-light.webp
WALLPAPER_DARK  ?= $(HOME)/Downloads/beonux-fold-dark.webp
EPOCH   := $(shell git log -1 --format=%ct 2>/dev/null || echo 0)
# GNU tar (gtar on macOS): BSD tar has no --sort, and the archive must be deterministic.
TAR     ?= $(shell command -v gtar 2>/dev/null || echo tar)

.PHONY: help check all lint fmt test build themes-check coverage coverage-check line-coverage inert web web-check reproducible dist sbom release audit gtk linkcheck \
        balance sheets guide-images context demo flags review cache install uninstall verify-install licences clean

help: ## List the tasks
	@grep -hE '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-15s %s\n", $$1, $$2}'

check: lint line-coverage themes-check coverage-check inert web-check reproducible audit ## Run every gate CI runs (the single gate)
	@python3 scripts/check-diagrams.py
	@python3 scripts/check_name.py
	@python3 scripts/check_names.py
	@python3 -I scripts/check_links.py
	@python3 -I scripts/check_versions.py --readme ""
	@python3 scripts/check_readme.py
	@echo "make check: all gates passed"

all: check ## Same as check

lint: ## Ruff, format, complexity, dependency baseline, Markdown, no em dash
	$(UV) run --frozen ruff check .
	$(UV) run --frozen ruff format --check .
	$(PY) scripts/check_complexity.py
	$(PY) scripts/check_deps.py
	$(PY) scripts/check_inventory.py
	$(NPX) $(MDLINT)
	@! grep -rn --include='*.md' "—" . --exclude-dir=.venv --exclude-dir=themes --exclude-dir=build || { echo "em dash found"; exit 1; }

fmt: ## Fix lint and format the Python sources
	$(UV) run --frozen ruff check --fix .
	$(UV) run --frozen ruff format .

test: ## Design System conformance tests
	$(PY) -m unittest discover -s tests -t .

line-coverage: ## The same tests, and fail unless they run every line of the Python
	$(PY) scripts/coverage.py 100

balance: ## Measure the shell drawings and write the figures Lean checks
	$(PY) -m beonux_icons.balance > proofs/BeonuxIconsProofs/ShellFacts.lean

build: ## Write every theme into $(OUT)/
	$(PY) -m beonux_icons.build --out $(OUT)

themes-check: ## Fail if the committed themes/ differs from a fresh build (run make build, then commit)
	rm -rf $(BUILD)/themes-check
	$(PY) -m beonux_icons.build --out $(BUILD)/themes-check > /dev/null
	diff -rq --no-dereference themes $(BUILD)/themes-check || { echo "themes/ is stale: run make build and commit it"; exit 1; }
	@echo "themes-check: committed themes match the generator"

coverage: build ## Regenerate docs/COVERAGE.md against the reference name inventory
	$(PY) -m tools.coverage $(OUT)/beonux > docs/COVERAGE.md

coverage-check: ## Fail if docs/COVERAGE.md is not what the build answers
	$(PY) -m tools.coverage $(OUT)/beonux | diff -u docs/COVERAGE.md - || { echo "docs/COVERAGE.md is stale: run make coverage"; exit 1; }

inert: ## Every built SVG is inert: no script, handler, external reference or bitmap (SECURITY.md)
	$(PY) scripts/check_svgs.py $(OUT)

WEB := $(BUILD)/web

web: ## Export the web subset (theme marks, web glyphs and world flags, SVG only) to $(WEB)/ for cloudcdn.pro
	rm -rf $(WEB)
	$(PY) -m beonux_icons.web --out $(WEB)

web-check: web ## Every exported web SVG is inert
	$(PY) scripts/check_svgs.py --web $(WEB)

reproducible: ## Build twice and require byte-identical themes and release archive
	rm -rf $(BUILD)/repro-a $(BUILD)/repro-b
	for d in a b; do \
	  $(PY) -m beonux_icons.build --out $(BUILD)/repro-$$d/themes > /dev/null && \
	  $(MAKE) -s dist OUT=$(BUILD)/repro-$$d/themes DIST=$(BUILD)/repro-$$d/beonux-icons.tar.gz || exit 1; \
	done
	cmp $(BUILD)/repro-a/beonux-icons.tar.gz $(BUILD)/repro-b/beonux-icons.tar.gz
	@echo "reproducible: both builds byte-identical"

dist: ## Pack $(OUT)/ into the release archive (deterministic)
	@mkdir -p $(dir $(DIST))
	set -o pipefail; $(TAR) --sort=name --mtime="@$(EPOCH)" --owner=0 --group=0 --numeric-owner --format=gnu \
	  -cf - -C $(OUT) . | gzip -n -9 > $(DIST)

sbom: ## CycloneDX SBOM of the locked dependency tree
	@mkdir -p $(BUILD)
	$(UV) export --frozen --format cyclonedx1.5 --output-file $(BUILD)/beonux-icons.cdx.json > /dev/null
	$(PY) scripts/release.py steady $(BUILD)/beonux-icons.cdx.json

TRIAL := $(BUILD)/trial

release: reproducible ## Rehearse a release to its last step: every file twice, unpacked, with its notes; sends nothing
	rm -rf $(TRIAL)
	mkdir -p $(TRIAL)/files $(TRIAL)/unpacked
	cp $(BUILD)/repro-a/beonux-icons.tar.gz $(TRIAL)/files/$(notdir $(DIST))
	$(MAKE) -s sbom
	cp $(BUILD)/beonux-icons.cdx.json $(TRIAL)/files/beonux-icons-$(VERSION).cdx.json
	$(MAKE) -s sbom
	cmp $(BUILD)/beonux-icons.cdx.json $(TRIAL)/files/beonux-icons-$(VERSION).cdx.json
	$(TAR) -C $(TRIAL)/unpacked -xzf $(TRIAL)/files/$(notdir $(DIST))
	diff -rq --no-dereference $(OUT) $(TRIAL)/unpacked
	cd $(TRIAL)/files && sha256sum -- * > ../SHA256SUMS && mv ../SHA256SUMS .
	$(PY) scripts/release.py try --assets $(TRIAL)/files

audit: ## Advisory audit of every locked dependency
	@mkdir -p $(BUILD)
	$(UV) export --frozen --no-emit-project --format requirements.txt --output-file $(BUILD)/requirements.txt -q
	$(UV) run --frozen pip-audit --strict --disable-pip --require-hashes --vulnerability-service osv -r $(BUILD)/requirements.txt

gtk: build ## Lookups and symbolic recolouring through real GTK 3 (system python with gi)
	/usr/bin/python3 tools/gtk_check.py $(OUT) beonux

# A pull request checks the files it would publish: links to main resolve to the checkout, and those to the
# rest of Beonux to the branch of the same version, which reaches main on the same day.
# The website goes online with it too: until then its contact page is looked up in its source.
REMAP := --remap 'https://github.com/beonux/beonux-icons/blob/main/(.*) file://$(CURDIR)/$$1' \
  --remap 'https://github.com/beonux/(beonux-(?:core|fonts))/blob/main/(.*) https://github.com/beonux/$$1/blob/feat/v0.0.1/$$2' \
  --remap 'https://beonux.com/contact/ https://github.com/beonux/beonux.github.io/blob/feat/v0.0.1/content/contact.md'

linkcheck: ## Check every link in the Markdown (network; config in lychee.toml)
	lychee $(REMAP) '*.md' 'docs/**/*.md' 'brand/*.md'

flags: ## Export only the world flags and their index to $(WEB)/flags/ (make web exports them too)
	rm -rf $(WEB)/flags
	$(PY) -m beonux_icons.flags.web --out $(WEB)/flags
	$(PY) scripts/check_svgs.py $(WEB)/flags

REVIEW     := $(BUILD)/review
REVIEW_PDF := docs/review/beonux-icons-review-$(VERSION).pdf
LUALATEX   ?= lualatex
# A local copy of the cover's Fold wallpaper, for an offline build; checked by SHA-256 like the download.
FOLD       ?=
# The review is dated by the commit that last changed pyproject.toml (the version), not by HEAD,
# so committing the PDF does not change what make review builds.
REVIEW_EPOCH := $(shell git log -1 --format=%ct -- pyproject.toml 2>/dev/null || echo 0)

review: web ## The beonux Icons Review PDF in docs/review/ (LuaLaTeX, rsvg-convert, magick, pdftoppm)
	rm -rf $(REVIEW)
	$(PY) -m tools.review $(WEB) $(REVIEW) --version $(VERSION) --epoch $(REVIEW_EPOCH) $(if $(FOLD),--fold $(FOLD))
	cd $(REVIEW) && for pass in 1 2 3; do \
	  SOURCE_DATE_EPOCH=$(REVIEW_EPOCH) FORCE_SOURCE_DATE=1 TEXINPUTS=$(CURDIR)/docs/review//: \
	  $(LUALATEX) -interaction=nonstopmode -halt-on-error -jobname=review \
	    $(CURDIR)/docs/review/beonux-icons-review.tex > /dev/null \
	  || { tail -n 30 review.log; exit 1; }; \
	done
	! grep -E "Missing character|Overfull" $(REVIEW)/review.log || { echo "review: fix the overflow or missing glyph above"; exit 1; }
	cp $(REVIEW)/review.pdf $(REVIEW_PDF)
	pdftoppm -png -r 192 -f 1 -l 1 -singlefile $(REVIEW_PDF) $(REVIEW)/review-cover-$(VERSION)
	@echo "review: $(REVIEW_PDF) ($$(pdfinfo $(REVIEW_PDF) | sed -n 's/^Pages: *//p') pages); cover $(REVIEW)/review-cover-$(VERSION).png"

sheets: ## SVG contact sheets, Porcelain and Dusk, in docs/sheets/
	$(PY) -m tools.svgsheet docs/sheets/contact-sheet.svg --theme light
	$(PY) -m tools.svgsheet docs/sheets/contact-sheet-dark.svg --theme dark

guide-images: ## Figures for docs/guidelines/ at 2x in $(BUILD)/guide/, for cloudcdn.pro (rsvg-convert)
	$(PY) -m tools.guide $(BUILD)/guide --version $(VERSION)

context: build ## The icons in a mock bar, dock, Settings sidebar and file list on the Fold wallpapers
	$(PY) -m tools.context $(OUT) docs/sheets --wallpaper-light $(WALLPAPER_LIGHT) --wallpaper-dark $(WALLPAPER_DARK)

demo: build ## Render .github/demo.gif, the README demo: someone using beonux, Dusk then Porcelain (rsvg-convert, magick)
	rm -rf $(BUILD)/demo
	$(PY) -m tools.demo $(OUT) $(BUILD)/demo --wallpaper-light $(WALLPAPER_LIGHT) --wallpaper-dark $(WALLPAPER_DARK)
	cd $(BUILD)/demo && cut -d' ' -f1 frames.txt | xargs -P 8 -I{} sh -c 'rsvg-convert -w 1280 "$$1" -o "$${1%.svg}.png"' _ {}
	cd $(BUILD)/demo && magick $$(awk '{sub(/\.svg$$/, ".png", $$1); printf "-delay %s %s ", $$2, $$1}' frames.txt) \
		-loop 0 -layers Optimize $(CURDIR)/.github/demo.gif

cache: ## Build GTK icon caches inside $(OUT)/
	for t in $(OUT)/*/; do gtk-update-icon-cache -f -q "$$t"; done

install: ## Copy the committed themes into $(PREFIX), below $(DESTDIR) if it is given
	mkdir -p "$(DESTDIR)$(PREFIX)"
	cp -a $(OUT)/. "$(DESTDIR)$(PREFIX)/"

uninstall: ## Take our own files out of $(PREFIX) again, each by its name
	@python3 scripts/uninstall.py "$(DESTDIR)$(PREFIX)"

verify-install: ## Install into an empty folder, compare every file and link, and take them out again
	$(PY) scripts/check_install.py

licences: ## Every file names its licence (reuse)
	reuse lint --quiet

clean: ## Remove build output and review sheets (themes/ is committed)
	rm -rf $(BUILD) docs/sheets

.PHONY: bench
bench:
	@bash scripts/bench.sh

.PHONY: lean
lean:
	@PATH="$$HOME/.elan/bin:$$PATH" bash -c 'cd proofs && lake build'

.PHONY: sbom-spdx
sbom-spdx:
	@python3 scripts/sbom.py --verify
