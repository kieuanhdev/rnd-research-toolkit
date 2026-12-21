Source: web — https://docs.cypress.io/app/references/launching-browsers

# Cypress docs: Launching browsers (official documentation)
Note: relevant sections extracted with WebFetch on 2026-12-21; paraphrased, not the full page. Related page: https://docs.cypress.io/app/guides/cross-browser-testing

## Supported browsers (as listed)
Chrome for Testing; Chrome, Chrome Beta, Chrome Canary; Chromium; Edge, Edge Beta, Edge Canary, Edge Dev; Electron (deprecated, planned for removal); Firefox, Firefox Developer Edition, Firefox Nightly; WebKit (Experimental).

## WebKit (experimental)
- Cypress describes it as experimental support for WebKit, Safari's browser engine, and warns that you may encounter issues.
- Enabling it: add `experimentalWebKitSupport: true` to the configuration; on Linux install dependencies with `npx playwright install-deps webkit`; install the `playwright-webkit` npm package as a dev dependency; run e.g. `npx cypress run --browser webkit`.
- Apple does not ship Safari's automation on every platform, so WebKit testing is a practical way to check Safari behaviour from Windows, Linux or CI without a Mac. Cypress built the feature on Playwright's WebKit browser.
- Known limitations: `cy.origin()` is not supported; Test Replay is not supported; `cy.intercept()`'s `forceNetworkError` option is disabled; with `experimentalSingleTabRunMode` and video only the first spec's video is recorded; `cy.type()` differs in a few event details; stack traces may lack some function names. Full list: GitHub issues labelled `experiment: webkit`.

## Cross-browser testing in CI (cross-browser guide)
- Each target browser must be installed locally or in CI. Choose a browser with `cypress run --browser chrome`.
- Suggested CI strategies that balance confidence, test duration and infrastructure cost: run a secondary browser nightly; run extra browsers only when merging to a release branch; run only critical-path specs in a secondary browser; set different parallelism per browser and use Cypress Cloud groups to separate results; use the per-test `browser` option to include or exclude browsers.
- Cypress provides Docker images with set versions of Node, Chrome and Firefox for CI.
