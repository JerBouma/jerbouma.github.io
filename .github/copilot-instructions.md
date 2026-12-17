# Review instructions

This is the Jekyll site behind jeroenbouma.com (theme: minimal-mistakes, built and deployed by GitHub Pages). Every merge to `main` deploys the live site, so review for what would break or mislead a reader.

## Review in this order

1. **Correctness**: wrong numbers, broken links, broken Liquid or front matter, a page that no longer builds.
2. **Security and privacy**: no keys, tokens or personal data in files, scripts or examples. Examples use the placeholder `FINANCIAL_MODELING_PREP_KEY`.
3. **Clarity**: plain, short sentences. Say so when text reads like marketing copy.

## Where things live

- `_pages/`: pages. Articles are in `_pages/articles/<slug>.md`, project pages under `_pages/financetoolkit/`, `_pages/financedatabase/` and the like.
- `_data/`: navigation, series, tags (`article_tags.yml` lists the only allowed article tags) and the Finance Toolkit MCP questions.
- `_plugins/`: build-time Ruby (scheduled articles, source notes, Medium versions, sitemap).
- `_includes/`, `_layouts/`, `_sass/`, `assets/js/`: templates, styles and the chart renderer (`ft-charts.js`).
- `_scripts/`: Python that regenerates data and docs.

## Articles

- Every number in the text must match the chart data (`assets/data/article-charts*`) and the Finance Toolkit code shown behind the chart's Python button. Flag a figure that appears in the text but not in the data.
- Each chart has a Python button (code that reproduces it) and an MCP button (a question the Finance Toolkit MCP server can answer).
- Sources are numbered notes (`[^label]`, at most 8, definitions just above `### Data and method`), not links through the text.
- Events the text names are marked on the chart (`markers`), and the sentence before a chart says what is marked.
- Voice: first person, plain words, no hype, no "not X but Y" constructions, no em dashes. A named year or period gets a short clause on what happened.
- Never investment advice: flag "buy", "undervalued, so..." and price targets presented as views.
- `date` in the front matter in the future means scheduled: it is left out of the build until then.

## Skip, CI or generated

- Formatting and whitespace.
- Generated or minified files: everything under `assets/data/` that a script writes, `assets/js/lib/`, `assets/fonts/`, `_site/`, the PNGs and SVGs.
- The Finance Toolkit docs pages under `_pages/financetoolkit/documentation/` mirror the docstrings of the Finance Toolkit repository and are changed there, not here.

## Before a merge

The build check must pass (`jekyll build`). Changes to looks are checked on a built page on desktop and on mobile.
