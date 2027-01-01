---
title: "Stripe — Specify tax codes and behavior on rate cards"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/rate-card-tax-codes-tax-behavior"
raw_files:
  - "stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-12-29.md"
  - "stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Specify tax codes and behavior on rate cards

For existing Billing Meters integrations, assign product tax codes to rate card items so Stripe Tax applies the appropriate rates and taxability rules. Set tax behavior to determine whether the customer’s price includes tax or tax is added to the subtotal.

- Set each item’s **Product tax code** under **Advanced settings**. Stripe Tax uses the Dashboard preset when no code is specified. Use a General code when no specific code fits. Stripe recommends separate products when different uses require different codes.
- Specify `tax_behavior` on the rate card or set a Dashboard default under **Include tax in prices**. An explicit rate card setting overrides the default. **Automatic** selects exclusive tax for USD and CAD and inclusive tax for all other currencies, including with multi-currency Prices.

The November 7, 2026 examples used `2026-10-28.preview` and `{{RATECARD_ID}}` (L59, L70–72, L78, L106). The December 29, 2026 examples use `2026-12-16.preview` and `{{RATE_CARD_ID}}` at the same lines. December also clarifies that an inclusive tax amount might not be itemized on a receipt (both captures L96). Both retain the preset tax code fallback, required choice of tax behavior, currency defaults and individual overrides (L34, L87–95, L99–114).

Evidence — [[raw/stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-12-29|Specify tax codes and behavior on rate cards, December 29]] · Metronome versus basic usage-based billing L11–24, Tax codes L28–49 and API examples L52–83, Tax behavior L87–114.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-12-29|December 29, 2026 · Specify tax codes and behavior on rate cards]]

- [[raw/stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior-2026-11-07|tax/subscriptions/rate-card-tax-codes-tax-behavior · 2026-11-07]]
