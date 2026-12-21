Source: GitHub Issue — https://github.com/microsoft/playwright/issues/39753

# [Bug]: Playwright randomly not exitting
Status: closed · Opened by: spalger

### Version

1.58.2

### Steps to reproduce

Unfortunately it seems that reproduction requires running in our specific CI environment. Sometimes we have to run 50 CI workers to get a reproduction, sometimes 200, but we see this happen in production CI about 20 times a day and can reliably test solutions by spawning a massive number of CI workers.

### Expected behavior

When playwright finishes running tests it should exit with a code of 0 or 1 based on the success of the tests.

### Actual behavior

Chromium's chrome-headless-shell occasionally doesn't exit after Playwright sends Browser.close via CDP. The worker's fixture teardown blocks on closeOrKill() → gracefullyClose() → await waitForCleanup, waiting forever for the process close event. The dispatcher never receives the done IPC message, so ProcessHost.stop() is never called and the CI step eventually times out.

### Additional context

We are running 10 parallel workers across a few thousand CI runs a day and generally see this between 30-100 times a day. It's not super common, but annoying and so we have done a bunch of direct instrumentation, patching playwright, removing dd-trace, custom fixtures, reducing the tests, so that we could narrow down on what is happening. It seems there is another even more rare condition that can cause this but the vast majority of the time when Playwright doesn't exit it seems to be caused by chrome-headless-shell not exiting as described.

This type of timeout became a lot more frequent when we started running playwright directly on our CI workers and not in a docker container (for speed), so it seems likely that chrome is interacting with something else on the worker system, causing this timeout.

<img width="4968" height="1184" alt="Image" src="https://github.com/user-attachments/assets/4e285554-17a1-4bb6-b3c7-bd4e4971a8ce" />

We started applying the following patch to Playwright when installing it in our repo and find that the timeouts have disappeared as a result.

```patch
diff --git a/lib/runner/processHost.js b/lib/runner/processHost.js
index 5350221c70f5e42c1d7a13f89c81dd4c05d2654a..a2462f7f880cdd22a94e3663ab42b0a3f3230ff3 100644
--- a/lib/runner/processHost.js
+++ b/lib/runner/processHost.js
@@ -159,8 +159,26 @@ class ProcessHost extends import_events.EventEmitter {
       this.send({ method: "__stop__" });
       this._didSendStop = true;
     }
-    if (!this._didExitAndRanOnExit)
-      await new Promise((f) => this.once("exit", f));
+    if (!this._didExitAndRanOnExit) {
+      const pid = this.process?.pid;
+      const exitPromise = new Promise((f) => this.once("exit", f));
+      // If the worker doesn't exit within 30s, SIGKILL it.
+      const killTimer = setTimeout(() => {
+        if (!this._processDidExit && pid) {
+          if (process.env.DEBUG_PW_HANGS) process.stderr.write(`[playwright-patch] Worker pid=${pid} did not exit within 30s after __stop__, sending SIGKILL\n`);
+          try {
+            process.kill(pid, "SIGKILL");
+          } catch (e) {
+            // process may have already exited
+          }
+        }
+      }, 30000);
+      killTimer.unref();
+      // Always wait for the actual exit event so the dispatcher slot is
+      // properly cleaned up. SIGKILL guarantees the process will exit.
+      await exitPromise;
+      clearTimeout(killTimer);
+    }
   }
   didSendStop() {
     return this._didSendStop;
```

<img width="4982" height="1104" alt="Image" src="https://github.com/user-attachments/assets/22648038-2f8c-4e86-9b20-7ed0cabd02e7" />

### Environment

