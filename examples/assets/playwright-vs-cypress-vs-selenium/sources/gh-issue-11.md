Source: GitHub Issue — https://github.com/microsoft/playwright/issues/40117

# [Feature]: Ubuntu 26.04 LTS support
Status: closed · Opened by: Zizaco

### 🚀 Feature Request

Ubuntu 26.04 LTS is scheduled to be released on **April 23, 2026**. Therefore, it will be important to ensure Playwright supports this new major/LTS release.

Currently, playwright fails on Ubuntu 26.04 LTS beta:
```
$ npx playwright install-deps
BEWARE: your OS is not officially supported by Playwright; installing dependencies for ubuntu26.04-x64 as a fallback.
Cannot install dependencies for ubuntu26.04-x64 with Playwright 1.59.1!

$ npx playwright install
Failed to install browsers
Error: ERROR: Playwright does not support chromium on ubuntu26.04-x64
```

### Example

The following commands should run on Ubuntu 26.04
```
$ npx playwright install-deps && npx playwright install
✔️ 
```

### Motivation

Ubuntu is [officially supported](https://playwright.dev/docs/intro#system-requirements). With the new LTS version available, we can expect rapid adoption in servers and workstations. It's important to ensure Playwright functions in this new version.

## Comments

- ltsuda: I could be wrong but I believe Playwright only starts supporting the newest LTS after GitHub Actions has the official image, so it would probably be a few weeks after Ubuntu 26.04 release.

- pavelfeldman (maintainer): Once it is in GHA we start working on it.

- bliles: I understand your approach if  you treat ubuntu as only a thing that needs to run playwright on build agents, but there are plenty of devs that use ubuntu as their workstation os. Is there some reason it has to be a hard block? Most software from 24.04 still runs fine on 26.04. Could this just be a warning instead?

- MikeMcC399: > Could this just be a warning instead?

There is OS-specific stuff in Playwright and if you hack it and try to install the dependencies from Ubuntu 24.04 on 26.04 then it fails:

```text
E: Unable to locate package libicu74
E: Unable to locate package libvpx9
E: Package 'libxml2' has no installation candidate
E: Unable to locate package libx264-164
```

so this does need some real work here. I'm not sure why the availability of a GitHub Actions runner image for Ubuntu 26.04 could prevent starting work, even though I understand that could be a gating factor for finishing the work and officially releasing support.

Anyway, I hope that GitHub Actions will soon be making an image available, and that Playwright will be able to follow up soon after that!

- BowlesCR: Fwiw, I've just abandoned the helper methods and resorted to preinstalling browsers in the step before executing tests.

- yuqiang-yuan: I greatly look forward to the release of a build compatible with Ubuntu 26.04 as soon as possible. My primary work device runs Ubuntu 26.04, and I currently have a project relying on Playwright, which forces me to temporarily switch to macOS for development.

- ghost: Just put 26 on my new dev machine, and this was really unexpected, my apps are dead.

- Zizaco: @pavelfeldman [Ubuntu 26.04 LTS was officially released yesterday](https://ubuntu.com/blog/canonical-releases-ubuntu-26-04-lts-resolute-raccoon). Looking forward to it being supported by Playwright.

- volarname: > **Working workaround for Playwright on Ubuntu 26.04 LTS (until v1.60)**
>
> The error originates in `hostPlatform.ts` — Ubuntu 26 falls through the version-mapping switch and is returned as `ubuntu26.04-x64`, for which there's no entry in the download manifest, so `_downloadExecutable` throws.
>
> **Fix:** spoof the host platform via the existing `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE` env var. The 24.04 binaries are dynamically linked and run on 26.04 once the right `t64` libs are in place.
>
> ```bash
> # 1) Persist the override
> echo 'export PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64' >> ~/.bashrc
> source ~/.bashrc
>
> # 2) Install browsers (works for chromium, firefox, webkit)
> npx playwright install chromium
>
> # 3) Install runtime libs — Ubuntu 26 ships t64 lib variants (y2038 transition)
> sudo apt update
> sudo apt install -y \
>   libnss3 libnspr4 \
>   libatk1.0-0t64 libatk-bridge2.0-0t64 libatspi2.0-0t64 \
>   libcups2t64 \
>   libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 \
>   libgbm1 libdrm2 \
>   libpango-1.0-0 libcairo2 \
>   libasound2t64 libwayland-client0
> ```
>
> Smoke test:
> ```bash
> node -e 'const{chromium}=require("playwright");(async()=>{const b=await chromium.launch();console.log("OK");await b.close();})();'
> ```
>
> **Real Google Chrome (channel `chrome`) needs a separate install** — the bundled Chromium isn't enough if you use `chrome` channel in your tests or if `playwright-cli` calls it:
>
> ```bash
> # via playwright (works with the override set)
> npx playwright install chrome
>
> # or manually if the above fails — Google's .deb installs Chrome into /opt/google/chrome/chrome
> # which is exactly where Playwright looks for it
> wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
> sudo apt install -y ./google-chrome-stable_current_amd64.deb
> ```
>
> The override sets `isOfficiallySupportedPlatform: false`, which only triggers a `BEWARE` warning but doesn't block the install. The actual blocker was an empty `downloadURLs` array in `_downloadExecutable`, which the override fixes by mapping to a known platform.
>
> Tested: Playwright 1.59.1, Ubuntu 26.04 LTS x86_64, Chromium 142.x, Google Chrome stable. ✅
>
> Looking forward to native 26.04 support in v1.60. 🙏

- Andrej730: As a quick hack to keep everything running locally, i've installed chromium with `sudo apt install -y chromium-browser` and pointed playwright to use it with `browser = p.chromium.launch(headless=True, executable_path="/usr/bin/chromium-browser")`.

- ariva07: Due to the developers' decision to adopt a dictionary approach to supported versions, I've made peace with Docker and moved the Playwright portion of the app to a container. The app is now 800MB instead of 20MB, but it still works.

- MikeMcC399: - https://github.com/actions/runner-images/issues/13964 requests Ubuntu 26.04 in GitHub Actions

- TylerShetrompf: Sorry to dredge this up, but is there any target date or timeframe for the 1.6 release?

- josephcrivello: This is a problem for us too

- gandie: This one came unexpected. Can confirm workaround, after installing dependencies it is something like:

```bash
PLAYWRIGHT_HOST_PLATFORM_OVERRIDE="ubuntu24.04-x64" playwright install
```

... using python bindings, will _not_ persist override via `.bashrc` or whatever, in the hope this just vanishes.

- c-ridgway: > PLAYWRIGHT_HOST_PLATFORM_OVERRIDE="ubuntu24.04-x64" playwright install

Thank you, this almost worked with some minor adjustments, due to packages no loger working.

I managed to get my app working using a **docker** image of the older stable **Ubuntu 24.04**, follow these steps. You may need to adapt to your app's usecase. Security is not a primary concern, getting the app working is. Adapt the nodejs release to match the one your app supports.

```shell
# docker rm older -f # remove a docker if you need to adjust something

# Create docker while logged in as the USER you'd like to run the app as
docker create -it \
  --name older \
  -p [YOUR APP PORT]:[YOUR APP PORT] \
  -v /home:/home:Z \
  -v /etc/passwd:/etc/passwd:ro \
  -v /etc/group:/etc/group:ro \
  --user $(id -u):$(id -g) \
  ubuntu:24.04 bash

docker start older

# Install things as root
docker exec -it -u root older bash

apt update
apt install -y curl
curl -fsSL https://deb.nodesource.com/setup_24.x | bash -
apt install -y nodejs
nodejs -v
npx playwright install-deps chromium
exit

# Setup app & run
docker start -ai older
PRESS ENTER (so it shows prompt)

cd [YOUR APP PATH]
npm install
npx playwright install chromium
npm run release

# Yay, it works!
```

- Forevery1: Approximately when will version 1.6 be released?

- bebe84: Hey, I have really simple solution to get us some time before new playwright release with Ubuntu 26.04 LTS support. Install distrobox, create distrobox with for example Debian 13 or Ubuntu 24.04, install playwright dependencies and you are good to go for now in the command line. When support comes just remove distrobox.

- Mkots: yet another work around — devcontainers
https://gist.github.com/Mkots/d59236c52c2d4217afd5fae0b14bf401

- abraaocaldas: For anyone using playwright on .net core projects, on bin/playwright.ps1 change the env to look like this

``` 
$Env:PLAYWRIGHT_DRIVER_SEARCH_PATH = $PSScriptRoot;
$Env:PLAYWRIGHT_HOST_PLATFORM_OVERRIDE = "ubuntu24.04-x64";
```

- vsjov: Version 1.60 didn't add support for Ubuntu 26.04

```
❯ npx playwright install-deps
BEWARE: your OS is not officially supported by Playwright; installing dependencies for ubuntu26.04-x64 as a fallback.
Cannot install dependencies for ubuntu26.04-x64 with Playwright 1.60.0!
```

- mirao: @vsjov This task has `v1.61` in "Labels" so I guess it's expected.

- ye-discernis: Ubuntu 26.04 has been released for over 3 weeks now. When can Playwright to support it??

I am running Ubuntu 26.04 LTS Resolution Raccoon. This is Claude's recommendation:

```shell
● Playwright doesn't yet recognize Ubuntu 26.04 as a host platform, so it bails when trying to pick the right ffmpeg build. Override it with
  PLAYWRIGHT_HOST_PLATFORM_OVERRIDE to a supported Ubuntu:

  PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64 playwright-cli install --skills

  If 24.04 also errors, fall back to ubuntu22.04-x64. You'll likely want to export it persistently so subsequent playwright-cli / browser-launch calls don't hit
  the same error:

  echo 'export PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64' >> ~/.zshrc

  Notes:
  - The error originates from Playwright's Registry._downloadExecutable rejecting unknown host platforms — it's a detection issue, not a real incompatibility.
  The 24.04 ffmpeg/Chromium builds run fine on 26.04.
  - You may also need OS libs (libnss3, libnspr4, libatk1.0-0, libatk-bridge2.0-0, libcups2, libxkbcommon0, libatspi2.0-0, libxcomposite1, libxdamage1,
  libxfixes3, libxrandr2, libgbm1, libpango-1.0-0, libcairo2, libasound2t64). If a later browser launch complains about missing .so files, install those via apt.

✻ Brewed for 8s
```

<details>
<summary>Click to expand preformatted failure logs</summary>
```shell
 ➜  ✗ pnpm i -g @playwright/cli@latest
  Packages: +3
  +++
  Progress: resolved 4, reused 0, downloaded 3, added 3, done

  global:
  + @playwright/cli 0.1.13

  Done in 1.8s using pnpm v11.1.1
  ➜  frontend git:(cloud-agnostic-prod) which playwright-cli
  /home/ye/.local/share/pnpm/bin/playwright-cli
  ➜  playwright-cli install --skills
  ✅ Workspace initialized at `/home/ye/dev/frontend`.
  ✅ Skills installed to `.claude/skills/playwright-cli`.
  /home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7d5b5dc5c6a0f6a1e17bfbf8d12/node_
  modules/playwright-core/lib/coreBundle.js:27893
            throw new Error(`ERROR: Playwright does not support ${descriptor.name} on ${hostPlatform}`);
                  ^

  Error: ERROR: Playwright does not support ffmpeg on ubuntu26.04-x64
      at Registry._downloadExecutable (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109c
  b28e7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:27893:17)
      at Object._install (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7d5b5dc5c
  6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:27602:37)
      at Registry.install (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7d5b5dc5
  c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:27796:30)
      at async resolveAndInstall (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7
  d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:67001:3)
      at async findOrInstallDefaultBrowser (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be923206
  1109cb28e7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:66992:5)
      at async ensureConfiguredBrowserInstalled (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9
  232061109cb28e7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:66981:21)
      at async initWorkspace (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7d5b5
  dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:66968:3)
      at async _Command.<anonymous> (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb2
  8e7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/coreBundle.js:66915:7)
      at async _Command.parseAsync (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28
  e7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/utilsBundle.js:10090:9)

  Node.js v26.1.0
  /home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e7d5b5dc5c6a0f6a1e17bfbf8d12/node_
  modules/playwright-core/lib/tools/cli-client/program.js:262
          reject(new Error(`Workspace initialization failed with exit code ${code}`));
                 ^

  Error: Workspace initialization failed with exit code 1
      at ChildProcess.<anonymous> (/home/ye/.local/share/pnpm/store/v11/links/@/playwright-core/1.61.0-alpha-1778188671000/b9fc01988fca4610f2c6be9232061109cb28e
  7d5b5dc5c6a0f6a1e17bfbf8d12/node_modules/playwright-core/lib/tools/cli-client/program.js:262:16)
      at ChildProcess.emit (node:events:509:20)
      at maybeClose (node:internal/child_process:1108:16)
      at ChildProcess._handle.onexit (node:internal/child_process:305:5)

  Node.js v26.1.0
```
</details>

- FlorinAndrei: A bit of pre-emptive support would be nice. Ubuntu 26.04 was released last month. People are using it, including me. But Playwright fails to install.

Ubuntu issues early releases long before the final version is pushed out. It should not be hard to get the process started on an early release version, before the actual final cut is made available.

- jarrodek: The `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE=ubuntu24.04-x64 npx playwright install` actually worked. Not long-term solution, but should be enough before folks from MS release `1.61`

- MatthewCapowski: Is there an ETA on 1.61?

- ye-discernis: @MatthewCapowski according to Gemini, Playwright does not follow a strict, fixed calendar for major releases, but it typically ships a new minor version (e.g., 1.58 to 1.59) approximately every one to two months. The Latest v1.60.0 was released 3 days ago, so the next v1.6.1 would probably land in early June.

- FlorinAndrei: @ye-discernis Or you could check the releases yourself, it's faster than asking the AI overlord and more empowering, and then you would notice 1.59.1 succeeded 1.59.0 exactly 1 day after.

- ye-discernis: @FlorinAndrei I did check it myself. Stop trolling.

- Iamliuxiaozhen: I can reproduce this on Ubuntu Studio 26.04 x64 while installing VS Code from source.

Environment:
- OS: Ubuntu Studio 26.04 x64
- Kernel: 7.0.0-15-generic
- Node.js: v22.22.2
- Error: `ERROR: Playwright does not support chromium on ubuntu26.04-x64`

Workaround:

```bash
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install