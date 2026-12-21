# Public teacher home affordability (working title)

A data analysis project that feeds Daniel Stacy's personal site (`https://danielstacy.github.io/`, source at `https://github.com/danielStacy/danielStacy.github.io`). This repository is public and linked from the site, so it is part of the portfolio too. Suggested repository name: `public-teacher-home-affordability`.

This file is the brief for Claude Code. Read it at the start of every session. For anything about the site itself (articles, Projects page, colours), the site repository's own `CLAUDE.md` is the authority if the two disagree.

## The project

**Working question:** For public school teachers in Melbourne, how long would it take to save a deposit and pay off a home that people on comparable incomes actually buy, and how has that changed over time?

**Audience:** recruiters, especially in the Australian public sector, and peers on LinkedIn. They should be able to read the work, trust the expertise behind it, and hire Daniel (a graduate analyst looking for a public sector role).

**Tone:** modern editorial and minimal, serious and careful, with a little playfulness.

### Scope

- **Now:** Melbourne only, using the Victorian datasets. Teachers in Victorian government schools.
- **Out of scope until Daniel asks:** other cities (Adelaide, Sydney, Perth), other professions, and other countries. Adelaide is houses only; Sydney has a restrictive licence; country comparisons are risky because pay, tax and mortgage structures differ. Do not plan for any of these.

### Decisions already made