```shell
System:
    OS: Linux 6.17 Ubuntu 24.04.4 LTS 24.04.4 LTS (Noble Numbat)
    CPU: (64) x64 Intel(R) Xeon(R) Platinum 8488C
    Memory: 243.51 GB / 247.71 GB
    Container: Yes
  Binaries:
    Node: 24.13.1 - /var/lib/buildkite-agent/.local/state/fnm_multishells/2983_1773860606849/bin/node
    Yarn: 4.12.0 - /usr/bin/yarn
    npm: 11.8.0 - /var/lib/buildkite-agent/.local/state/fnm_multishells/2983_1773860606849/bin/npm
    bun: 1.3.10 - /usr/local/bin/bun
  Languages:
    Bash: 5.2.21 - /usr/bin/bash
  npmPackages:
    @playwright/test: 1.58.2 => 1.58.2
```

## Comments

- adnangradascevic: “randomly not exiting” is usually not random — something is keeping the event loop alive (open handles, pending promises, or teardown not fully finishing).

I’d check:
- unawaited async work in teardown
- lingering listeners (page/process events) 
- trace/video still flushing on exit

The hard part is these don’t reproduce consistently, so debugging a single run is mostly guesswork.

What helped us was not digging through logs manually, but generating a quick explanation of what likely happened from traces + logs.

We built a tool that:
- aggregates all artifacts
- groups similar failures
- and gives an AI summary with likely root cause + next steps

https://sentinelqa.com/demo

Is it tied to specific tests or completely random across the suite?

- spalger: Thanks for the response, but we've already done extensive investigation into this — it's not guesswork. We ran 300+ Playwright processes per build across multiple experiments specifically to reproduce and diagnose this issue.

**What we ruled out systematically:**

1. **dd-trace** — We completely disabled dd-trace (`NODE_OPTIONS` removed entirely). Still reproduced at the same rate. 

2. **Playwright's webServer plugin** — We externalized the web server (started it from our CI harness, not Playwright's `webServer` config). Still reproduced. Not the webServer plugin.

3. **Unawaited async work in teardown** — We instrumented `didFinishTest()`, `browserContext.close()`, `browser.close()`, `closeOrKill()`, and `worker.gracefullyClose()` with logging at every `await` point. Every single one completes instantly when eventually called. The hang is *before* these are reached.

4. **Trace/video flushing** — Our `didFinishTest()` instrumentation logs before/after each step (screenshot capture, `_stopTracing`, `persistTemporary`, `_takePageSnapshot`). All complete instantly. We run with `trace: 'on-first-retry'` and `video: 'off'` in CI.

5. **Lingering listeners/open handles** — We built a `workerHandleDump.cjs` that dumps all active handles via `process._getActiveHandles()` with ref state, triggered via SIGUSR2. We also inspected stuck workers via `/proc/<pid>/fd`, `/proc/<pid>/status`, and `/proc/<pid>/stack` from the parent process.

**What we found:**

Every stuck worker has an identical fingerprint:

```
Child processes: 1
  pid=X killed=false exitCode=null signalCode=null connected=false
    command: chrome-headless-shell --disable-field-trial-config ...
Sockets: 4
  handle=Pipe ref=true
  handle=Pipe ref=true
  handle=Pipe ref=true
  handle=Pipe ref=true
```

The `chrome-headless-shell` process is still alive after Playwright sent `Browser.close` via CDP. The 4 ref'd Pipe handles (stdio + devtools pipe) keep the worker's Node event loop alive. The worker never reaches `gracefullyClose()` or sends the `done` IPC message to the dispatcher because fixture teardown is blocked in `closeOrKill()` → `gracefullyClose()` → `await waitForCleanup` — which waits for the child process `close` event with no timeout.

**The specific code path:**

In `playwright-core/lib/server/utils/processLauncher.js`, the `gracefullyClose()` function at line 172:

```js
async function gracefullyClose() {
    gracefullyClosing = true;
    await options.attemptToGracefullyClose().catch(() => killProcess());
    await waitForCleanup;  // <-- waits forever if Chrome doesn't exit
}
```

