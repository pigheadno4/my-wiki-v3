---
title: "Stripe — Embedded Stripe Apps integration guide"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/embedded-apps"
raw_files:
  - "stripe-stripe-apps-embedded-apps-2026-12-29.md"
  - "stripe-stripe-apps-embedded-apps-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Embedded Stripe Apps integration guide

Connect platforms can embed app installation, OAuth setup and transaction synchronization for QuickBooks Sync by Acodei, Xero sync by Xero and Mailchimp. The December 29, 2026 guide requires Connect.js and preview Stripe SDKs for these private-preview components.

- For Account Sessions v1, enable `app_install` and `app_viewport` for the connected account and list the app ID in each component’s `features.allowed_apps` (L33–43). For private-preview Account Sessions v2, list app IDs in the top-level `scopes.allowed_stripe_app_ids` (App install and App viewport, December 29, 2026, each L28–34, L47–48). Installation grants the app access to users’ Stripe data. The viewport handles OAuth and synchronization settings.
- For destination charges made on behalf of connected accounts, update the connected account’s charge after one-time or recurring payment completion and refunds. Include that account’s Customer ID with each charge event. Apps process only `charge.updated` events containing a Customer ID. Acodei requires `refund_amount` mirroring `charges.amount_refunded` in base currency sub-units and `currency_converted` when using `fees_names`. Populating `fees_names` causes `charges.application_fee` to be ignored. For direct charges, platform-specific metadata is optional.

> [!warning] Contradiction
> Both destination charge schemas specify `platform_product_name`, but the charge update example uses `product_name` (L164, L193, L257).

On November 7, 2026, the prose reversed the nesting shown in the Account Sessions v1 example. On December 29, 2026, it matches the unchanged `features.allowed_apps` path. The v1 example moved from `2026-10-28.preview` to `2026-12-16.preview` with `embedded_connect_beta=v2` unchanged (both L33–43). React props changed from `onAppInstallStateFetched` and `onAppInstallStateChanged` to `onAppInstallStateFetch` and `onAppInstallStateChange`. JavaScript method names and reported states stayed the same (November L102–114, December L102–110). The `fees_values` example now equates 350 base currency sub-units with 3.50 USD, correcting November’s 350 USD (November L175, December L171). The PaymentIntent example replaces a specific ID with a placeholder (November L209–211, December L205–207).

Evidence — [[raw/stripe-stripe-apps-embedded-apps-2026-12-29|Embedded Stripe Apps integration guide, December 29]] · December 29, 2026 L15–43, L93–114, L141–155, L159–171, L179–185, L193–198, L205–228, L252–265, L271–286. For Account Sessions v2, see App install and App viewport, December 29, 2026, each L28–34, L47–48.

Related December 29 guidance — [[source-stripe-connect-supported-embedded-components-app-install#December 29, 2026 · App install|App install]] · [[source-stripe-connect-supported-embedded-components-app-viewport#December 29, 2026 · App viewport|App viewport]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Connect platforms could use private-preview embedded components to install third-party apps, connect software accounts through OAuth and synchronize transaction data. It covered QuickBooks Sync by Acodei, Xero sync by Xero and Mailchimp, with separate instructions for destination charges made on behalf of connected accounts and direct charges.

## Key takeaways and detail locators

- The guide required Connect.js and preview Stripe SDKs and offered an email request for preview access. The Account Session example used `2026-10-28.preview` with `embedded_connect_beta=v2`. App IDs appear at L23–27. (L15–27, L35–44, L288–298)
- The platform created an Account Session for the connected account, enabled both `app_install` and `app_viewport`, and included the selected app ID in each component’s `features.allowed_apps`. After initializing Connect.js, the front end rendered the install component. Installation granted the third-party app permission to access users’ Stripe data. (L29–54)
- The install component exposed two states, `installed` and `uninstalled`. Its fetch and change callbacks reported the app ID and `INSTALLED` or `UNINSTALLED`. These were component states, separate from the App Installs API’s status model. (L31, L70–114)
- The viewport supported OAuth connection to the third-party software account, onboarding, settings and transaction synchronization configuration. The app could use the optional platform business identifier `user_id`, shown as `userId` in the JavaScript example, to construct a return URL to the user’s dashboard after OAuth. (L116–143)
- For destination charges made on behalf of connected accounts, the platform had to update the connected account’s destination charge after one-time or recurring payment completion and after refunds. Each charge event needed a Customer ID belonging to the connected account. A transaction could generate multiple `charge.updated` events, and the app processed only those containing a Customer ID. (L145–159, L185–189, L232)
- The example followed the platform PaymentIntent’s latest charge through its transfer to `destination_payment`, retrieved that charge in the destination account’s context, then created a Customer and updated the charge in the connected account’s context. (L202–269)
- QuickBooks Sync by Acodei required `refund_amount` in charge metadata mirroring `charges.amount_refunded` in base currency sub-units. It also required `currency_converted` when using `fees_names`. The accounting schema said populating `fees_names` caused `charges.application_fee` to be ignored. The accounting and marketing field tables appear at L155–181 and L185–200. (L163–165, L174, L183)
- For direct charges, the guide described embedded integrations as accessing all payment, customer and product data stored with Stripe. Platform-specific customer and payment metadata was optional. (L275–286)

> [!warning] Contradiction
> The accounting table describes `fees_values` in base currency sub-units but equates ‘350’ with 350 USD, while the product, revenue and tax examples equate ‘350’ with 3.50 USD (L170–178). The destination charge example uses `product_name` where both schemas list `platform_product_name` (L168, L197, L261). The guide resolves neither discrepancy.

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-embedded-apps-2026-12-29|December 29, 2026 · Embedded Stripe Apps integration guide]]

- [[raw/stripe-stripe-apps-embedded-apps-2026-11-07|stripe-apps/embedded-apps · 2026-11-07]]