- **Core method (suburb matching):** pair suburbs whose Census household income falls in a teacher-pay band with recent sale prices in those suburbs. The aim is what people at that income actually buy, not the city median.
- **Income group:** a band around the teacher pay scale, not a tax bracket (brackets are too wide). ±10% of gross weekly pay for three reference teachers (steps 1-1, 2-1, 2-6), single and couple (two teachers); a group needs at least 20 suburbs. See `docs/decisions.md` (2026-12-17).
- **Borrowing capacity** (the most a lender would allow) is a secondary comparison. The gap between capacity and what people actually buy is itself a finding.
- **Time mismatch:** the latest Census income data is 2021, but sales run to 2026. Show both: a clean 2021 snapshot (Census 2021 with 2020–2021 sales) as the validated base, and a clearly labelled roll-forward that adjusts 2021 incomes with the ABS Wage Price Index.
- **Income:** use after-tax income (including HECS where relevant). Show a single income and a couple's income side by side.
- **Money:** report real and nominal figures. Account for inflation and for salary growth along the pay scale.
- **Interest rates** are scenarios (for example low, historical average, recent peak), never forecasts.
- **Houses and units** are kept separate, because teacher-band buyers often buy units.
- **Python tooling:** `uv` for the environment and dependencies.
- **Notebooks:** `.ipynb` files edited in VS Code. Do not use the Jupyter web interface. Outputs are stripped on commit with `nbstripout`, run through `pre-commit`, so diffs stay clean. Add `nbdime` only if notebook merge conflicts become a problem.
- **Visualisation:** mock charts up in Python (matplotlib or Altair, using the site's colour tokens). Tableau is optional and the choice of final tool is made later. Other tools can be considered.
- **Raw data:** the Victorian files are committed to the repository, unmodified.

### Not yet decided

Ask before settling any of these, giving 2 or 3 options with a recommendation.

- Other development tools (for example `ruff`, `pytest`). Each is a dependency, so ask first. `pre-commit` and `nbstripout` are already approved.
- Final visualisation tool: Tableau (optional), Python (matplotlib or Altair), or another. Whichever is chosen must meet the site's chart rules (see "Charts"). Test with one chart before building the rest.
- How static chart images should look in dark mode (undecided on the site too).
- Whether to update with the 2026 Census when it is released (first release is scheduled for June 2027; the boundaries change, so a new concordance would be needed).
- Interactive charts or a calculator: a maybe-later site feature, so do not plan on them.

## Data sources

Cite every source with its retrieval date. Record each in `docs/data-sources.md`: file name, source URL, retrieval date and licence. Add each raw file's SHA-256 checksum to `data/SHA256SUMS` (the only place checksums are listed; `data/README.md` gives the commands).

| Source | Used for | Link |
| --- | --- | --- |
| Valuer-General Victoria, Property Sales Statistics (houses, units, land, summary; 2015–2025 and March quarter 2026) | Suburb median sale prices | https://www.land.vic.gov.au/valuations/resources-and-reports/property-sales-statistics |
| Data.Vic record, median house by suburb time series | Licence and metadata | https://discover.data.vic.gov.au/dataset/victorian-property-sales-report-median-house-by-suburb-time-series |
| ABS Census 2021 (DataPacks, GeoPackages) | Suburb household income and mortgage repayment medians | https://abs.gov.au/census/2021-data-releases |
| ABS Lending Indicators | State-level average loan sizes (plausibility check only) | https://www.abs.gov.au/statistics/economy/finance/lending-indicators/latest-release |
| ABS Consumer Price Index and Wage Price Index | Inflation (Melbourne) and the income roll-forward (Victoria) | See `docs/data-sources.md` |
| RBA statistical tables A2 and F6 | Cash rate and housing loan rates, for interest rate scenarios | See `docs/data-sources.md` |
| State Revenue Office Victoria | Land transfer (stamp) duty rates and concessions | See `docs/data-sources.md` |
| Victorian Government Schools Agreements 2013, 2017, 2022 and 2026 (Department of Education; 2013 from the Fair Work Commission) | Teacher pay rates, extracted to `teacher-pay-rates.csv` | See `docs/data-sources.md` |

Still to source: lending rules (the APRA serviceability buffer, the 5% deposit scheme). Income tax, HELP, rents, prices, wages, interest rates and stamp duty are sourced (see `docs/data-sources.md`).

### Licence and attribution

- Victorian sales data: the Data.Vic record shows CC BY 4.0, publisher Department of Transport and Planning. A data.gov.au mirror showed CC BY 3.0 Australia. Prefer Data.Vic and record the licence seen on the day of retrieval.
- Attribution statement for the README and site: "Contains data from Valuer-General Victoria, © State of Victoria (Department of Transport and Planning), licensed under CC BY 4.0. Data has been cleaned, combined and analysed by Daniel Stacy." Always say that the data was changed.
- Check the licence of any other source before committing its raw files.
- If Tableau Public is used, it makes the data in a published workbook public. Only upload data whose licence allows redistribution.

### Known limitations (Melbourne)

State these in the report and articles.

- Suburb medians only, so the price distribution within a suburb is not visible. Medians do not adjust for changes in the mix of properties sold.
- A suburb's quarterly median is not shown when it has fewer than 10 sales. Do not impute these values.
- The data runs about six months behind. The latest quarter is preliminary (about 93% of expected settled sales). Flag it wherever it is used.
- Legacies and gifts are excluded from the sales, which removes many non-market transfers.
- Census suburb names carry qualifiers (for example "Punchbowl (Canterbury-Bankstown - NSW)"), so joining to sales data needs a careful concordance and some manual fixes.
- Census income describes the whole suburb, including renters and long-term owners, not only recent buyers. Small areas also carry random error added by the ABS.
- The Census mortgage table (G38) is by dwelling structure, not by income. Mortgage-to-income ratios come from suburb medians.
- HILDA is likely unavailable to independent users, so it is not a planned cross-check.

## Writing and analysis standards

- Australian English (`en-AU`) everywhere: code comments, docs, commit messages and site copy. Follow the Australian Government Style Manual (for example an unspaced en dash for year ranges, 2022–2024).
- Sentence-case headings.
- State what the data can and cannot support. Report associations as associations. Give the uncertainty and name the limitations.
- Every assumption is a named parameter in code, and the results show how sensitive they are to each one.
- "Could afford" is a modelled scenario, not an observation of what teachers do. Keep the tone descriptive and neutral.
- Short and clear beats long and complete.

## What this project gives the site

A finished project can produce:

1. **A Projects page entry** (always). One object in the site's `src/pages/projects.astro`: `kind`, `title` (sentence case), `summary` (two or three sentences: what was asked, method and data, main finding, worded as an association unless causal), `year`, `tools`, optional `article`, `links` (code repository plus files, with type and size, for example `Report (PDF, 640 KB)`), and `data` (each source linked).
2. **One or two articles,** possibly a non-technical and a technical version. Each is `src/content/articles/<slug>/index.md` in the site repository. The slug becomes the URL and cannot change after publishing, so choose carefully. Required frontmatter: `title`, `description`, `pubDate` (`YYYY-MM-DD`), `tags` (from the fixed list in `src/content/tags.ts`; a new tag is added there first), `cover` and `coverAlt`. The cover is 16:9, at least 1600 × 900, PNG for charts, with metadata stripped.
3. **Files:** chart PNGs, a PDF report or slides in the site's `public/reports/` (descriptive, lowercase, hyphenated names; tagged PDFs with Title metadata), and small JSON or CSV files.

Raw data, notebooks and analysis code stay in this repository.

### Charts

- **Workflow:** mock up in Python (matplotlib or Altair) with the colour tokens below. The final tool is decided later. Tableau is optional, and other tools can be considered. If Tableau is used, Tableau Desktop does not run natively on Debian, so it would be Tableau Public in the browser, likely with CSV or Excel exports of the processed Parquet (confirm).
- **Check first, whatever the tool:** it must support the site's fonts (IBM Plex Sans, Libre Caslon Text), colours and contrast, and export PNGs at the required quality. Build one test chart before committing. If a tool cannot meet the site's rules, tell Daniel and propose an alternative.
- Export PNGs. Alt text gives the chart's takeaway, not just its type.
- Mostly greys, with ochre for the one series or value the chart is about. Never use ink blue in charts.
- Text and meaningful marks must meet WCAG AA contrast against the paper: 4.5:1 for text, 3:1 for marks.
- Fonts: IBM Plex Sans for labels and numbers, Libre Caslon Text for any chart title.

| Token | Use | Light | Dark |
| --- | --- | --- | --- |
| `--ink` | Text, axes, main data | `#121212` | `#faf9f6` |
| `--paper` | Background | `#faf9f6` | `#121212` |
| `--muted` | Secondary text, labels, context data | `#5c5c5c` | `#a3a19c` |
| `--rule` | Gridlines and thin dividers | `#d6d3cc` | `#3a3936` |
| `--accent` | Ink blue: links only, not chart data | `#1d4e89` | `#8db4e2` |
| `--chart-highlight` | Ochre: the one series a chart is about | `#9a5a12` | `#e0a75e` |

### Before publishing a report or slides

Check for leftover placeholders, wording that claims cause from correlation, and numbers that differ between the report and the slides.

## Data stack

- Python managed with `uv`. Commit `pyproject.toml`, `uv.lock` and `.python-version`. Run code with `uv run`. Ask before `uv add` or upgrading any dependency.
- pandas, with Parquet for stored data. R is fine where it fits.
- Notebooks are `.ipynb` in VS Code. `nbstripout` strips outputs on commit, run through `pre-commit` (`.pre-commit-config.yaml`). Ask before adding any other tool. Reusable logic (the mortgage model, tax, joins) lives in small tested modules in `src/`, not in notebooks.
- Daniel works in VS Code on Debian Linux, so prefer portable commands. Keep the project small and polished.

### Repository layout

The `data/` folders are decided (see `docs/decisions.md`, 2026-12-15). The rest is a proposal: confirm with Daniel before creating it.

```
README.md              what it is, how to run it, where the data comes from
CLAUDE.md
pyproject.toml, uv.lock, .python-version, .pre-commit-config.yaml
docs/decisions.md      architectural decisions, newest first
docs/data-sources.md   file, URL, retrieval date, licence
data/README.md         what each data folder holds; how to check the checksums
data/SHA256SUMS        checksums for every raw file
data/raw/              one folder per source, named <publisher>-<dataset>/
                       files keep their original names and are never edited
                       exceptions, extracted because no data file is published:
                       vic-schools-agreements/teacher-pay-rates.csv (from the agreement PDFs)
                       ato-tax-rates/*.csv (from ATO web pages),
                       education-student-contributions/*.csv,
                       aph-higher-education-chronology/*.csv and
                       sro-land-transfer-duty/{land-transfer-duty-rates,duty-concessions}.csv;
                       see each folder's README
                       reference PDFs and files over 5 MB are not committed
data/processed/        Parquet written by src/ (not committed; rebuilt from raw/)
data/tableau/          CSV exports for Tableau (only if Tableau is used)
src/                   small tested modules
notebooks/             exploration
outputs/mockups/       Python chart mock-ups
outputs/charts/        final PNGs
outputs/report/
tests/
```

## How Daniel works

- **Teaching mode.** Daniel is using these projects to learn professional tools and practice. When something new comes up, explain it in a short paragraph with an example. He will say per task whether he wants "explain as you go" or "do it, then summarise".
- **Ask before architectural decisions.** Give 2 or 3 options with trade-offs and a recommendation, then wait.
- **Plan first** before any change that touches several files.
- **Push back** on over-engineering, poor naming and skipped tests.
- **Ask first** before adding or upgrading dependencies, deleting files, or changing config files.
- **Git:**
  - Use feature branches and pull requests, with `main` always working. Branch names: `feat/...`, `fix/...`, `docs/...`, `chore/...`.
  - Small commits with Conventional Commits messages (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`, `ci:`).
  - Never commit or push unless asked. Suggest a branch name and a commit message instead.
- **Documentation:** keep `README.md` current (what the project is, how to run it, where the data comes from). Record architectural decisions in `docs/decisions.md`, newest first, with the decision, why and the trade-offs. Comment the why, not the what.
- **Privacy:** this repository is public. Never commit phone numbers, addresses, referee details, credentials or personal data in datasets.
