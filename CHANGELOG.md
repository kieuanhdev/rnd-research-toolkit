# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.4.0] - 2026-12-21

### Added
- English reports: set `"language": "en"` in `research.config.json`, or write the request in English.
  `sources_table.py` and `metrics.py` take `--lang en` (or `RESEARCH_LANG=en`).
- English README (the Vietnamese one moved to `README.vi.md`), CONTRIBUTING guide, issue templates.
- Example report in `examples/`: Playwright vs Cypress vs Selenium (full English run, 32 sources).

### Changed
- Slash command descriptions are in English.
- The infographic byline uses `team_name` and `reviewer` from the config instead of fixed names.

- `sources_table.py --map-analysis` renumbers NotebookLM's per-answer citations to the report's `[n]`
  (this was a manual step).

### Fixed
- arXiv: queries with a "quoted phrase" always failed with HTTP 400 (the quote was not percent-encoded).
  The collector now also backs off and retries on 429/503.
- Infographic in English mode: fixed labels switch to English with `<html lang="en">`; any number of
  groups (2–4) fills the width.
- Report frontmatter has `vendor` and `press` source counts.
- SKILL.md: Reddit is best effort (skip and note when blocked); what to do with a NotebookLM source stuck
  in `preparing`.
- The infographic template was excluded by `.gitignore`, so installs from GitHub could not render an
  infographic. Only the top-level `assets/` folder (report output) is ignored now.

## [0.3.0] - 2026-10-30

### Added
- Quick mode (`/research-quick`, no NotebookLM) and update mode (`/research-update`).
- Stack Overflow, GitHub issues and changelog sources.

## [0.2.2] - 2026-10-30
- README documents data sources and source labels.

## [0.2.1] - 2026-10-30
- `doctor --fix` installs missing tools after confirmation.

## [0.2.0] - 2026-10-30
- Initial release.

[0.4.0]: https://github.com/kieuanhdev/rnd-research-toolkit/compare/c0e50b4...v0.4.0
