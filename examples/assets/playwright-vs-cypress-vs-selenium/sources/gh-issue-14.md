Source: GitHub Issue — https://github.com/cypress-io/cypress/issues/33524

# Remove Electron as a supported and default browser
Status: closed · Opened by: mschile

## Current behavior

Currently, Cypress defaults to the Electron browser in run mode if no `--browser` flag or `defaultBrowser` configuration is provided. Electron is always installed (as it is bundled with our Cypress App) and tests can run in run mode without any additional installed browsers.

Addiitonally, the Electron browser is available to select and run within open mode. If no browsers are installed on the machine - Electron would be the only browser available to choose.

## Issues

- While Electron is automatically bundled, we don't update it very often so the bundled Chromium version tends to lag behind the current Chrome version. 
- In addition, users tend to use a standard browser, so the testing environment should reflect that reality to increase confidence in the test suite. 
- We also have lots of specific code paths to deal with Electron specifically that come with a maintenance cost.

## Recommended Change

We intend to remove Electron as a supported browser and require a separate browser be installed for use in testing (open and run mode). 

### Migration

We haven't yet decided on the migration path and whether we're going to automatically include a browser. 
- In open mode, this tends to be less of a concern since users typically have browsers installed on their system. 
- In run mode in CI, users would need to explicitly install a browser if we decide to not include a browser which would be a disruption for users running only in Electron. The **_majority_** of recorded runs today in run mode do have a browser installed and tested that is not Electron.

### Requirements

- Remove Electron from supported browsers.
- Support an 'empty' screen for open mode in the chance that zero browsers are installed
- Support an 'empty' state for run mode when zero browsers found during `cypress run`
- Set defaultBrowser to..?..during run mode
- Recommend installation of Chrome for Testing when possible as the recommended browser for Cypress testing

## Comments

- moritz-baecker-integra: But what about all the people who have their applications inside a electron app? Then the Testing would be in a (probably newer) browser and would not represent the actual environment.

- MikeMcC399: @mschile 

If Cypress doesn't include a built-in browser in any form, then this change would have a significant impact on CI setups. This includes Cypress' own repos like github-actions, circle-orb, kitchensink, docker, eslint, etc. which would break.

- mschile (maintainer): > But what about all the people who have their applications inside a electron app? Then the Testing would be in a (probably newer) browser and would not represent the actual environment.

Hi @moritz-baecker-integra 👋🏼, Electron is built with Chromium. Instead of relying on the Electron (Chromium) version packaged with Cypress, I would suggest installing the version of the Chromium browser used in the Electron version that your application uses. I think this would be more representative of your environment. You can determine which Chromium version is used in which Electron version on their [releases](https://releases.electronjs.org/release) page.

- mschile (maintainer): > If Cypress doesn't include a built-in browser in any form, then this change would have a significant impact on CI setups. This includes Cypress' own repos like github-actions, kitchensink, docker, eslint, etc. which would break.
> 

Yes, we are still discussing the migration path.

- MikeMcC399: > * Set defaultBrowser to..?..during run mode

This would be a high priority to have a configuration option allowing choice of a default browser.

Without it, any CI workflows / pipelines etc. that are currently running without specifying a browser will fail. A migration path that includes only updating one Cypress configuration file per project would be far preferable to having to review and update multiple workflows and possibly documentation as well.

- alexsch01: @MikeMcC399 FYI: `defaultBrowser` is already a cypress config option I added to Cypress

`--config defaultBrowser=chrome`

- MikeMcC399: @alexsch01 

>  is already a cypress config option I added to Cypress

Well done! And thanks for the reminder. Now I can go back and try this out.

- MikeMcC399: @mschile / @jennifer-shehane 

If it's already a final decision to remove Electron, then I suggest to publish a deprecation notice and add this information to

- https://docs.cypress.io/app/get-started/install-cypress#Browsers

and to

- https://docs.cypress.io/app/references/launching-browsers 

which should make a special mention of recommending setting a `defaultBrowser` configuration from the available [Browser](https://docs.cypress.io/app/references/configuration#Browser) configuration options, in advance of the release of Cypress 16.

I already proposed this in PR https://github.com/cypress-io/github-action/pull/1713 for that repo. It was not difficult to implement and protects against the pending breaking changes.

- MikeMcC399: For any considerations about setting `chrome-for-testing` as `defaultBrowser`, note that GitHub runner images include Chrome, not Chrome for Testing.

Additionally, short-term, CircleCI's installation script to install Chrome for Testing is broken (see https://github.com/CircleCI-Public/browser-tools-orb/issues/164). I've submitted a PR to get that fixed though.

- mschile (maintainer): @MikeMcC399, thanks for your comments! Yes, I think adding a deprecation notice is a good idea. I would also like to add a deprecation notice in the CLI output if `electron` is being used in a v15 release.

> For any considerations about setting chrome-for-testing as defaultBrowser, note that GitHub runner images include Chrome, not Chrome for Testing.

I've been thinking about this as well. If we do decide on `chrome-for-testing`, we may consider updating the default to `chrome` in the [github-action](https://github.com/cypress-io/github-action?tab=readme-ov-file#browser).

- MikeMcC399: @mschile 

> I've been thinking about this as well. If we do decide on `chrome-for-testing`, we may consider updating the default to `chrome` in the [github-action](https://github.com/cypress-io/github-action?tab=readme-ov-file#browser).

Chrome for Testing has not really established itself as a browser that is easy to install. I wouldn't recommend it as a default anywhere.

- mschile (maintainer): Closing. We've decided to not proceed with removing Electron as a supported and default browser at this time.