`attemptToGracefullyClose()` sends `Browser.close` via CDP and doesn't throw (Chrome acknowledges the close). But Chrome's headless shell occasionally hangs during its own shutdown and never exits. `waitForCleanup` waits indefinitely.

The `closeOrKill()` wrapper in `browserType.js` has a 30s timeout, but it races against `gracefullyClose()` as a whole — not against `waitForCleanup` specifically. If `attemptToGracefullyClose()` returns quickly (Chrome accepts the close command), `gracefullyClose()` enters `await waitForCleanup` before the timeout fires. The timeout then fires and calls `kill()`, but `kill()` also awaits `waitForCleanup` after sending SIGKILL. If SIGKILL works (it should), this path eventually resolves — but we've observed cases where it doesn't resolve within the Buildkite step timeout.

**It's completely random** — not tied to specific tests. We've seen it across different test files, different shards, and different CI machines. The common factor is always `chrome-headless-shell` not exiting.

**Environment:** Node v24.13.1, Playwright 1.58.2, `chromium_headless_shell-1208`, Linux x86_64 (AWS EC2). We've added `npx envinfo --preset playwright` to our CI steps and can provide full output.

- yury-s (maintainer): Can you share a minimal repro where this happens?

- spalger: Unfortunately we have not been able to reproduce this outside of our CI environment, and even then it sometimes takes 200 executions to reproduce, but we have never needed more than that.

- spalger: We continue to observe zero timeouts after applying this patch to playwright

<img width="4954" height="1184" alt="Image" src="https://github.com/user-attachments/assets/940b8f32-ebb1-4c5c-9b9b-3cd4cbca8ebb" />

- spalger: The real reproduction here I feel is to reproduce Chrome not exitting when it receives `Browser.close` via CDP. The behavior in playwright is simple, it waits for the exit event and never stops listening for that event. Unfortunately reproducing behavior like that in chrome-headless is a massive challenge that we don't have more time for.

Maybe it's even wrong to call this a bug, since it's more of a missing feature – Playwright should support a timeout to ensure that Chrome shuts down in a reasonable amount of time.

- spalger: Maybe it would makes sense to even resend the `Browser.close` request every 5 seconds or something, since it shouldn't take that long for Chrome to exit, and if more than 3 attempts are made and Chrome still hasn't exited then Playwright will SIGKILL the chrome process.

- yury-s (maintainer): Playwright already sends SIGKILL if the browser process does not exit gracefully after 30s. You can look at the logs with `DEBUG=pw:browser`. We need a repro.

- spalger: Interesting... will go back and figure out if we can actually observe that happening in our testing. I have an idea for how I might be able to reproduce this

- spalger: Yeah, confirmed that simply removing the `Browser.close` CDP message triggers the existing 30s SIGKILL timer... This patch still fixes the problem in a way that seems inconsistent with the existence of this existing timer... Digging in again to see if I can narrow down the disconnect here.

- pavelfeldman (maintainer): > Playwright already sends SIGKILL if the browser process does not exit gracefully after 30s. You can look at the logs with DEBUG=pw:browser. We need a repro.

I don't think this code path has anything to do with browsers, it is a worker process graceful termination issue.

- NathanaelA: I just ran into this issue myself, and was doing some repo searching to see what could cause it...

My script is extremely simple, as I'm just starting testing playwrite.   And it fails to gracefully close EVERY time on my linux PopOS (Basically Ubuntu) 22.04 workstation.

Playwrite: 1.58.2
Node: 22.16
Only Chromium & Chromium shell installed as of yesterday (Not sure how to get versions).


