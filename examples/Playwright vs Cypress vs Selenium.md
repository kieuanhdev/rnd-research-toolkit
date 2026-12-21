---
type: tech-research
topic: "Playwright vs Cypress vs Selenium for web end-to-end testing"
queries: {youtube: ["playwright vs cypress", "selenium vs playwright", "playwright vs cypress vs selenium"], hn: ["Playwright", "Cypress testing", "Cypress", "Selenium", "Playwright test", "end-to-end testing", "flaky tests", "WebDriver BiDi"], reddit: ["site:reddit.com playwright vs cypress vs selenium", "site:reddit.com/r/QualityAssurance playwright cypress migration", "site:reddit.com/r/softwaretesting selenium playwright 2026", "reddit playwright vs cypress which one 2026 r/QualityAssurance", "reddit r/webdev switched from cypress to playwright experience"], so: ["playwright cypress", "playwright selenium"], github: [microsoft/playwright, cypress-io/cypress, SeleniumHQ/selenium], web: ["Selenium WebDriver BiDi status 2026", "Cypress pricing Cloud Smart Orchestration parallelization", "playwright vs cypress vs selenium (blogs, docs)", "arxiv flaky end-to-end web UI tests"], arxiv: ['"end-to-end testing" web', '"flaky tests" UI', 'flaky tests web']}
date: 2026-12-21
notebook_id: 385eca44-95c2-4f99-95f3-439de5a35e3e
sources: {total: 32, youtube: 10, community: 11, docs: 6, research: 2, vendor: 2, press: 1}
deliverables: [infographic]
language: en
author: "Opus 5.5"
tags: [research, tech]
---

# Playwright vs Cypress vs Selenium for web end-to-end testing

**Prepared by:** Opus 5.5 (rnd-research-toolkit example)

> **Research question:** A web team starting a new E2E test suite in 2027: should we pick Playwright, Cypress or Selenium (WebDriver/BiDi)? We care about cross-browser coverage, flakiness, CI speed and cost, language support, and long-term maintenance.

## Decision summary

- **Default choice: Playwright.** It is the only one of the three that gives you Chromium, Firefox and WebKit behind one API, four official languages (JS/TS, Python, Java, .NET), and free parallel workers plus sharding without a paid service. All three capabilities are confirmed in the official docs, and the independent press roundup [7], community migration write-ups [10] and most of the YouTube comparisons [21, 24, 28, 30] point the same way. Confidence: **High** for the capability argument.
- **Pick Cypress only if** your team writes only JavaScript/TypeScript, values the interactive runner and component testing (React, Angular and Vue, with Svelte in alpha), and can accept two limits. WebKit support is still *experimental*, and parallel runs need recording to Cypress Cloud (the free Starter plan covers 500 test results a month). Confidence: **Medium**. The pro-Cypress case is mostly about developer experience, and the Reddit evidence for it was only partly retrievable [20].
- **Pick Selenium if** you must test **branded Safari on macOS** (Playwright and Cypress only drive a WebKit build), need Ruby or Kotlin bindings, or already run a Selenium Grid or Appium estate. In exchange you own the runner and Grid infrastructure, and the move to WebDriver BiDi is still in progress [4, 6]. Confidence: **Medium**. The capabilities are confirmed, but no source measures how mature BiDi is.
- **No tool makes flakiness go away.** Auto-waiting addresses the timing class of failures. The UI-flakiness research also finds environment, test-logic and test-runner causes, and finds that teams often fix flaky tests by refactoring them or deleting them [31, 32]. The "80% less flaky" figure for Playwright comes from one YouTube benchmark [30]. Confidence in any percentage: **Low**.
- **Treat speed and CI-cost numbers as anecdotes.** Figures such as 4 s / 5 s / 9 s per test [30], 290 ms vs 536 ms per action [28] and "2 h 27 min down to 16 min" [9] each rest on a single source, and [9] comes from a company that sells a Playwright reporting product. Run a one-week spike on your own app before you commit. Confidence: **Low**.

## Analysis

