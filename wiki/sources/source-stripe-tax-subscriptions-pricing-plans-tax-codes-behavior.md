---
title: "Stripe — Tax codes and tax behavior on Billing Meters pricing plans"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/pricing-plans-tax-codes-behavior"
raw_files:
  - "stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-12-29.md"
  - "stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Specify tax codes and behavior on pricing plans

For basic usage-based billing with Billing Meters, assign product tax codes to apply the appropriate rates and taxability rules, configure Billing Settings for automatic tax and choose how customers see tax. Stripe recommends Metronome unless you’re maintaining an existing Billing Meters integration.

- Use a General code when no specific code fits. Stripe recommends separate products for uses that warrant different codes. The Dashboard preset applies when the rate card omits `tax_code` and also informs threshold monitoring.
- Set `tax_behavior` on the plan or choose a default for every plan under **Include tax in prices**. `exclusive` adds tax to the subtotal. With `inclusive`, the customer’s total stays fixed as tax rates vary.

On November 7, 2026, all three API examples used `2026-10-28.preview` (L40, L54, L67). On December 29, 2026, they used `2026-12-16.preview` (L40, L54, L67). Both captures retained the same requests and the Billing Settings link to `2025-08-27.preview` (L35–75). The reworded Metronome recommendation and threshold monitoring explanation preserved the same guidance (both dates, L9, L19).

Evidence — [[raw/stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-12-29|Specify tax codes and behavior on pricing plans, December 29]] · L9, L13–31 for Billing Meters scope and tax code selection, L35–75 for preview API examples and Billing Settings, L79–83 for tax presentation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-12-29|December 29, 2026 · Specify tax codes and behavior on pricing plans]]

- [[raw/stripe-tax-subscriptions-pricing-plans-tax-codes-behavior-2026-11-07|tax/subscriptions/pricing-plans-tax-codes-behavior · 2026-11-07]]
