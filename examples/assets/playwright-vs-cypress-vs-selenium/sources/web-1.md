Source: web — https://playwright.dev/docs/browsers

# Playwright docs: Browsers (official documentation)
Note: relevant sections extracted with WebFetch on 2026-12-21; paraphrased, not the full page.

## Supported browsers
- Chromium: Playwright uses open-source Chromium builds by default. It typically supports the next Chromium version before it reaches Google Chrome and Edge.
- Google Chrome and Microsoft Edge: Playwright can drive these branded browsers if they are installed, using the `chrome`, `msedge` and related channels. Stable and Beta channels are supported. `npx playwright install msedge` can install Edge.
- Firefox: Playwright tracks the current Firefox Stable build. Branded Firefox is not supported, because Playwright relies on patches that branded builds don't include.
- WebKit: Playwright's WebKit is built from the latest WebKit main branch, often before those changes reach Safari. Branded Safari is not supported, for the same patching reason.

## WebKit vs Safari
WebKit is the open-source engine Safari uses, but Playwright's WebKit is a separate build. Playwright cannot test the branded Safari app; its WebKit build is meant to give early warning of changes before they ship in Safari. Media codecs and some features vary across Linux, macOS and Windows. WebKit on Linux CI is usually the cheapest option; macOS is closest to Safari.

## Installation
- `npx playwright install` installs the default browsers; `npx playwright install webkit` installs one.
- `npx playwright install-deps` installs OS dependencies; `npx playwright install --with-deps chromium` does both.
- `npx playwright install --with-deps --only-shell` installs only the headless shell (CI, headless only).
- Playwright uses a separate Chromium headless shell for headless runs by default; `channel: 'chromium'` opts into Chrome's new headless mode, closer to headed Chrome.
- Enterprise browser policies can interfere with Playwright controlling Chrome and Edge.
- Playwright may remove unused browser versions during updates (`--no-remove` or `PLAYWRIGHT_SKIP_BROWSER_GC=1` prevents that).