### Cross-browser coverage: "WebKit" is not "Safari"
The headline difference is how each tool reaches Safari. Playwright drives its own patched builds of Chromium, Firefox and WebKit. It can use branded Chrome and Edge through channels, but it **cannot drive branded Safari**, and the official docs ([1], Official docs) describe the WebKit build as an early warning of changes before they ship in Safari. Cypress supports the Chrome family, Edge and Firefox. Its WebKit support is labelled experimental, is built on Playwright's WebKit, and lacks `cy.origin()` and Test Replay ([3], Official docs). A GitHub issue shows a WebKit run in which sub-resource requests hung in the Cypress proxy ([13], Community). Selenium is the only one of the three that drives branded Safari, through Apple's `safaridriver` on macOS (official docs, see Support matrix). The press roundup ([7], Press / roundup) and NotebookLM's synthesis agree that Selenium has the widest browser reach. Some YouTube comparisons blur this and say Playwright covers "Safari" [27, 30]; the official docs contradict that wording.

For most teams this matters less than it sounds. A WebKit run on Linux CI catches most engine-level regressions cheaply, and the Playwright docs say macOS is closest to Safari [1]. Teams with Safari-only bugs in production, or with a contractual Safari requirement, are the ones who need Selenium or a cloud grid.

### Flakiness: auto-wait helps, but evidence of size is thin
Playwright checks that an element is visible, enabled, stable and unobstructed before acting, and its Trace Viewer records DOM, network and console output for CI failures ([7], Press / roundup). Cypress also auto-waits and offers time-travel debugging. Selenium leaves waiting to the framework and test author [7]. Two community accounts report fewer workarounds after moving from Cypress to Playwright ([10], Community; [9], Vendor), and an HN commenter in the Vibium thread says their flakiness has been much lower with Playwright ([18], Community). But a practitioner in the "flaky E2E tests at scale" thread ([17], Community) notes that even with Playwright they combine waits on selectors, load state and custom functions, because "ready" is application-specific.

The research agrees with that caveat. Romano et al. ([31], Research) studied 235 flaky UI tests from 62 web and Android projects and found causes beyond async waiting: environment, test-runner API issues and test-script logic. The fixes they recorded include 75 tests refactored and 73 tests removed. WEFix ([32], Research) generates explicit waits for web E2E tests. On 122 flaky tests from seven projects it reports 98% correct fixes and reduces runtime overhead from 3.7x (implicit waits) to 1.25x. Neither paper compares Playwright, Cypress and Selenium directly. The only numeric flakiness comparison (Playwright "80% less flaky" than baseline) is one YouTube benchmark ([30], Community) and is **unverified**.

### CI speed and cost: the parallelism model decides the bill
Here the official docs settle more than the benchmarks do:

- **Playwright** runs files in parallel workers by default and shards across CI jobs with `--shard=x/y`, merging blob reports locally (official docs). The press roundup and BigBinary both describe this as free scaling [7, 9].
- **Cypress**'s open-source runner is MIT-licensed, but `--parallel` requires `--record` to Cypress Cloud. The Starter plan is free for 500 test results a month, and paid plans start at $67 a month, billed annually (official docs and pricing page). Migration stories cite this paywall, and Cypress v13 blocking third-party reporters, as a reason to leave ([9], Vendor; [10], Community).
- **Selenium** scales through Selenium Grid, which is self-hosted or bought from a cloud grid vendor [7, 27]. An open GitHub issue on Grid 4.49.0 reports idle sessions that never expire and cannot be deleted. One commenter discusses a workaround that would remove the need for a daily restart ([16], Community).

The speed figures are consistent in direction but weak as evidence. A YouTube benchmark reports 4 s (Playwright), 5 s (Cypress) and 9 s (Selenium) for one test, plus 2 GB, 3 GB and 4 GB of RAM for 10 parallel tests ([30], Community). Another video reports 290 ms vs 536 ms per action ([28], Community), and a byte-level walkthrough explains why WebSocket control beats HTTP round trips ([22], Community). BigBinary reports a suite going from 2 h 27 min to 16 min ([9], Vendor). Michael Lynch's 2022 port reported 127 s to 84 s on CircleCI and calls his own measurement non-rigorous ([10], Community). Each number is single-source, and none of them is a cost figure in dollars.

