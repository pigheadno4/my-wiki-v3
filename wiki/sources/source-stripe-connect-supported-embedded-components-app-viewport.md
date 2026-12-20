---
title: "Connect Embedded App Viewport"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/app-viewport"
raw_files:
  - "stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md"
tags: [stripe, connect, stripe-apps, embedded-components, private-preview]
---

## November 2026 Connect embedded app viewport

The November 7, 2026 [[stripe|Stripe]] guide describes a viewport that renders a view from an installed [[stripe-apps#Application Model|Stripe App]]. It is private preview and requires preview Stripe SDKs. The guide gives a separate preview access request and identifies `stripe.app-explorer` as the sample pre-approved for embedding. [Raw lines 5–11](../../raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md#L5-L11) and [53–61.](../../raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md#L53-L61)

### Session and render configuration

The v1 Account Session fixture uses `Stripe-Version: 2026-10-28.preview; embedded_connect_beta=v2;`. It sets `components[app_viewport][enabled]=true` and lists the App ID under `components[app_viewport][features][allowed_apps][]`. The accompanying Session prose calls the component App install while naming `app_viewport`. The request fixture and Connect.js `app-viewport` name identify the viewport flow, and the guide links App install separately. The view does not render if the app is not installed. [Raw lines 13–34](../../raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md#L13-L34) and [53–55.](../../raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md#L53-L55)

Use JavaScript `setApp` and `setAppData`, or the React `app` and `appData` props. The app data is a string-to-string record consumed by the embedded App. The sample passes a platform user ID. The capture gives no observed installation, access grant or viewed app result. [Raw lines 28–53.](../../raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07.md#L28-L53)

## Related Pages

- [[stripe-apps#Application Model|Stripe Apps application model]]
- [[source-stripe-connect-supported-embedded-components-app-install#November 2026 Connect embedded app install|Separate Connect embedded App Install component]]
- [[source-stripe-api-account-sessions-object#Client secret and component permissions|Account Session component permissions]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-app-viewport-2026-11-07|November 7, 2026 Connect embedded App Viewport private-preview guide]]
