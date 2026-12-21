Source: GitHub Releases — https://github.com/SeleniumHQ/selenium/releases

# Changelog SeleniumHQ/selenium

## nightly (pre-release) · 2026-12-21
<!-- Release notes generated using configuration in .github/release.yml at 7ce5ef6605945d7006e8aa4ad790a9d27173f145 -->

## What's Changed
* [py] Fix the RGB value of rebeccapurple in Color by @jaduichirag in https://github.com/SeleniumHQ/selenium/pull/18467
* [build] add nightly Copilot agent that opens draft PRs for flaky test fixes by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18463
* [dotnet] [bidi] Add Title for browsing context info by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18482
* [rb] Release a stopped service instead of holding it until the process exits by @ikraamg in https://github.com/SeleniumHQ/selenium/pull/17894
* [py] Send noProxy as a list in the proxy capability by @jaduichirag in https://github.com/SeleniumHQ/selenium/pull/18469
* [py] Anchor hex patterns and parse hex alpha in Color.from_string by @N4bih4 in https://github.com/SeleniumHQ/selenium/pull/18470
* [java] Return concrete options type from fluent setters on Chrome/Edge/Electron options by @wangentong50-cmyk in https://github.com/SeleniumHQ/selenium/pull/18485
* [py] Parse oklab() and oklch() in Color.from_string by @N4bih4 in https://github.com/SeleniumHQ/selenium/pull/18486
* [py] Match rendered text in Select.deselect_by_visible_text by @shreyanshj10 in https://github.com/SeleniumHQ/selenium/pull/18476
* [py] Escape id, class, and name locators by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18405
* [rb] Update Safari BiDi spec guards for Safari Technology Preview 258 by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18488
* [web] load jQuery from the local test server in mouse_interaction.html by @iampopovich in https://github.com/SeleniumHQ/selenium/pull/18444
* [grid] Stop the session when DELETE /session fails on the Node by @diemol in https://github.com/SeleniumHQ/selenium/pull/18489
* [py] Remove CREATE_NEW_CONSOLE from STARTUPINFO.dwFlags in Service._start_process by @chanyang721 in https://github.com/SeleniumHQ/selenium/pull/18461
* [py] tolerate comments in existing user.js and let set_preference win by @iampopovich in https://github.com/SeleniumHQ/selenium/pull/18490
* [py] Lint and type-check generated BiDi modules by @jagritvats in https://github.com/SeleniumHQ/selenium/pull/18468
* [grid] require BiDi for new sessions that request webSocketUrl by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18450
* [build] Fix Windows ruff binary path in multitool lockfile by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18495
* [py] Only close owned log_output file descriptors and initialize process in Service by @chanyang721 in https://github.com/SeleniumHQ/selenium/pull/18460
* [js] Open the BiDi connection when the session is created by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18493
* [js] Reject commands on every driver for a session after quit() by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18498
* [js] Throw typed errors from the accessibility snapshotter by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18499
* [py] Accept creationflags in Service popen_kw without mutating caller dict by @chanyang721 in https://github.com/SeleniumHQ/selenium/pull/18459
* [java] Close HTTP request timeout scheduler by @mkurz in https://github.com/SeleniumHQ/selenium/pull/18422
* [common] Add relative locators test page by @jaduichirag in https://github.com/SeleniumHQ/selenium/pull/18458
* [rb] implement improved bidi request and response functionality by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18442
* [js] Add client config to configure HTTP and websocket timeouts by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18500
* [js] add a shared BiDi atom for the WebDriver JSON clone by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18477
* [docs] ADR guidance: keep records durable and PR bodies to what expires on acceptance by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18303
* Add missing punctuation to Javadoc comments by @davidcostanzo in https://github.com/SeleniumHQ/selenium/pull/18321
* [java][bidi] Check list elements against their declared types by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18503

## New Contributors
* @jaduichirag made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18467
* @N4bih4 made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18470
* @wangentong50-cmyk made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18485
* @shreyanshj10 made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18476
* @chanyang721 made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18461
* @jagritvats made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18468
* @davidcostanzo made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18321

