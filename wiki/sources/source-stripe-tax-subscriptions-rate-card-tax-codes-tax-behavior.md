---
title: "Stripe — Specify tax codes and behavior on rate cards"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/rate-card-tax-codes-tax-behavior"
raw_files:
  - "stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to configure product tax codes and tax behavior on rate cards for basic usage-based billing with Billing Meters. It covered item-level tax rules, Dashboard defaults and individual rate card overrides.

## Key takeaways and detail locators

- Stripe recommended Metronome for new integrations, including adding usage-based pricing to existing flat-rate subscriptions. The guide addressed maintenance of existing Billing Meters integrations. Billing Meters reconciled usage at invoice time, allowing customers to exceed prepaid balances during a cycle. Metronome handled real-time metering, rating and contract management before passing finalized charges to Stripe for invoicing and collection (L11–24).
- Product tax codes determined applicable rates and taxability rules. The guide recommended a General code for rates without a specific match and separate products when different uses called for different codes. The Dashboard allowed merchants to set a product tax code in each item's advanced settings. The Tax settings preset applied when no code was specified and also informed threshold monitoring (L28–49).
- The `2026-10-28.preview` API example created a rate card, posted to `/v2/billing/billable_items/` with a rate card ID in the path, then posted a billable item ID and `tax_code` of `txcd_10000000` to `/v2/tax/automatic_rules`. It did not explain how to obtain the billable item ID from the preceding request (L52–83).
- The guide required either a rate card `tax_behavior` or a Dashboard default under **Include tax in prices**. An individual rate card setting overrode the default. The preview example set `exclusive` when creating a USD rate card (L87–93, L99–114).
- The Automatic default selected exclusive tax for USD and CAD and inclusive tax for all other currencies, including when using multi-currency Prices. Merchants could also choose Inclusive or Exclusive directly. Inclusive pricing kept the customer total unchanged as tax rates varied. Exclusive pricing added tax to the subtotal. The 10% tax on a 5 USD price yielding 5.5 USD was illustrative only (L87–97).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-11-07|tax/subscriptions/rate-card-tax-codes-tax-behavior · 2026-11-07]]
