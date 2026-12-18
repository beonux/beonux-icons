# beonux-icons: generate, check and install the beonux icon themes.
PY      ?= .venv/bin/python
OUT     ?= themes
PREFIX  ?= $(HOME)/.local/share/icons
# The Design System's Fold wallpapers; not kept in this repo.
WALLPAPER_LIGHT ?= $(HOME)/Downloads/beonux-fold-light.webp
WALLPAPER_DARK  ?= $(HOME)/Downloads/beonux-fold-dark.webp

.PHONY: venv all build test lint coverage sheets context gtk install cache clean help

all: lint test build coverage ## Lint, test, build every theme and refresh the coverage report

venv: ## Create .venv with the outlining dependency (picosvg)
	uv venv -q .venv && uv pip install -q --python .venv/bin/python -r requirements.txt

build: ## Write every theme into $(OUT)/
	$(PY) -m beonux_icons.build --out $(OUT)

test: ## Run the Design System conformance tests
	$(PY) -m unittest discover -s tests -t .

lint: ## Ruff lint and format check
	ruff check .
	ruff format --check .

coverage: build ## Regenerate docs/COVERAGE.md against the reference name inventory
	$(PY) -m tools.coverage $(OUT)/Beonux > docs/COVERAGE.md

sheets: ## Write the SVG contact sheets, Porcelain and Dusk, into docs/sheets/
	$(PY) -m tools.svgsheet docs/sheets/contact-sheet.svg --theme light
	$(PY) -m tools.svgsheet docs/sheets/contact-sheet-dark.svg --theme dark

context: build ## Render the icons in a mock bar, dock, Settings sidebar and file list on the Fold wallpapers
	$(PY) -m tools.context $(OUT) docs/sheets --wallpaper-light $(WALLPAPER_LIGHT) --wallpaper-dark $(WALLPAPER_DARK)

gtk: build ## Check lookups and symbolic recolouring through GTK 3 (system python with gi)
	/usr/bin/python3 tools/gtk_check.py $(OUT) Beonux

cache: ## Build GTK icon caches inside $(OUT)/
	for t in $(OUT)/*/; do gtk-update-icon-cache -f -q "$$t"; done

install: build ## Copy the themes into $(PREFIX)
	mkdir -p $(PREFIX)
	cp -a $(OUT)/. $(PREFIX)/

clean: ## Remove generated themes
	rm -rf $(OUT)

help: ## List targets
	@grep -E '^[a-z]+:.*##' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "%-10s %s\n", $$1, $$2}'
