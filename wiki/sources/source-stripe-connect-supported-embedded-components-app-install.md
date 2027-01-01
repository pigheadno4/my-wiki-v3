---
title: "Connect Embedded App Install"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/app-install"
raw_files:
  - "stripe-connect-supported-embedded-components-app-install-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-app-install-2026-11-07.md"
tags: [stripe, connect, stripe-apps, embedded-components, private-preview]
---

## December 29, 2026 · App install

Stripe’s Connect App install button lets a connected account install a Stripe App. The component is in private preview and requires preview Stripe SDKs.

Enable `app_install` when creating the connected account’s Account Session. After initializing ConnectJS, select the permitted app with JavaScript `setApp` or the React `app` prop.

- In v1, list the App ID in `components[app_install][features][allowed_apps][]`.
- Account Sessions v2 has a separate private preview access request. List App IDs in `scopes.allowed_stripe_app_ids`.

November 7, 2026 showed only v1. Its prose reversed the nesting of `features` and `allowed_apps`, although the request correctly placed `allowed_apps` under `features` (lines 13–23). December 29, 2026 aligns the prose with that request, updates the v1 example from `2026-10-28.preview` to `2026-12-16.preview` and adds a v2 private preview example using `2026-12-16.preview` (lines 13–53). The React table changes `onAppInstallStateFetched` and `onAppInstallStateChanged` to `onAppInstallStateFetch` and `onAppInstallStateChange`. JavaScript callback names and reported states remain unchanged (November 7, lines 78–94, December 29, lines 107–119).

Evidence — [[raw/stripe-connect-supported-embedded-components-app-install-2026-12-29|App install, December 29]] · Lines 9–11, 13–53, 55–77, 88–119 and 121–127 cover preview requirements, Account Session versions, app selection, callbacks, the pre-approved sample and access requests.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Connect embedded app install

The November 7, 2026 [[stripe|Stripe]] guide describes a button that lets a connected account install a [[stripe-apps#Application Model|Stripe App]]. This component is in private preview and requires preview Stripe SDKs. The guide provides a separate request for access. `stripe.app-explorer` is the sample app pre-approved for embedding on the platform. [Raw lines 5–11](../../raw/stripe-connect-supported-embedded-components-app-install-2026-11-07.md#L5-L11) and [96–102.](../../raw/stripe-connect-supported-embedded-components-app-install-2026-11-07.md#L96-L102)

### Session permission and component selection

Create a v1 Account Session for the connected account, enable `app_install` in `components` and add the chosen App ID to `components[app_install][features][allowed_apps][]`. The request fixture uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. In JavaScript, create `app-install` and select the app with `setApp`. React takes the App ID in its `app` prop. [Raw lines 13–48.](../../raw/stripe-connect-supported-embedded-components-app-install-2026-11-07.md#L13-L48)

### Install state callbacks

The initial fetched-state callback reports the current state when rendered. The changed-state callback reports subsequent install changes. JavaScript uses `setOnAppInstallStateFetched` and `setOnAppInstallStateChanged`. React exposes `onAppInstallStateFetched` and `onAppInstallStateChanged`. Both examples expose `appId` and `state`, with component states `INSTALLED` or `UNINSTALLED`. The capture gives no REST-state equivalence, app permissions outcome, observed installation or failure transition. [Raw lines 50–102.](../../raw/stripe-connect-supported-embedded-components-app-install-2026-11-07.md#L50-L102)

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-api-apps-installs#Operations and events|Separate App Installs API operations and events]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-app-install-2026-12-29|December 29, 2026 · App install]]

- [[raw/stripe-connect-supported-embedded-components-app-install-2026-11-07|November 7, 2026 Connect embedded App Install component private preview]]
