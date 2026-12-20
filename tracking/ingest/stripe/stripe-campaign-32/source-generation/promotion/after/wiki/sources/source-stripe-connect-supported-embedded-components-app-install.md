---
title: "Connect Embedded App Install"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/app-install"
raw_files:
  - "stripe-connect-supported-embedded-components-app-install-2026-11-07.md"
tags: [stripe, connect, stripe-apps, embedded-components, private-preview]
---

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

- [[raw/stripe-connect-supported-embedded-components-app-install-2026-11-07|November 7, 2026 Connect embedded App Install component private preview]]
