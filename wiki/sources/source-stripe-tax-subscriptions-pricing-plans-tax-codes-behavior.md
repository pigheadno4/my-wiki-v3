---
title: "Stripe — Tax codes and tax behavior on Billing Meters pricing plans"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/pricing-plans-tax-codes-behavior"
raw_files:
  - "stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to classify pricing plan components, enable automatic tax and present tax to customers for basic usage-based billing with Billing Meters. Stripe recommended Metronome unless the reader was maintaining an existing Billing Meters integration (L5–9).

## Key takeaways and detail locators

- Product tax codes determined applicable rates and taxability rules. The guide recommended a General code when no specific code fit and separate products when different uses warranted different codes (L13–15, L25).
- Stripe Tax used the Dashboard preset when the rate card omitted `tax_code`. The preset also informed threshold monitoring. The Dashboard allowed an item’s product tax code to be edited under Advanced settings (L19–31).
- The API example posted `billable_item` and `tax_code` to `/v2/tax/automatic_rules` using `2026-10-28.preview` (L35–45).
- Automatic tax required Billing Settings configuration. The examples posted `calculation.tax.type` set to `automatic` to `/v2/billing/bill_settings`, then referenced the resulting settings ID through `settings.bill.id` on `/v2/billing/cadences` (L47–75).
- The Billing Settings documentation link selected `2025-08-27.preview` through its `api-version` query parameter. Both billing requests used the `2026-10-28.preview` header. The examples did not establish compatibility between versions or successful execution (L49–75).
- Tax presentation required either a plan-level `tax_behavior` or a Dashboard default under **Include tax in prices** that applied to every pricing plan. `exclusive` added tax to the subtotal. `inclusive` kept the customer’s total unchanged as tax rates varied (L79–83).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-11-07|tax/subscriptions/pricing-plans-tax-codes-behavior · 2026-11-07]]