### Language support
This is a hard filter, and all three tools' docs confirm their lists: Playwright supports JS/TS, Python, Java and .NET. Cypress supports JavaScript only, with TypeScript through official type declarations. Selenium's docs show Java, Python, C#, Ruby, JavaScript and Kotlin. The Selenium project argues that Playwright is the only other multi-language option ([8], Vendor). A mixed Java/.NET backend team can use either Playwright or Selenium. A Ruby shop is left with Selenium.

### Long-term maintenance: who carries which risk
- **Playwright** ships a minor release about every month: v1.62 through v1.66 between July and December 2026 ([5], Official docs). Recent releases dropped Ubuntu 20.04 and stopped testing on Node.js 20, and v1.62 replaced the experimental component-testing packages with a new, stable model [5]. Because browsers are bundled, OS support lags new distributions: Ubuntu 26.04 support was a feature request until the maintainers could get it in GitHub Actions ([11], Community). A teardown hang that one team saw about 20 times a day across hundreds of CI workers was closed without a reproduction ([12], Community).
- **Cypress**'s current docs mark Electron, the bundled default browser, as deprecated and due for removal. Runs that rely on it will fail once it is removed, so CI should install and name a real browser (official docs). The GitHub discussion [14] shows the decision went back and forth: the issue was closed in April 2026 with "not proceed … at this time", yet the docs now carry the deprecation. NotebookLM's answer missed the closure. This report corrects it from the issue and the docs.
- **Selenium** is moving from WebDriver Classic to BiDi, keeping backward compatibility, and keeps its CDP support only until BiDi lands ([4], Official docs). The changelog shows steady BiDi work in every binding across 4.50–4.55 ([6], Official docs). A Firefox 147 breakage turned out to be in Selenium IDE, which a maintainer described as unmaintained for over four years and effectively end-of-life ([15], Community). That matters if your team plans to use record-and-playback.

Selenium's own blog argues that comparison posts are clickbait and that Selenium Manager has fixed the driver-setup complaints ([8], Vendor). Selenium's creator, now building Vibium on WebDriver BiDi, offers a balanced view on HN: Playwright "wins the first derivative", Selenium the area under the curve ([18], Community). That comment is from someone with a stake in a new tool.

### Where the source types disagree
- **Vendor vs community on Selenium's relevance.** The Selenium project blog [8] says Selenium is as capable as competing tools. Community videos ask whether "Selenium is dead" [23] and rank it slowest [28, 30]. The docs support the Selenium side on capability (network interception, BiDi, Safari) but say nothing about speed.
- **Vendor and community vs docs on Safari.** Some videos say Playwright covers Safari [27, 30]. Playwright's own docs say branded Safari is not supported [1].
- **Tools vs research on flakiness.** Tool marketing and educators present auto-wait as the fix [7, 28]. The research shows a broader set of causes, and that refactoring or removal is a common outcome [31, 32].
- **Stake check.** Of the vendor-labelled sources, BigBinary sells a Playwright dashboard [9], TestMu AI sells cloud grids and frames local infrastructure as hard [27], and the Selenium blog is the project defending itself [8]. None of the sources comes from the Playwright or Cypress teams except their docs.

### Claims resting on a single source, and gaps
Single source: BigBinary's speed and cost numbers [9]; the byte-level protocol comparison [22]; the 80% flakiness figure and the RAM numbers [30]; and Lynch's 2022 timings [10]. NotebookLM also produced numbers that **no citation snippet contains**, so this report leaves them out: a "45% UI market share / 78k stars" claim (the GitHub API shows 103K stars today, see Adoption metrics), a "36x runtime overhead" claim, a 60–70% Cypress flakiness figure, and a video "ranking Cypress fastest".

The sources do not cover:
- a measured difference between Playwright's WebKit and real Safari;
- BiDi feature parity across Selenium's bindings;
- dollar TCO at scale (CI minutes against Cypress Cloud or grid subscriptions);
- any 2027 roadmap;
- the Reddit discussions themselves, which were only partly retrievable [19, 20].

## Support matrix

All facts checked against official docs on 2026-12-21. Capability facts from docs are `confirmed`. Quality or performance claims are not in this table.

