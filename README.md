# rnd-research-toolkit

**English** · [Tiếng Việt](README.vi.md)

A [Claude Code](https://claude.com/claude-code) plugin that turns "which tool should we use for X?" into a
**cited decision report** in 10–20 minutes. It collects sources from YouTube, Hacker News, Reddit,
Stack Overflow, the tools' own GitHub issues and changelogs, official docs and arXiv; labels every source
(vendor, community, official docs, research, press); analyzes them with citations in Google NotebookLM;
fact-checks capability claims against official docs; pulls adoption metrics from GitHub and package
registries; and writes a Markdown report with an HTML infographic. Reports come out in **English or
Vietnamese**.

The point is to separate **what vendors say** from **what independent users report** and **what the
docs actually confirm**, so a team can make a decision it can defend.

[![Example infographic: Playwright vs Cypress vs Selenium](examples/assets/playwright-vs-cypress-vs-selenium/infographic.png)](examples/Playwright%20vs%20Cypress%20vs%20Selenium.md)

**Example:** [Playwright vs Cypress vs Selenium for web E2E testing](examples/Playwright%20vs%20Cypress%20vs%20Selenium.md), a real full run with
32 sources, all loaded into NotebookLM, plus the infographic above. Its
[`assets/`](examples/assets/playwright-vs-cypress-vs-selenium/) folder holds every source snapshot and
the full cited Q&A.

## What you get

A report like the example, with:

- **Decision summary**: 3–5 recommendations, each with a confidence level (High / Medium / Low) based on
  how many independent sources agree
- **Analysis** with `[n]` citations that show where vendors, users and docs disagree
- **Support matrix**: platform support, license, pricing and so on, each value linked to the official docs
  and a check date, or marked *unconfirmed* (never guessed)
- **Adoption metrics**: GitHub stars, last push, open issues, 30-day downloads (pub.dev, npm, PyPI,
  crates.io), straight from the APIs
- **Quick start** for the recommended tools, a **sources table** with labels, and an **infographic**
- Optional NotebookLM extras: audio overview, mind map, flashcards

Old reports can be refreshed later with `/research-update`, which only looks at what changed since then.

## Install

```
/plugin install rnd-research-toolkit --marketplace kieuanhdev/rnd-research-toolkit
```

On Claude Code older than 2.1.275, use two commands:

```
/plugin marketplace add kieuanhdev/rnd-research-toolkit
/plugin install rnd-research-toolkit
```

Then check your machine:

```
/research-doctor        # what's missing
/research-doctor fix    # lists install commands, asks, then installs
```

## Requirements

| What | How | Needed for |
|---|---|---|
| Python 3.9+ | usually preinstalled | everything |
| `yt-dlp` | `pipx install yt-dlp` | YouTube sources |
| `notebooklm-py` | `pipx install notebooklm-py`, then `notebooklm login` | full mode (cited analysis) |
| Playwright + Chrome/Chromium | `pip install --user playwright` | infographic image |
| `gh auth login` | optional | raises the GitHub limit from 60 to 5,000 requests/hour |

No API keys are needed. `/research-doctor fix` installs `yt-dlp`, `notebooklm-py`, Playwright and Chromium;
logins are always yours to do.

> **No Google account or NotebookLM?** Use `/research-quick`. It skips NotebookLM and YouTube, reads
> 8–12 sources directly, and still does the docs fact-check and metrics. It is also the automatic
> fallback when NotebookLM is unavailable. `notebooklm-py` is a community client, not an official Google API.

## Usage

Open Claude Code in the folder where reports should go, and just ask:

```
research AI-powered test automation tools for a Flutter app on Android and iOS
compare Patrol, Maestro and Detox for a Flutter app — which one should we pick?
YouTube only: research Claude Code skills vs MCP servers
```

Tip: say what you need to decide, name the tools you're considering, and state your team's constraints.

| Command | What it does |
|---|---|
| `/research <topic>` | full multi-source run (≈10–20 min) |
| `/research-quick <topic>` | fast version, no NotebookLM, fewer sources |
| `/research-update <report.md>` | refresh a report with only what's new since its date |
| `/research-youtube <topic>` | YouTube only |
| `/research-doctor [fix]` | check / set up the environment |

The report is saved as `<Topic>.md`, with an `assets/<topic>/` folder holding source snapshots, the full
cited Q&A and the infographic.

## Sources

About 20–30 sources per run; off-topic sources are never added to fill a quota.

| Source | How | Notes |
|---|---|---|
| YouTube | `yt-dlp`, filtered by date | with views/subscriber stats |
| Hacker News | free Algolia API | threads with comments only; thin coverage is reported as a finding |
| Reddit | web search `site:reddit.com` | often only partly retrievable; the report says so |
| Stack Overflow | free Stack Exchange API (300 requests/day) | answered questions only |
| GitHub issues | GitHub API, most-discussed issues of each tool | real user pain points; maintainer replies are marked |
| Changelogs | GitHub Releases or CHANGELOG | is the tool still moving, and what changed |
| Docs and tech blogs | web search + fetch | includes comparisons and migration stories |
| arXiv | arXiv API, full PDF | only when the topic has academic research |

Each source gets exactly one label: **Vendor**, **Community**, **Official docs**, **Research** or
**Press / roundup**. If a tool you asked about never shows up in the sources, the report says
"missing from the source set" instead of concluding that it doesn't exist.

## Configuration

Optional `research.config.json` in the working folder:

```json
{ "team_name": "Platform team", "reviewer": "Reviewer name", "output_dir": "reports", "language": "en" }
```

`language` is `vi` (default) or `en`. Writing your request in English also gives an English report.

## How it works

```
topic + angle → collect in parallel (YouTube · HN · Reddit/web · Stack Overflow · GitHub issues · docs · arXiv)
  → select + label → NotebookLM (one notebook) → cited analysis → fact-check against official docs
  → adoption metrics (GitHub + registries) → report + HTML infographic
```

The skills live in [`skills/`](skills/): `tech-research` (the workflow above), `youtube-search` and
`notebooklm-studio`, which also work on their own. The collectors are plain Python (standard library only)
with tests:

```
cd skills/tech-research && python3 -m unittest discover -s tests -t .
```

## Contributing

Issues and pull requests are welcome, especially new source collectors, package registries and report
languages. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
