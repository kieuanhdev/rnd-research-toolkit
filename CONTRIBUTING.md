# Contributing

Thanks for helping. Issues and pull requests in English or Vietnamese are both fine.

## Good first contributions

- **A new source collector**, e.g. Lobsters, dev.to, GitHub Discussions, or a package registry
  (Maven Central, Go, NuGet, Packagist) in `metrics.py`.
- **A new report language**: add a column to `STRINGS` and `LABELS` in
  `skills/tech-research/scripts/common.py`, add it to `LANGS`, and list the translated headings in the
  **Output language** section of `skills/tech-research/SKILL.md`.
- **A sample report** for `examples/` from a real run (remove anything private first).
- Bug reports with the command you ran and the `assets/<topic>/` files that show the problem.

## Ground rules for collectors

- Python standard library only, so the plugin installs with nothing but Python 3.9+.
- Never crash a research run: return `(value, error)` like `common.get_json`, and print
  `{"results": [], "error": "..."}` instead of raising.
- Numbers come from APIs, never estimates. Missing data renders as `no data` / `không có dữ liệu`.
- Add tests with saved API responses in `tests/fixtures/`; tests must not hit the network.

## Running the tests

```
cd skills/tech-research
python3 -m unittest discover -s tests -t .
```

## Changing the workflow

The behavior lives in `skills/*/SKILL.md`. Keep instructions concrete (exact commands, exact labels), and
explain *why* a rule exists, so the model can handle cases the rule didn't foresee. Add a line to
`CHANGELOG.md` under the unreleased version.