| Tool | Chromium / Chrome / Edge | Firefox | WebKit / Safari | Languages | Parallel without a paid service | Multi-tab in one test | Component testing | Licence |
|---|---|---|---|---|---|---|---|---|
| **Playwright** | Yes: bundled Chromium, branded Chrome/Edge via channels ([docs](https://playwright.dev/docs/browsers), 2026-12-21) | Yes: Playwright's patched build, not branded Firefox ([docs](https://playwright.dev/docs/browsers), 2026-12-21) | WebKit build yes; **branded Safari no** ([docs](https://playwright.dev/docs/browsers), 2026-12-21) | JS/TS, Python, Java, .NET ([docs](https://playwright.dev/docs/languages), 2026-12-21) | Yes: workers + `--shard`, reports merged locally ([docs](https://playwright.dev/docs/test-sharding), 2026-12-21) | Yes: several pages per context, popups ([docs](https://playwright.dev/docs/pages), 2026-12-21) | Yes: new model described as stable; old experimental packages removed ([docs](https://playwright.dev/docs/test-components), 2026-12-21) | Apache-2.0 ([repo](https://github.com/microsoft/playwright), 2026-12-21) |
| **Cypress** | Yes: Chrome family, Edge; Electron deprecated ([docs](https://docs.cypress.io/app/references/launching-browsers), 2026-12-21) | Yes ([docs](https://docs.cypress.io/app/references/launching-browsers), 2026-12-21) | WebKit **experimental**; no branded Safari ([docs](https://docs.cypress.io/app/references/launching-browsers), 2026-12-21) | JavaScript only; TypeScript via official types ([docs](https://docs.cypress.io/app/references/trade-offs), 2026-12-21) | **No**: `--parallel` needs `--record` to Cypress Cloud; Starter free for 500 results/month ([docs](https://docs.cypress.io/cloud/features/smart-orchestration/parallelization), [pricing](https://www.cypress.io/pricing), 2026-12-21) | Limited: one browser; tabs via `@cypress/puppeteer`; one superdomain per test ([docs](https://docs.cypress.io/app/references/trade-offs), 2026-12-21) | Yes: React, Angular, Vue; Svelte alpha ([docs](https://docs.cypress.io/app/component-testing/get-started), 2026-12-21) | MIT for the app; Cloud is paid SaaS ([pricing](https://www.cypress.io/pricing), 2026-12-21) |
| **Selenium** | Yes ([docs](https://www.selenium.dev/documentation/webdriver/browsers/), 2026-12-21) | Yes ([docs](https://www.selenium.dev/documentation/webdriver/browsers/), 2026-12-21) | **Branded Safari yes**, via `safaridriver` on macOS; iOS via Appium ([docs](https://www.selenium.dev/documentation/webdriver/browsers/safari/), 2026-12-21) | Java, Python, C#, Ruby, JavaScript, Kotlin ([docs](https://www.selenium.dev/documentation/), 2026-12-21) | Yes, self-hosted: Selenium Grid; runner parallelism depends on your runner ([docs](https://www.selenium.dev/documentation/grid/), 2026-12-21) | Yes: window handles, `new_window` ([docs](https://www.selenium.dev/documentation/webdriver/interactions/windows/), 2026-12-21) | unconfirmed | Apache-2.0 ([repo](https://github.com/SeleniumHQ/selenium), 2026-12-21) |

Selenium's WebDriver BiDi: the docs say the migration from Classic to BiDi is in progress, the low-level BiDi API is internal, and CDP support is temporary ([docs](https://www.selenium.dev/documentation/webdriver/bidi/), 2026-12-21). How complete BiDi is per browser and binding: unconfirmed.

## Adoption metrics

| Tool | GitHub stars | Last push | Open issues + PRs | Downloads (30 days) | Fetched |
|---|---|---|---|---|---|
| Playwright | 103K | 2026-12-21 | 35 | @playwright/test (npm): 590.7M; playwright (npm): 803.5M; playwright (PyPI): 149M | 2026-12-21 |
| Cypress | 51.1K | 2026-12-21 | 815 | cypress (npm): 32.1M | 2026-12-21 |
| Selenium | 34.7K | 2026-12-21 | 191 | selenium-webdriver (npm): 9.2M; selenium (PyPI): 26.2M | 2026-12-21 |

Stars and downloads measure attention and installs, not test-suite quality. Playwright's download counts also include browser automation and AI-agent use beyond testing (the HN results were dominated by such projects), so they overstate testing adoption. Selenium's largest ecosystem, Java on Maven, is not counted: no data. Playwright's low open-issue count reflects how the repo triages issues, not an absence of bugs.

## Quick start

Compiled from official docs, not run.

**Playwright** ([intro](https://playwright.dev/docs/intro), [sharding](https://playwright.dev/docs/test-sharding)). Requires Node.js 22, 24 or 26.

```bash
npm init playwright@latest          # choose TypeScript, tests folder, optional GitHub Actions workflow, install browsers
npx playwright test                 # headless, parallel, Chromium + Firefox + WebKit by default
npx playwright test --ui            # UI mode for local debugging
npx playwright show-report          # HTML report
npx playwright install --with-deps  # on CI: browsers plus OS dependencies
npx playwright test --shard=1/4     # split across 4 CI jobs; use reporter 'blob' on CI, then:
npx playwright merge-reports --reporter html ./all-blob-reports
```

**Selenium, if you need branded Safari** ([Safari docs](https://www.selenium.dev/documentation/webdriver/browsers/safari/)). On a macOS runner, enable Apple's bundled driver once with `safaridriver --enable`, then point the Safari tests at it. Selenium Manager resolves the other browser drivers automatically.

## Conclusions & recommendations

1. **Start the new suite on Playwright Test in TypeScript**, unless your test authors are in Python, Java or .NET; then use that binding. Run Chromium on every PR, and Firefox and WebKit on merge or nightly. Turn on traces for retries from day one.
2. **Decide on Safari explicitly.** If WebKit-on-Linux is acceptable, you are done. If you need branded Safari, add a small Selenium (or cloud-grid) smoke suite on macOS rather than choosing Selenium for everything.
3. **Budget CI by parallelism model, not by licence.** All three tools are free and open source. With Playwright you pay only for CI minutes. With Cypress, parallel runs are tied to Cypress Cloud plans. With Selenium, you either host and operate a Grid or rent one.
4. **Handle flakiness as a process.** Use auto-wait plus explicit waits for application states, and a quarantine and deletion policy. Track a flake rate per test. The research suggests that many flaky tests end up refactored or removed, whatever the tool [31].
5. **Choose Cypress only for a JS-only frontend team** that wants component tests and the interactive runner, and is fine with Chromium and Firefox. Pin a real browser in CI now, because Electron is deprecated.
6. **Re-check in 2027:** Selenium BiDi coverage per binding, Cypress WebKit leaving experimental status, and Playwright's Node and OS support matrix.

## Sources

| # | Kind | Label | Source | Publisher / author | NotebookLM |
|---|---|---|---|---|---|
| 1 | web | Official docs | [Playwright docs: Browsers](https://playwright.dev/docs/browsers) | Microsoft / Playwright | ready |
| 2 | web | Official docs | [Cypress docs: Trade-offs](https://docs.cypress.io/app/references/trade-offs) | Cypress.io | ready |
| 3 | web | Official docs | [Cypress docs: Launching browsers (WebKit experimental)](https://docs.cypress.io/app/references/launching-browsers) | Cypress.io | ready |
| 4 | web | Official docs | [Selenium docs: WebDriver BiDi](https://www.selenium.dev/documentation/webdriver/bidi/) | Selenium project | ready |
| 5 | changelog | Official docs | [Playwright releases (latest 10)](https://github.com/microsoft/playwright/releases) | microsoft/playwright | ready |
| 6 | changelog | Official docs | [Selenium releases (latest 10)](https://github.com/SeleniumHQ/selenium/releases) | SeleniumHQ/selenium | ready |
| 7 | web | Press / roundup | [Selenium vs. Cypress vs Playwright: Choosing your test automation framework](https://stackoverflow.blog/2026/06/15/selenium-vs-cypress-vs-playwright-choosing-your-test-automation-framework/) | Stack Overflow Blog (CapeStart authors) | ready |
| 8 | web | Vendor | [Selenium Vs … blog posts](https://www.selenium.dev/blog/2024/selenium-vs-blog-posts/) | Selenium project (David Burns) | ready |
| 9 | web | Vendor | [Why we switched from Cypress to Playwright](https://bigbinary.com/blog/why-we-switched-from-cypress-to-playwright) | BigBinary | ready |
| 10 | web | Community | [On Migrating from Cypress to Playwright](https://mtlynch.io/notes/cypress-vs-playwright/) | Michael Lynch (personal blog) | ready |
| 11 | gh-issue | Community | [[Feature]: Ubuntu 26.04 LTS support](https://github.com/microsoft/playwright/issues/40117) | microsoft/playwright #40117 | ready |
| 12 | gh-issue | Community | [[Bug]: Playwright randomly not exitting](https://github.com/microsoft/playwright/issues/39753) | microsoft/playwright #39753 | ready |
| 13 | gh-issue | Community | [[webkit] Sub-resource requests timeout through Cypress proxy (Cypress 15.15.0)](https://github.com/cypress-io/cypress/issues/33926) | cypress-io/cypress #33926 | ready |
| 14 | gh-issue | Community | [Remove Electron as a supported and default browser](https://github.com/cypress-io/cypress/issues/33524) | cypress-io/cypress #33524 | ready |
| 15 | gh-issue | Community | [Selenium tests are failing on Firefox 147](https://github.com/SeleniumHQ/selenium/issues/16915) | SeleniumHQ/selenium #16915 | ready |
| 16 | gh-issue | Community | [Selenium Grid 4.49.0 - idle sessions are not removed after session timeout](https://github.com/SeleniumHQ/selenium/issues/18062) | SeleniumHQ/selenium #18062 | ready |
| 17 | hn | Community | [Ask HN: How do you manage flaky E2E tests at scale?](https://news.ycombinator.com/item?id=46967724) | Hacker News | ready |
| 18 | hn | Community | [Show HN: Vibium – Browser automation for AI and humans, by Selenium's creator](https://news.ycombinator.com/item?id=46377597) | Hacker News | ready |
| 19 | reddit | Community | [Exploring Migration from Cypress to Playwright - Anyone Made the Switch?](https://www.reddit.com/r/QualityAssurance/comments/1kli5x6/exploring_migration_from_cypress_to_playwright/) | r/QualityAssurance | partial |
| 20 | reddit | Community | [Why I'm sticking with Cypress for Rails devs](https://www.reddit.com/r/rails/comments/1kaq0ap/why_im_sticking_with_cypress_for_rails_devs/) | r/rails | partial |
| 21 | youtube | Community | [Selenium vs Playwright: Which Is Better for Automation Testing in 2026?](https://www.youtube.com/watch?v=M_hxCS7D6l4) | Mukesh otwani | ready |
| 22 | youtube | Community | [Why does Playwright feel faster than Selenium? A byte-level comparison.](https://www.youtube.com/watch?v=5s8_f0QWq34) | Naveen AutomationLabs | ready |
| 23 | youtube | Community | [Is Selenium Dead in 2027? The Truth in 5 Facts (Selenium vs Playwright)](https://www.youtube.com/watch?v=ADsQMpzqCTs) | The Testing Academy | ready |
| 24 | youtube | Community | [Selenium vs Cypress vs Playwright — Full Feature Comparison (Which Wins in 2026?)](https://www.youtube.com/watch?v=98mCHYPlyko) | automatewithamit | ready |
| 25 | youtube | Community | [Selenium vs Cypress vs Playwright 🔥 Complete Architecture Comparison](https://www.youtube.com/watch?v=4Nvbmf9rvIw) | Techie Praveen | ready |
| 26 | youtube | Community | [Playwright vs Cypress 2026 \| Which Automation Testing Tool Should You Learn?](https://www.youtube.com/watch?v=q2SGKMu63lI) | Test Automation 101 | ready |
| 27 | youtube | Vendor | [Best End-to-End (E2E) Testing Tools 2026: Playwright vs Cypress vs Selenium vs Appium](https://www.youtube.com/watch?v=dvlnwroyhWo) | TestMu AI (Formerly LambdaTest) | ready |
| 28 | youtube | Community | [Playwright vs Selenium: YES there is a Clear WINNER!  #softwaretesting #qaengineer #testautomation](https://www.youtube.com/watch?v=KhsujUKfcn8) | QA Revolution | ready |
| 29 | youtube | Community | [Selenium vs Playwright vs Cypress vs Appium \| Complete Comparison 2026](https://www.youtube.com/watch?v=Ot8_UJFoXJ4) | Viplove QA - SDET | ready |
| 30 | youtube | Community | [Playwright vs Cypress vs Selenium — 3 Candidates, One Champion in 2026!](https://www.youtube.com/watch?v=7kHKzcKTgxc) | QA Routine | ready |
| 31 | arxiv | Research | [An Empirical Analysis of UI-based Flaky Tests](https://arxiv.org/abs/2103.02669) | Romano et al. (arXiv 2103.02669) | ready |
| 32 | arxiv | Research | [WEFix: Intelligent Automatic Generation of Explicit Waits for Efficient Web End-to-End Flaky Tests](https://arxiv.org/abs/2402.09745) | Liu et al. (arXiv 2402.09745) | ready |

- **By kind:** youtube: 10, web: 8, gh-issue: 6, changelog: 2, hn: 2, reddit: 2, arxiv: 2
- **By label:** Community: 20, Official docs: 6, Vendor: 3, Research: 2, Press / roundup: 1
- **Loaded into NotebookLM:** 32/32 (2 of them, the Reddit rows, only as title plus search snippet)

| # | Video | Channel | Subscribers | Views | Views/Subs | Duration | Published | NotebookLM |
|---|---|---|---|---|---|---|---|---|
| 1 | [Selenium vs Playwright: Which Is Better for Automation Testing in 2026?](https://www.youtube.com/watch?v=M_hxCS7D6l4) | Mukesh otwani | 219K | 52.7K | 0.24x | 5:34 | 2026-03-25 | ready |
| 2 | [Why does Playwright feel faster than Selenium? A byte-level comparison.](https://www.youtube.com/watch?v=5s8_f0QWq34) | Naveen AutomationLabs | 423K | 4.6K | 0.01x | 22:21 | 2026-07-13 | ready |
| 3 | [Is Selenium Dead in 2027? The Truth in 5 Facts (Selenium vs Playwright)](https://www.youtube.com/watch?v=ADsQMpzqCTs) | The Testing Academy | 208K | 7.4K | 0.04x | 5:58 | 2026-11-15 | ready |
| 4 | [Selenium vs Cypress vs Playwright — Full Feature Comparison (Which Wins in 2026?)](https://www.youtube.com/watch?v=98mCHYPlyko) | automatewithamit | 10.3K | 614 | 0.06x | 8:28 | 2026-05-18 | ready |
| 5 | [Selenium vs Cypress vs Playwright 🔥 Complete Architecture Comparison](https://www.youtube.com/watch?v=4Nvbmf9rvIw) | Techie Praveen | 10.4K | 101 | 0.01x | 21:48 | 2026-12-07 | ready |
| 6 | [Playwright vs Cypress 2026 \| Which Automation Testing Tool Should You Learn?](https://www.youtube.com/watch?v=q2SGKMu63lI) | Test Automation 101 | 47.6K | 261 | 0.01x | 16:19 | 2026-06-22 | ready |
| 7 | [Best End-to-End (E2E) Testing Tools 2026: Playwright vs Cypress vs Selenium vs Appium](https://www.youtube.com/watch?v=dvlnwroyhWo) | TestMu AI (Formerly LambdaTest) | 42.7K | 466 | 0.01x | 11:01 | 2026-11-17 | ready |
| 8 | [Playwright vs Selenium: YES there is a Clear WINNER!  #softwaretesting #qaengineer #testautomation](https://www.youtube.com/watch?v=KhsujUKfcn8) | QA Revolution | 11.2K | 4.5K | 0.40x | 5:46 | 2026-04-29 | ready |
| 9 | [Selenium vs Playwright vs Cypress vs Appium \| Complete Comparison 2026](https://www.youtube.com/watch?v=Ot8_UJFoXJ4) | Viplove QA - SDET | 1.9K | 897 | 0.47x | 15:36 | 2026-04-04 | ready |
| 10 | [Playwright vs Cypress vs Selenium — 3 Candidates, One Champion in 2026!](https://www.youtube.com/watch?v=7kHKzcKTgxc) | QA Routine | 699 | 586 | 0.84x | 6:49 | 2026-02-25 | ready |

- **Videos analyzed:** 10, from 10 channels
- **Total views:** 72.2K (median 755)
- **Median views/subs:** 0.05x; standout: Playwright vs Cypress vs Selenium — 3 Candidates, One Champion in 2026! (QA Routine, 0.84x)
- **Search scan:** 54 candidates, 0 unreadable

Engagement is modest. Only the Mukesh otwani video passed 50K views, and the high views/subs ratios belong to small channels (QA Routine, Viplove QA), where a few hundred views move the ratio a lot. Treat the ratio as a rough signal of reach, not of quality.

## Deliverables

![Infographic](assets/playwright-vs-cypress-vs-selenium/infographic.png)

No NotebookLM deliverables were requested for this run (no audio, flashcards or mind map). The notebook remains available for follow-up questions.

## Method & notes

- **Mode:** full multi-source run, English report.
- **Queries per source:** listed in the frontmatter.
  - YouTube: 3 queries, last 12 months, 54 candidates scanned, 34 unique. Shorts and clips under 2 minutes were skipped, as were channels named after a single tool and Portuguese-language videos. The 10 selected come from 10 channels; one of them is in Hindi [25], and NotebookLM read its transcript.
  - Hacker News: 8 queries, last 24 months. Thin for testing: most Playwright hits were AI-agent or scraping projects, and "Cypress testing" returned 0. Two threads kept.
  - Stack Overflow: 2 queries; only how-to questions with 0–1 score. None was relevant to the decision, so none was kept (a finding, not a failure).
  - GitHub issues: the 10 most-commented issues of the last 12 months per repo; 2 per tool kept.
  - Docs and blogs: WebSearch and WebFetch.
- **Reddit:** only partly retrievable. WebFetch is blocked on reddit.com, and `site:reddit.com` searches returned no reddit.com URLs, only blogs and Reddit mirrors. Two thread titles and their search snippets were saved and marked `partial` [19, 20].
- **arXiv:** the arXiv collector failed. The first (parallel) run returned HTTP 400 for both quoted-phrase queries, and every retry over about 25 minutes returned HTTP 429. Two papers were found with WebSearch and loaded by PDF URL instead [31, 32]. Both are older than the 24-month window (2021 and 2024); they were kept because they are the directly relevant empirical work.
- **Labels:** these judgement calls are worth stating.
  - BigBinary [9] is labelled Vendor because it sells a Playwright reporting dashboard.
  - The Selenium project blog [8] is Vendor because it is the tool's maker.
  - TestMu AI [27] is Vendor because it sells cloud test grids.
  - YouTube educators who sell courses are labelled Community: they have no stake in a specific tool.
  - The Vibium HN thread [18] is Community, though its author has a stake in a new BiDi-based tool.
- **Snapshots:** docs and blog snapshots are WebFetch extractions, paraphrased and not full text. HN, GitHub and changelog snapshots come from the collector scripts.
- **NotebookLM:** notebook `385eca44-95c2-4f99-95f3-439de5a35e3e`, 32/32 sources loaded.
  - The Playwright changelog [5] first failed with a Google 503 (`UNCONFIRMED_WRITE`). A half-written copy stayed stuck in "preparing", so it was re-added in one top-up round, which succeeded.
  - The stuck copy is still in the notebook, is unused, and is not cited.
  - Six questions were asked as one conversation, in English.
- **Verification:**
  - Headline numbers were spot-checked against NotebookLM's citation snippets.
  - Confirmed: 4 s / 5 s / 9 s, 2 / 3 / 4 GB and "80% less flaky" [30]; 290 ms / 536 ms [28]; and 75 refactored / 73 removed tests [31].
  - Dropped as unverified (no snippet contains them): "45% market share / 78k stars", "36x runtime overhead", "Cypress 60–70% less flaky", and "Cypress is fastest".
  - Corrected: NotebookLM presented Cypress #33524 as an ongoing removal initiative. The issue was closed in April 2026 without proceeding, while the current docs mark Electron deprecated. The report states both.
  - Corrected: Selenium #16915 concerns Selenium IDE, not WebDriver.
  - Capability facts in the Support matrix come from official docs, checked outside NotebookLM.
- **Run time:** 2026-12-21, 11:32 → 12:00 local time, about 28 minutes. NotebookLM loading (about 5 minutes, plus a top-up) and analysis (about 5 minutes) took the largest share.
- **Full Q&A:** [analysis-mapped.md](assets/playwright-vs-cypress-vs-selenium/analysis-mapped.md)
