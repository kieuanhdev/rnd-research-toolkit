Source: web — https://bigbinary.com/blog/why-we-switched-from-cypress-to-playwright

# Why we switched from Cypress to Playwright (BigBinary blog)
Author: S Varun. Date: September 18, 2024. Stake: BigBinary builds NeetoPlaydash, a Playwright reporting dashboard, mentioned in the post.
Note: extracted with WebFetch on 2026-12-21; paraphrased, not the full post.

## Reasons for switching
- Cost and paywalled features: Cypress v13 blocked third-party reporters, pushing the team towards the paid Cypress Cloud or an older Cypress version. Parallelism and orchestration sit behind the Cypress Cloud paywall, while Playwright includes them.
- Speed: the article calls Cypress the slowest of the JS e2e frameworks.
- Memory: Cypress's architecture ties test memory to the browser, causing repeated mid-test crashes. Playwright runs tests in Node.js and talks to browsers over protocol sessions.
- Flakiness: Cypress retries queries but not whole command chains, so chained commands can fail unexpectedly.
- Async: Cypress queues commands, so storing a value requires closures and aliases; Playwright uses ordinary async/await.
- Browser support: Cypress WebKit support was still beta and ran one browser per execution; Playwright supports WebKit, mobile device presets, and running the same test across browsers concurrently.
- Multiple tabs and users: Cypress could not easily test two users at once (e.g. chat sender and receiver); Playwright supports multiple tabs and browser contexts.
- Iframes: Cypress runs the app under test inside an iframe, which can cause cookie/SameSite errors; Playwright provides `frameLocator`.
- Tooling: waiting, test steps, iframe handling and grep filtering needed plugins in Cypress but are built into Playwright.

## Numbers reported by the team
- Simple page-title test: Cypress 16.09 s vs Playwright 1.82 s (88.68% improvement).
- Authentication flow: about 2 minutes in Cypress, under 20 seconds in Playwright.
- One product's total test duration: from 2 h 27 min to 16 min (89.12% reduction).
- Weekly test updates for text changes: from 22 to 2.
- Reporting costs: down 77%, from $405 to $90 per month, after building their own reporter.

## Downsides
The post lists no downsides for Playwright.
