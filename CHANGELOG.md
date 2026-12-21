# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.4.0] - unreleased

### Added
- English reports: set `"language": "en"` in `research.config.json`, or write the request in English.
  `sources_table.py` and `metrics.py` take `--lang en` (or `RESEARCH_LANG=en`).
- English README (the Vietnamese one moved to `README.vi.md`), CONTRIBUTING guide, issue templates.
- Example report in `examples/`: Playwright vs Cypress vs Selenium (full English run, 32 sources).

### Changed
- Slash command descriptions are in English.
- The infographic byline uses `team_name` and `reviewer` from the config instead of fixed names.

### Fixed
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

[0.4.0]: https://github.com/kieuanhdev/rnd-research-toolkit/compare/c0e50b4...HEAD