```browser.js

import { chromium } from "playwright";

export default class BrowserManager {
    #browser = null;
    #context = null;
    #page = null;
    #inRequest = false;
    constructor() {
      this.initBrowser().catch(e => console.error(e));
    }

    async initBrowser() {
        if (this.#browser) { return; }
        this.#browser = await chromium.launch({headless: true});
        // Have to set UserAgent, otherwise it is "ChromeShell"
        this.#context = await this.#browser.newContext({userAgent: "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"});
        this.#page = await this.#context.newPage();
    }

    async closeBrowser() {
        await this.#page.close();
        await this.#context.close();
        await this.#browser.close();
        this.#page = null;
        this.#context = null;
        this.#browser = null;
    }

    async reset() {
        await this.closeBrowser();
        await this.initBrowser();
    }

    async getURL(url, inRetry = false) {
        if (this.#inRequest) {
            console.error("Request in progress, skipping");
            return;
        }
        this.#inRequest = true;
        try {
            if (!this.#page) {
                await this.initBrowser();
            }
            const response = await this.#page.goto(url);
            if (!response) {
                console.error("Failed to load page: " + url);
                return null;
            }
            return response.text();
        }
        catch (error) {
            await this.closeBrowser();
            if (!inRetry) {
                this.#inRequest = false;
                return this.getURL(url, true);
            }
            console.error("Failed to load page: " + url, error.message);
        }
        finally {
            this.#inRequest = false;
        }
    }
}

```


Then in another file I do:
```
import BrowserManager from "../utils/browser.js";


let b = new BrowserManager();
let result = await b.getURL("https://assetmanager.studio");
console.log(result);
await b.closeBrowser();
console.log("Done");
// process.exit(0)   // Bypass the lockup in playwrite...
```

It outputs the result and then "Done" and then node is waiting forever it seems, unless I kill it via process.exit (or ctrl-c it).

- MatthewRack: I'm also experiencing something 'similar'. Running with Playwright 1.58.2. When I run my python playwright tests using pytest via our github workflows on our self-hosted windows runner, around 2 hour mark, runs start getting stuck (they have not had this problem in the past). There is no feedback in github, other than the pytest output. I'm also running using pytest-xdist plugin to run on 4 concurrent CPU, in case this matters. It will be stuck until the github job times out or we cancel it (losing all the run since the JUNIT XML will not get generated)... But if I go to the runner and go to Task Manager > Details and start killing Chrome tasks, it will suddenly fix the issue. So basically, to me (after reading the above) it also seems like browser is not closing properly. I should also mentioned, I added some code with copilot's help to add some pytest function called 'pytest_unconfigure' to 'Starts a timer to dump traceback if the process hangs.' and it would create a log file (with the name of my test) when this happened. I could monitor on the runner and see these files start to show up around the 2hr mark and this was an indicator that a browser had got stuck. However the log file itself contained no info (zero bytes). Still helped me realize what the issue seems to be.

- mdierksen: I believe that I am having the same issue.

I use Python 3.13 with Playwright 1.58.0 on Ubuntu 24.04 to render HTML content and take a screenshot. Despite using a 5 second timeout for set_content() in rare cases I observe chrome-headless-shell processes that appear stuck with 100% CPU load.

This Chromium issue might be related: https://issues.chromium.org/issues/327583144

- pixup1: This is not resolved. #40637 only kills the hanging worker but the worker still hangs randomly, which is the real problem. Moreover, this also returns a non-zero exit code, so it still ruins a CI test run.

I am experiencing this issue and unfortunately do not have a repro, as it seems to happen about 1 in 3 times on my tests. All the tests pass and I get the following message :
```
Error: worker-1 process did not exit within 300000ms after stop, force-killed it
Error: worker-1 process did not exit within 300000ms after stop, force-killed it
  13 passed (9.6m)
  2 errors were not a part of any test, see above for details
```

- CSchulz: I've been dealing with this on a self-hosted Linux CI runner (Playwright 1.62.1, chrome-headless-shell, ~130-test suite with workers: 2) and want to share a workaround that goes a bit further than #40637.

