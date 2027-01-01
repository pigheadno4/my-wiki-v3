---
title: "Stripe — Use Avalara or Anrok to calculate tax"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/third-party-apps"
raw_files:
  - "stripe-tax-third-party-apps-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide listed Avalara and Anrok as generally available (GA) third-party tax apps. A Stripe account could select only one provider to calculate tax for all automatic-tax transactions across supported products. Businesses couldn’t split calculations between Stripe Tax and a third-party app by transaction, country or product (L15, L40–45).

## Key takeaways and detail locators

- Enabling automatic tax and selecting the installed app in Dashboard Tax settings enabled automatic collection for new subscriptions, invoices and payment links. Existing items could still have automatic tax turned off. Each such item needed an update to collect tax. The Dashboard migrations page identified recurring subscriptions needing attention (L13–21, L77–79).
- Stripe called the provider as needed. The provider was responsible for calculation accuracy, set prices, billed businesses directly and was the first contact for calculation issues. Stripe charged no tax fees while the third-party provider was in use. The guide advised businesses migrating from a legacy integration to check whether broader product coverage would change pricing (L25–29, L49–55).
- Businesses needed to map Stripe products to the provider’s tax codes, typically in the provider’s app. Other onboarding requirements varied by app (L27, L57–59).
- If the provider was unavailable, Stripe applied no tax. Subscriptions, invoices and Checkout could proceed with zero tax. Stripe separately said it would retry subscription cycling until tax calculation succeeded (L61–63).
- The guide covered Subscriptions, Invoicing including credit notes, previews and refunds, Checkout, Payment Links, usage-based billing and Quotes. It excluded Connect scenarios and directed those users to Stripe Tax for Connect (L65–73).
- If the app allowed license key or credential rotation, businesses had to verify support for zero-downtime rotation. Without that support, calculations could fail until the new credentials were deployed. The guide advised contacting the provider to avoid downtime (L81–83).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-third-party-apps-2026-11-07|tax/third-party-apps · 2026-11-07]]
