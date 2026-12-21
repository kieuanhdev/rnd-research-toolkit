Source: web — https://mtlynch.io/notes/cypress-vs-playwright/

# On Migrating from Cypress to Playwright (independent personal blog)
Author: Michael Lynch. Date: October 25, 2022 (update October 26, 2022).
Note: extracted with WebFetch on 2026-12-21; paraphrased, not the full post. The post is older than the rest of the source set.

## Why he migrated
After about four years with Cypress, one day with Playwright convinced him it was much better. He ported PicoShare's 10 end-to-end tests in about five dev hours. He cited Cypress gaps in file upload and hover support, no terminal logging, and a weak fit for headless and Docker-based workflows.

## Speed (not a rigorous measurement, per the author)
- CircleCI: Cypress 127 s vs Playwright 84 s (34% less).
- Local machine: Cypress 40 s vs Playwright 7 s (about 5x).
- Docker images: cypress/included:10.9.0 940 MB vs playwright:v1.26.0-focal 651 MB.

## API differences
- Assertions: Cypress mixes `should`, `expect` and `assert`; Playwright uses one `expect` API.
- Async: Cypress results only pretend to be Promises; Playwright methods return real Promises.
- Text matching: Playwright normalises whitespace.
- Shadow DOM: Playwright pierces it by default (Cypress has an `includeShadowDom` option, as a reader pointed out).
- Playwright can start your app server through config.

## Debugging
Cypress has no official way to print to stdout; Playwright's console.log output appears in the terminal.

## Downsides of Playwright he noted
Confusingly similar `toHaveText`/`toContainText`; `expect(locator)` breaks left-to-right reading; HTML report viewer did not work on CircleCI; the official Docker image does not include Playwright itself; concern about depending on Microsoft.

## Downsides of Cypress he noted
Small open-source team; at the time the core repo had 2,782 open bugs vs 603 for Playwright; parallel tests are a paid SaaS feature. In Cypress's favour: CI artifacts are easy to view.
