# Lab Notebook

A scientific blog built with [Quarto](https://quarto.org) and published on GitHub Pages.
Two kinds of post: **experiments** (dated records with the raw data committed next to
the post) and **thoughts** (notes, reasoning, reading).

Live site: https://amyth-create.github.io/sci-blog

## Layout

```
_quarto.yml                 site config: navbar, theme, execution, bibliography
index.qmd                   all posts (listing, with RSS feed at index.xml)
experiments.qmd             table of posts tagged "experiment"
thoughts.qmd                posts tagged "thought"
about.qmd
posts/
  _metadata.yml             defaults for every post (author, code folding)
  YYYY-MM-DD-slug/
    index.qmd               the post
    data/                   raw files + README.md describing them (experiments)
_templates/                 experiment.qmd, thought.qmd, data_README.md
scripts/new_post.py         creates a post folder from a template
references.bib              citations; cite as [@key]
assets/                     styles.scss, favicon, CSL citation style (ACS)
requirements.txt            Python packages for executable posts
.github/workflows/          render + deploy on every push to main
_freeze/                    cached code outputs (commit this)
```

## Write a post

```bash
python scripts/new_post.py experiment "Thermal stability of batch 12"
# -> posts/2026-12-03-thermal-stability-of-batch-12/{index.qmd, data/README.md}
```

1. Drop raw files into `data/` and fill in `data/README.md` (file, rows, columns, units).
2. Edit `index.qmd`. Code chunks run at render time; figures and tables come from the data.
3. Remove `draft: true` from the front matter when it is ready.
4. Commit and push to `main`. The site rebuilds in about 2–3 min.

Conventions: ISO dates, units in column headers (`time_min`, `conc_mM`), one standard
deviation unless stated, `k_per_min` style names for reported quantities.

## Preview locally

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt quarto-cli      # quarto-cli from PyPI, or install from quarto.org
quarto preview                                  # http://localhost:4200, live reload
quarto render                                   # full build into _site/
```

Executed outputs are cached in `_freeze/` (`freeze: auto`). Commit it: CI then reuses
cached results and only re-runs posts whose source changed.

## One-time GitHub setup

1. Create the repository `sci-blog` (public) and push this folder to `main`.
2. Repository **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. Push (or run the workflow manually under **Actions**). The site appears at the URL above.

If the repository is named differently, update `site-url` and `repo-url` in `_quarto.yml`
and the links in `about.qmd`.

## Licence

Text and data: CC BY 4.0. Code: MIT.