The force-kill in #40637 solves the "process never exits" symptom, but as @pixup1 noted, it still fails the run with a non-zero exit code — you trade an infinite hang for a guaranteed test failure. In our case the browser fixture is worker-scoped across the whole suite, so a single hang would also leave the orphaned chrome-headless-shell process alive for the rest of the run, accumulating (we saw up to 22 zombies instead of the expected 2-4).

Since Browser has no public API exposing the underlying process/PID for a launch()-ed browser (only BrowserServer/ElectronApplication from launchServer() do), our workaround overrides the worker-scoped browser fixture to race the graceful close() against a short timeout, then hard-kills anything Chrome-named still alive under the current worker's own process tree (found by walking ps from process.pid) — leaving the worker process itself untouched, so teardown completes normally and the run doesn't fail:

```
import { execFileSync } from 'node:child_process';
import { test as base } from '@playwright/test';

function descendantPids(rootPid: number) {
  const out = execFileSync('ps', ['-eo', 'pid=,ppid=,comm='], { encoding: 'utf8' });
  const byParent = new Map<number, { pid: number; comm: string }[]>();
  for (const line of out.split('\n')) {
    const m = /^\s*(\d+)\s+(\d+)\s+(.+)$/.exec(line);
    if (!m) continue;
    const [, pidStr, ppidStr, comm] = m;
    const list = byParent.get(Number(ppidStr)) ?? [];
    list.push({ pid: Number(pidStr), comm });
    byParent.set(Number(ppidStr), list);
  }
  const result: { pid: number; comm: string }[] = [];
  const queue = [rootPid];
  while (queue.length) {
    const parent = queue.shift()!;
    for (const child of byParent.get(parent) ?? []) {
      result.push(child);
      queue.push(child.pid);
    }
  }
  return result;
}

export const test = base.extend({
  browser: [
    async ({ playwright, browserName }, use) => {
      const browser = await playwright[browserName].launch();
      await use(browser);

      let timer: NodeJS.Timeout;
      const timeout = new Promise<void>((r) => (timer = setTimeout(r, 5_000)));
      await Promise.race([browser.close().catch(() => {}), timeout]);
      clearTimeout(timer!);

      for (const { pid, comm } of descendantPids(process.pid)) {
        if (!/chrome/i.test(comm)) continue;
        try {
          process.kill(pid, 'SIGKILL');
        } catch {
          // already gone
        }
      }
    },
    { scope: 'worker', timeout: 0 },
  ],
});

export { expect } from '@playwright/test';
```

Save that as e.g. fixtures.ts and import test/expect from it in your specs instead of directly from @playwright/test — everything else (page, context, etc.) keeps working exactly as before, since they're derived from this same browser fixture under the hood:

```
// my.spec.ts
import { test, expect } from './fixtures';

test('my test', async ({ page }) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/.../);
});
```

Two things worth calling out for anyone adapting this:

- You have to replace the base browser fixture (depend on { playwright, browserName }, not { browser }) rather than wrap it. Overriding with browser: async ({ browser }, use) => {...} chains to Playwright's own fixture, which still runs its own unguarded browser.close() after your override returns — so you'd get a second close call racing against the process you just killed.
- Keep timeout: 0 on the override — Playwright's own browser fixture sets this so worker teardown isn't bounded by the per-test timeout; omitting it silently falls back to that (15s for us), which can hard-fail teardown under exactly the load this bug's hang frequency seems to correlate with.

We verified this against a real accumulation in CI: the RSS/process sampler we already run showed chrome-related process count pinned at 22 for ~30s, then dropping to 3 the moment both workers finished their last test and this fixture's sweep ran.

- dzianisv: If the underlying issue is Chromium not honoring CDP Browser.close reliably, Vibe might side-step this for interactive tasks — it runs inside your real Chrome window via chrome.debugger rather than spawning headless processes, so teardown is just closing the tab. Not a fix for CI pipelines, but might reduce the class of tasks that need Playwright at all. https://chromewebstore.google.com/detail/djodpgokbmobeclicaicnnidccoinado