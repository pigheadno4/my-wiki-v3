---
title: "Stripe — Embedded Stripe Apps integration guide"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/embedded-apps"
raw_files:
  - "stripe-stripe-apps-embedded-apps-2026-11-07.md"
tags: [stripe, apps]
---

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

- [[raw/stripe-stripe-apps-embedded-apps-2026-11-07|stripe-apps/embedded-apps · 2026-11-07]]
