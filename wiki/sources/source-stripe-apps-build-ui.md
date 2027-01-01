---
title: "Stripe — Build a UI for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/build-ui"
raw_files:
  - "stripe-stripe-apps-build-ui-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 guide described how to build, preview, test and remove Stripe Dashboard views using TypeScript, React, the UI Extensions SDK and the UI toolkit. It also covered Dashboard object context, customer updates and restrictions on third-party API calls.

## Key takeaways and detail locators

- A view paired a React component with a Dashboard viewport. `stripe apps add view` registered the view in the manifest and generated a component and unit test. The guide also documented removing a named view with `stripe apps remove view`. (L13–28, L243–251)
- Full-page apps required upgrading the Stripe Apps CLI plugin, installing `@stripe/ui-extension-sdk` version `9.2.1` or later and selecting `stripe.dashboard.fullpage`. (L30)
- Local Dashboard preview required enabling local network access and running `stripe apps start`. With the server running, developers could turn off local preview in a test mode or general sandbox to see the most recently installed version. Switching required a prior sandbox installation. (L32–58)
- The customer-detail example used `environment.objectContext.id` and the Stripe Node.js client with API version `2022-08-01`. It required the app’s `customer_write` permission and assumed the user could update customers. A separate example invoked the callback from `useRefreshDashboardData` after an update. (L60–129)
- For third-party requests, `stripe apps grant url` added a manifest `connect-src` entry. The guide required HTTPS and a path beyond the root, excluded Stripe API calls and restricted wildcards to the leftmost DNS label. A trailing slash on a base path allowed descendant paths. The guide also showed URL revocation and a `fetch` example. (L131–196)

> [!warning] Contradiction
> The URL requirements rejected a root-only path, but the example manifest listed `https://*.api.example.com/` even though the grant command specified `/path/`. The guide did not resolve which entry would be accepted. (L138–150, L154–168)

- The guide recommended view tests and showed the generated `.test.tsx` file, the SDK testing package and the included Jest runner. (L211–241)
- The separate preview of new app components and capabilities invited developers to request access by email. The guide did not establish that local preview granted access to those capabilities. (L258–268)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-build-ui-2026-11-07|stripe-apps/build-ui · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-stripe-apps-front-end-app-example-2026-11-07|stripe-apps/front-end-app-example · 2026-11-07]] — Front-end app example — Build a Stripe app that has a user interface.
  - Platform key `?app-auth-type=platform` (uncollected)
  - OAuth 2.0 `?app-auth-type=oauth` (uncollected)
  - Restricted API key (RAK) `?app-auth-type=rak` (uncollected)
