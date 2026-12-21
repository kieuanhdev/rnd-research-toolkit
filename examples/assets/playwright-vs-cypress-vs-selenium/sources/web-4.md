Source: web — https://www.selenium.dev/documentation/webdriver/bidi/

# Selenium docs: WebDriver BiDi (official documentation)
Note: relevant sections extracted with WebFetch on 2026-12-21; paraphrased, not the full page.

- WebDriver BiDi is a W3C standard bidirectional protocol for browser automation, created by the Selenium project together with browser vendors. It adds a WebSocket connection to WebDriver so scripts can receive browser events such as network requests, console messages and JavaScript errors. The page calls it the cross-browser replacement for the Chrome DevTools Protocol (CDP).
- Selenium is moving its whole implementation from WebDriver Classic to WebDriver BiDi, keeping backward compatibility as much as possible.
- Low-level BiDi domains are reachable from code, but the stated goal is high-level APIs for real-world tasks; the low-level components are not documented. A warnings page states that the BiDi implementation API is internal.
- Enabling BiDi requires the `webSocketUrl` capability in browser options. Examples are shown for Java, Python, C#, Ruby, JavaScript and Kotlin. Feature docs are grouped into Logging, Network and Script.
- CDP support in Selenium is described as temporary until WebDriver BiDi has been implemented.