**Full Changelog**: https://github.com/SeleniumHQ/selenium/compare/selenium-4.55.0...nightly

## selenium-4.55.0 · 2026-12-10
## Detailed Changelogs by Component

<img src="https://www.selenium.dev/images/programming/java.svg" width="20" height="20"> **[Java](https://github.com/SeleniumHQ/selenium/blob/trunk/java/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/python.svg" width="20" height="20"> **[Python](https://github.com/SeleniumHQ/selenium/blob/trunk/py/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/dotnet.svg" width="20" height="20"> **[DotNet](https://github.com/SeleniumHQ/selenium/blob/trunk/dotnet/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/ruby.svg" width="20" height="20"> **[Ruby](https://github.com/SeleniumHQ/selenium/blob/trunk/rb/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/javascript.svg" width="20" height="20"> **[JavaScript](https://github.com/SeleniumHQ/selenium/blob/trunk/javascript/selenium-webdriver/CHANGES.md)**
<br>


<!-- Release notes generated using configuration in .github/release.yml at selenium-4.55.0 -->

## What's Changed
* [rb] track the current window in the BiDi bridge so navigation skips the window handle round trip by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18374
* [rb] generate memoized BiDi domain accessors and include them in the bridge by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18376
* [rb] move the BiDi command overrides out of BiDiBridge into a BiDiCommands module by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18379
* [js][bidi] Throw WebDriverError from generated BiDi modules by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18360
* [java] Keep every trailing double quote in Quotes.escape by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18367
* [grid] Stop setting Job activeDeadlineSeconds by @Abdelrhman-Ellithy in https://github.com/SeleniumHQ/selenium/pull/18369
* [rb] deprecate reaching the BiDi implementation from the driver and Network by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18387
* [build] accept the -1 response status Chrome sends on network.authRequired by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18390
* [rb] track the BiDi browsing context tree for the session by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18388
* [py] add local BiDi event listeners to the low-level modules by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18300
* [rb] raise BiDi handler errors at the next command and serialize WebSocket writes by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18389
* [java] Add BiDi web extension support by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18327
* [java] Stop disabling extensions in Edge tests by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18398
* [rb] enable BiDi from the new session response so alwaysMatch and firstMatch requests get it by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18407
* [rb] send New Session capabilities as firstMatch only, merging alwaysMatch and top-level keys into every entry by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18408
* [java] keep the one second session timeout to the NodeTest test that needs it by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18400
* [js] give the new window test as long to see the window as the other waits by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18403
* [py] stop the pause action tests failing when a slow machine takes over three seconds by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18402
* [java] treat a websocket the peer already closed as closed instead of failing the close by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18401
* [build] accept the empty session.subscribe result Safari sends so subscribing stops failing Safari BiDi sessions by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18410
* [build] Check formatting in each binding's lint job and build API docs nightly by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18383
* [py] remove unused Google search example from tests by @iampopovich in https://github.com/SeleniumHQ/selenium/pull/18411
* [bidi] Add tuple types for map entries to the schema by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18362
* [js] Reject BiDi map entries that are not a [key, value] pair by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18418
* [java] Reject BiDi map entries that are not a [key, value] pair by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18420
* [py][bidi]: add BiDi tests for userAgentClientHints by @aayushisabharwal in https://github.com/SeleniumHQ/selenium/pull/18063
* [py] map W3C "unknown method" error to UnknownMethodException by @iampopovich in https://github.com/SeleniumHQ/selenium/pull/18414
* [java][bidi] Throw typed exceptions for BiDi error responses by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18424
* [py] Preserve an explicitly empty env mapping in Service by @adityajai119 in https://github.com/SeleniumHQ/selenium/pull/18419
* Respect contributor privacy opt-out in AUTHORS by @manuelsblanco in https://github.com/SeleniumHQ/selenium/pull/18415
* [rust] Find the cached Grid jar in the offline fallback by @fuleinist in https://github.com/SeleniumHQ/selenium/pull/18392
* [docs] ADR: Supersede 17685 so unscoped network handlers apply to every window by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18279
* [java] Open remote_driver packages to the api module (fixes #18324) by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18370
* [py] Test BiDi screenshot size limits by @AyaanshC in https://github.com/SeleniumHQ/selenium/pull/18395
* [rb] Freeze collections inside inbound BiDi payloads by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18436
* [rb] handle network authentication challenges by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18409
* [rb] make HTTP commands thread safe by only allowing one HTTP command at a time by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18441
* [rb] fail session creation when BiDi was requested but no webSocketUrl was returned by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18452
* [js] Run Edge tests on Grid by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18417
* [rb] work around ChromeDriver hanging on navigations a BiDi network handler intercepts by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18446
* [py] Cleanup service resources after shutdown command by @cgoldberg in https://github.com/SeleniumHQ/selenium/pull/18454
* [py] Make collections in inbound BiDi payloads immutable by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18437
* [rb] keep the BiDi connection open when a frame is nested too deeply by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18462
* [rb] Send the Selenium user agent on driver status and shutdown requests by @bblimke in https://github.com/SeleniumHQ/selenium/pull/18448
* [java] restore Selenium-Version in the selenium-api manifest without stamping it by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18465
* [rb] rescue JRuby's Java stack overflow when a BiDi payload is nested too deeply by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18472

## New Contributors
* @Abdelrhman-Ellithy made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18369
* @adityajai119 made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18419
* @fuleinist made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18392
* @AyaanshC made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18395
* @bblimke made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18448

**Full Changelog**: https://github.com/SeleniumHQ/selenium/compare/selenium-4.54.0...selenium-4.55.0

## selenium-4.54.0 · 2026-11-23
## Detailed Changelogs by Component

<img src="https://www.selenium.dev/images/programming/java.svg" width="20" height="20"> **[Java](https://github.com/SeleniumHQ/selenium/blob/trunk/java/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/python.svg" width="20" height="20"> **[Python](https://github.com/SeleniumHQ/selenium/blob/trunk/py/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/dotnet.svg" width="20" height="20"> **[DotNet](https://github.com/SeleniumHQ/selenium/blob/trunk/dotnet/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/ruby.svg" width="20" height="20"> **[Ruby](https://github.com/SeleniumHQ/selenium/blob/trunk/rb/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/javascript.svg" width="20" height="20"> **[JavaScript](https://github.com/SeleniumHQ/selenium/blob/trunk/javascript/selenium-webdriver/CHANGES.md)**
<br>


<!-- Release notes generated using configuration in .github/release.yml at selenium-4.54.0 -->

## What's Changed
* [dotnet] [bidi] Add missing userContexts in Subscribe command by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18330
* [build] extend the EngFlow cache for GHA to all bindings by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18331
* [build] extend the EngFlow cache for GHA to Rust by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18332
* [rb] stop the driver service when starting a session fails with any error by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18333
* [js][bidi] Keep received node attributes in the generated BiDi modules by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18336
* [js][bidi] Type vendor-declared BiDi fields instead of making extended types extensible by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18335
* [build] simplify CI target selection now that every GHA job uses the EngFlow cache by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18334
* [rust] Write se-metadata.json atomically by @UweKubosch in https://github.com/SeleniumHQ/selenium/pull/18200
* [build] GitHub tests build Manager from source to use EngFlow cache where necessary by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18339
* [java] quit Safari driver like geckodriver without waiting an additional 10 seconds by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18340
* [js][bidi] Type vendor fields on extensible session capabilities by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18337
* [build] patch rules_ruby so Windows jobs can leverage remote cache by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18344
* [grid] Don't fail node status when a session stops mid-read by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18318
* [js] Honor the --headless bazel flag in Chrome, Edge and Firefox tests by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18350
* [build] stop passing the runner PATH to Windows tests so their cache keys survive image updates by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18349
* [build] ensure Selenium Manager browser versions match pinned browser versions in our tests by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18352
* [dotnet][py][js] Let Firefox choose the BiDi websocket port by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18351
* [build] streamline GitHub cache to support Linux ARM by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18354
* [dotnet][java][py][rb] add --diagnose to safaridriver when SE_DEBUG is set by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18356
* [java][js][py][rb] Start test Grids with only the browser under test by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18355
* [rb] fail fast when a driver process exits during startup and stop it when startup fails by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18357
* [js] Add internal tag to generated BiDi modules by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18359
* [java] Log remaining diagnostics at a fixed FINE level by @MohabMohie in https://github.com/SeleniumHQ/selenium/pull/18295
* [rb] Run back/forward navigation on Safari Technology Preview with BiDi by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18361
* [java] Remove deprecated Debug.getDebugLogLevel() by @MohabMohie in https://github.com/SeleniumHQ/selenium/pull/18363
* [rb] send driver output to the logger again when it is at debug by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18358
* [rb] add local BiDi event listeners to the low-level modules by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18365
* [rb] add env to Selenium::Server so the test Grid gets the real HOME for Safari diagnose logs by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18366
* [dotnet] Escape frame ids that are not valid CSS identifiers by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18315
* [py] Skip the shutdown request when stopping geckodriver by @b84330808 in https://github.com/SeleniumHQ/selenium/pull/18316
* [rb] mark Remote::Bridge and Remote::BiDiBridge as @api private by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18368
* [rb] update test harness driver management methods to reduce unnecessary restarts by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18371

## New Contributors
* @UweKubosch made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18200
* @b84330808 made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18316

**Full Changelog**: https://github.com/SeleniumHQ/selenium/compare/selenium-4.53.0...selenium-4.54.0

## selenium-4.53.0 · 2026-11-17
## Detailed Changelogs by Component

<img src="https://www.selenium.dev/images/programming/java.svg" width="20" height="20"> **[Java](https://github.com/SeleniumHQ/selenium/blob/trunk/java/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/python.svg" width="20" height="20"> **[Python](https://github.com/SeleniumHQ/selenium/blob/trunk/py/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/dotnet.svg" width="20" height="20"> **[DotNet](https://github.com/SeleniumHQ/selenium/blob/trunk/dotnet/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/ruby.svg" width="20" height="20"> **[Ruby](https://github.com/SeleniumHQ/selenium/blob/trunk/rb/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/javascript.svg" width="20" height="20"> **[JavaScript](https://github.com/SeleniumHQ/selenium/blob/trunk/javascript/selenium-webdriver/CHANGES.md)**
<br>


<!-- Release notes generated using configuration in .github/release.yml at selenium-4.53.0 -->

## What's Changed
* [rb] download the Server jar with Selenium Manager instead of the GitHub API by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18245
* [java] Escape quotes and backslashes in name locators sent to the driver by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18151
* [dotnet] [test] Unify assembly names for testing by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18261
* [rb] Allocate websocket command ids atomically by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18262
* [py] Add WebDriver cookie type annotations by @adamtheturtle in https://github.com/SeleniumHQ/selenium/pull/17537
* [py] Deprecate driver.webextension by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18265
* [py] Return a protocol-neutral driver.script by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18264
* [build] run the Redis-backed Grid suites from the Java smoke matrix instead of a separate workflow by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18267
* fix(#18263): keep Selenium Manager stderr empty in --output json by @macoladik in https://github.com/SeleniumHQ/selenium/pull/18268
* [js] hold BiDi numbers to their declared ranges by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18272
* [build] Add weekly CI check for Plausible pageview usage by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/17900
* [java] hold generated BiDi numbers to their declared ranges by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18266
* [build] use the EngFlow cache for the Java GHA smoke test job by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18276
* [py] Support relative locators from WebElement and ShadowRoot by @gjreddy in https://github.com/SeleniumHQ/selenium/pull/18241
* [js][py][rb][java][dotnet] add the accessibility snapshot atom and the binding methods by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18232
* [grid] Spread new sessions across Nodes again by @diemol in https://github.com/SeleniumHQ/selenium/pull/18281
* [js] Add @selenium/mcp, an MCP server for coding agents (v0) by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18280
* [js] MCP v1: drag, file upload, resize, network requests, evaluate by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18284
* [rust] Fix Firefox and Electron download URLs on Windows arm64 by @dennisameling in https://github.com/SeleniumHQ/selenium/pull/18285
* [java] Escape frame ids that are not valid CSS identifiers by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18274
* [py][rb][js] Fix tests failing in the nightly CI run by @diemol in https://github.com/SeleniumHQ/selenium/pull/18289
* [js] Move selenium-mcp to the SeleniumHQ/mcp repo by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18290
* [java] Log remote-client diagnostics at a fixed FINE level by @MohabMohie in https://github.com/SeleniumHQ/selenium/pull/18254
* [rb] Allow to set environment variables when staring a browser by @y-yagi in https://github.com/SeleniumHQ/selenium/pull/17395
* [py][rb] Fix tests failing after the browser version update by @diemol in https://github.com/SeleniumHQ/selenium/pull/18294
* [js] Publish @selenium/manager in releases by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18296
* [rust] Update Rust dependencies by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18297
* [py] narrow pytest.raises(Exception) in bidi tests by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18286
* [java] stop reading and writing Response.status internally by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18171
* [rust] Restrict Selenium Manager stats to vetted values before sending to Plausible by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/17892
* [java] Speed up JSON serialisation and parsing by @shs96c in https://github.com/SeleniumHQ/selenium/pull/17750
* [py] Fix Select escaping of trailing double quotes by @Mohsintl in https://github.com/SeleniumHQ/selenium/pull/18292
* [java] remove Response.status by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18172
* [js] Snapshot accessibility in Classic sessions too by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18308
* [py] Snapshot accessibility in Classic sessions too by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18307
* [java] publish auto-service-annotations again so -Xlint builds pass by @diemol in https://github.com/SeleniumHQ/selenium/pull/18313
* [py] Find Select options by value with XPath by @Mohsintl in https://github.com/SeleniumHQ/selenium/pull/18305
* [py] Fix accessibility snapshot tests on Safari by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18317
* [java][bidi] type vendor-declared BiDi fields instead of dropping the… by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18233
* [java][bidi] Generate listExtensions and add tests by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18322
* [rust] Update Selenium Manager dependencies by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18328
* [java][rb][dotnet] Remove the accessibility snapshot client implementations by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18291

## New Contributors
* @macoladik made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18268
* @Mohsintl made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18292

**Full Changelog**: https://github.com/SeleniumHQ/selenium/compare/selenium-4.52.0...selenium-4.53.0

## selenium-4.52.0 · 2026-10-29
## Detailed Changelogs by Component

<img src="https://www.selenium.dev/images/programming/java.svg" width="20" height="20"> **[Java](https://github.com/SeleniumHQ/selenium/blob/trunk/java/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/python.svg" width="20" height="20"> **[Python](https://github.com/SeleniumHQ/selenium/blob/trunk/py/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/dotnet.svg" width="20" height="20"> **[DotNet](https://github.com/SeleniumHQ/selenium/blob/trunk/dotnet/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/ruby.svg" width="20" height="20"> **[Ruby](https://github.com/SeleniumHQ/selenium/blob/trunk/rb/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/javascript.svg" width="20" height="20"> **[JavaScript](https://github.com/SeleniumHQ/selenium/blob/trunk/javascript/selenium-webdriver/CHANGES.md)**
<br>


<!-- Release notes generated using configuration in .github/release.yml at selenium-4.52.0 -->

## What's Changed
* [py] use local self-signed certificate for tests by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18148
* [build] scope RBE internet access to the tests that exercise Selenium Manager by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18147
* [rb] Do not pass a bare --proxy to Selenium Manager by @Mochxd in https://github.com/SeleniumHQ/selenium/pull/18150
* [rb] deprecate current behavior of ignoring Grid certificates on HTTPS connections by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18153
* [py] Install web extensions from the driver by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/17970
* [bazel] Use MRI on RBE (rebased #17622) by @aguspe in https://github.com/SeleniumHQ/selenium/pull/18123
* [build] drop RBE flags that Bazel 9 no longer honours and the misdirected cc autodetect override by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18156
* [rb] support serving test pages over HTTPS for certificate and cookie tests by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18152
* [rust] stop resolving a Java runtime on --grid so the jar lookup no longer depends on a JRE download by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18157
* [build] automatically generate Qodo reviews from PRs by committers by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18159
* [java] put third-party jars under lib/ in dist zips again by matching prefixes on canonical labels by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18165
* [build] bump rules_jvm_external to 7.2 so repinning skips artifacts without a sources jar by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18167
* [java] tag os-sensitive browser tests per file and run them on Windows and macOS by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18163
* [java] add test to ensure shipped bytecode supports Java 11 by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18166
* [rb] generate version.rb from the root version.bzl so tests do not read the version by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18164
* [build] remove unused and redundant Maven artifacts and a stale Renovate rule by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18170
* [java] add a se-manager DriverFinder test that runs unpinned through Selenium Manager by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18169
* chore: bump to bazel 9.3.0 by @shs96c in https://github.com/SeleniumHQ/selenium/pull/18173
* chore: enable cdc in the bazel builds by @shs96c in https://github.com/SeleniumHQ/selenium/pull/18178
* chore: update all bazel deps by @shs96c in https://github.com/SeleniumHQ/selenium/pull/18174
* [py] Adopt all Ruff FURB rules by @goldpanth3r in https://github.com/SeleniumHQ/selenium/pull/18168
* [py] Adopt ruff PYI041 and G201 from the new default rule set by @dmitgush in https://github.com/SeleniumHQ/selenium/pull/18154
* [py] cleanup for ruff rule sim102 . part of the tranche 3 stage by @iampopovich in https://github.com/SeleniumHQ/selenium/pull/18034
* [java] Add BiDi generator tests by @pujagani in https://github.com/SeleniumHQ/selenium/pull/18162
* [rb] fix atoms outside Bazel and add local_dev for using a local checkout by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18183
* [build] run unit tests in parallel while keeping browser tests serial by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18191
* [rb] type vendor-declared BiDi fields instead of making extended types extensible by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18190
* [build] carry CDDL numeric bounds into the BiDi schema by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18194
* [rb] check each BiDi list element against its declared type by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18196
* [build] update open bot PRs in place through a shared workflow so fixes pushed to them survive the next run by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18197
* [rb] hold BiDi numbers to their declared ranges by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18198
* [rust] Update Selenium Manager dependencies by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18202
* [rust] Remove fs2 crate and use standard mechanism for file lock by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18203
* [rust] Use sevenz_rust2 create instead of sevenz_rust (unmaintained) by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18204
* [java] Make selenium.debug/webdriver.verbose configure the real logger (Mechanism Only) by @MohabMohie in https://github.com/SeleniumHQ/selenium/pull/17841
* [rb] declare development dependencies in the Gemfile instead of the gemspec by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18207
* [rb] wait for exactly the finished downloads in the remote driver spec by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18188
* [js] only track the page request in the BiDi 'can request cookies' test by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18186
* [java] use reserved hostnames in tests instead of public domains by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18134
* [grid] Throw ConfigException for a null stereotype in node configs by @yashp676 in https://github.com/SeleniumHQ/selenium/pull/18185
* [py] ignore NoSuchWindowException while waiting for the title after a link click by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18187
* [java] stop delivering BiDi events to a listener once it is cleared by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18189
* [js] fix locator edge cases in find_elements atom (#18177) by @sagarithm in https://github.com/SeleniumHQ/selenium/pull/18179
* [rust] return the cached artifact once the lock is held instead of re-downloading by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18206
* [build] delete a PR's head branch when the PR is closed without merging by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18199
* [build] patch rules_jvm to fix the 5s hostname lookup deadlock in JUnit 5 tests by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18210
* [java] stop shipping annotation-only jars as POM dependencies by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18212
* [js] port the atoms Appium uses from Closure to TypeScript by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18175
* [py] bound Service.start() by time so Windows fails fast by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18213
* [build] bump certifi and webpki trust roots for eMudhra CA distrust by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18218
* [dotnet] [test] Intoduce unit level testing by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18219
* [rust] Validate TLS certificates in Selenium Manager HTTP client by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18220
* [js] move the JavaScript version to version.bzl and keep it and the changelog out of test inputs by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18221
* [dotnet] [test] Configurable driver configurations by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18226
* [dotnet] [test] Unify configuration reader via env vars and nunit params by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18227
* [py] hold generated BiDi numbers to their declared ranges by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18230
* [js] Ignore hidden links in TypeScript link text locators by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18229
* [rust] Add opt-in insecure mode to Selenium Manager by @bonigarcia in https://github.com/SeleniumHQ/selenium/pull/18222
* [dotnet] [test] Remove unused Logging option from test config by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18234
* [dotnet] [test] Stabilize DevToolsTabsTests fixture by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18235
* [py] Prevent TypeError and KeyError in ErrorHandler when value is None or missing by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18239
* [py] Align _cookie_matches domain and path matching with RFC 6265 by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18238
* [py] generate the Python version from version.bzl so tests do not read it by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18158
* [rb] raise on unverified Grid certificates instead of falling back to VERIFY_NONE by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18223
* [rust] Create Selenium Manager HTTP client on first use and explain TLS certificate errors by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18224
* [js] require Node releases that block the compromised eMudhra keys by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18249
* [py] Add explicit stacklevel=2 to remaining warnings.warn calls by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18244
* [py] Bump minimum version of certifi so upgrades don't keep revoked certs by @cgoldberg in https://github.com/SeleniumHQ/selenium/pull/18250
* [py] Use ssl_proxy descriptor when initializing Proxy from raw dict by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18237
* [py][rb][bidi] Eliminate sleep-based polling for websocket command response by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18231
* [py] Implement __hash__ and explicit ScriptKey equality comparison by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18243
* [java] stop waiting for process output once it is silent by @gjreddy in https://github.com/SeleniumHQ/selenium/pull/18211
* [py] settle page before stubbed response test by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18251
* [py] deprecate websocket_interval now that websocket responses are not polled by @titusfortner in https://github.com/SeleniumHQ/selenium/pull/18252
* [py] Reject null list elements in BiDi serialization inbound and outbound by @saiyam-jain-dev in https://github.com/SeleniumHQ/selenium/pull/18240
* [py][js] Initial Creation of a external shippable selenium manager by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/17542
* [dotnet] [test] Move cookie tests to unit suite by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18256
* [dotnet] [test] Move proxy tests and some others to unit suite by @nvborisenko in https://github.com/SeleniumHQ/selenium/pull/18257
* [py] unit test the BiDi protocol generator by @AutomatedTester in https://github.com/SeleniumHQ/selenium/pull/18052

## New Contributors
* @goldpanth3r made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18168
* @dmitgush made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18154
* @sagarithm made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18179
* @saiyam-jain-dev made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18239
* @gjreddy made their first contribution in https://github.com/SeleniumHQ/selenium/pull/18211

**Full Changelog**: https://github.com/SeleniumHQ/selenium/compare/selenium-4.51.0...selenium-4.52.0

## selenium-4.51.0 · 2026-10-09
## Detailed Changelogs by Component

<img src="https://www.selenium.dev/images/programming/java.svg" width="20" height="20"> **[Java](https://github.com/SeleniumHQ/selenium/blob/trunk/java/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/python.svg" width="20" height="20"> **[Python](https://github.com/SeleniumHQ/selenium/blob/trunk/py/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/dotnet.svg" width="20" height="20"> **[DotNet](https://github.com/SeleniumHQ/selenium/blob/trunk/dotnet/CHANGELOG)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/programming/ruby.svg" width="20" height="20"> **[Ruby](https://github.com/SeleniumHQ/selenium/blob/trunk/rb/CHANGES)** &nbsp;&nbsp;&nbsp; | &nbsp;&nbsp;&nbsp;<img src="https://www.selenium.dev/images/p

[…truncated]