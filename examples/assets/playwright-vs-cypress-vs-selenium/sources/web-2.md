Source: web — https://docs.cypress.io/app/references/trade-offs

# Cypress docs: Trade-offs (official documentation)
Note: relevant sections extracted with WebFetch on 2026-12-21; paraphrased, not the full page.

## Permanent trade-offs
- Cypress is not a general-purpose automation tool. It is not designed for indexing the web, spidering links, performance testing, or scripting third-party sites; its sweet spot is testing your own application.
- Cypress commands run inside a browser. Test code runs in the browser, which gives direct access to the application under test but limits server-side integration. The only supported language is JavaScript. To reach a database or server, use `cy.task()`, `cy.request()` or Node events.
- You cannot drive two browsers at the same time. Tabs and popups opened inside that browser can be driven with the `@cypress/puppeteer` plugin (multi-tab testing guide).
- Each test is bound to a single superdomain. Cross-origin navigation within a test uses `cy.origin`.
- WebSocket connections work during tests, but Cypress does not intercept them, so it cannot stub or mock individual frames or messages. For real-time features the docs suggest stubbing everything in the browser, having the server act as the other participant, or running a separate background client controlled over HTTP.

## Temporary trade-offs
- No `cy.hover()` command yet; the docs offer workarounds.
- Most action commands simulate events in JavaScript rather than firing native browser events; `cy.press()` is the exception, for single key presses.
- iframe support is limited but works: same-origin iframes can be queried natively; a "switch into an iframe" command remains an open proposal.
