---
title: "Stripe — Manual rules as a fallback for automatic tax"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/manual-rules-fallback"
raw_files:
  - "stripe-tax-manual-rules-fallback-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described a private preview that let merchants define fallback tax rules for customer jurisdictions where Stripe Tax could not calculate tax automatically. With automatic tax enabled, Stripe applied a matching merchant-configured rate or proceeded with zero tax for that jurisdiction if no rule matched.

## Key takeaways and detail locators

- Merchants needed confirmation that their account had joined the private preview, Stripe Tax setup and automatic tax enabled on their subscriptions or invoices. They were responsible for determining applicable rates and tax types in unsupported jurisdictions. The guide linked to separate jurisdiction lists (L54–62, L157–159).
- A rule had to match both the customer’s location and the product tax code. Subscription support required `billing_mode.type = flexible` (L27–35, L41–43).
- Minimal Checkout address collection could prevent territory-specific matches when customers could select only a country. The guide recommended collecting customer addresses for Payment Links or billing or shipping addresses for Checkout Sessions (L45–52).
- The creation examples used `POST /v2/tax/manual_rules` with `Stripe-Version: 2026-10-28.preview`. The JSON body specified the location, product tax code and scheduled rates. The Israel VAT rate of 18% and Canary Islands IGIC rate of 7% were dated examples (L64–132).
- Rules could specify a country alone or a country and state. The guide called for ISO-3166 country codes on both rules and customer addresses. Stripe checked for conflicting location and product tax code combinations at creation (L134–155).
- The guide used `GET /v1/invoices/{INVOICE_ID}` to inspect applied rules. Invoice `automatic_tax.tax_calculation_fallback` reported the reason and outcome, illustrated by `unsupported_jurisdiction` and `manual_rules`. The `manual_rule` attribute on entries in `taxes` and `total_taxes` identified the originating rule for auditing, rate updates and separate reconciliation (L161–202).

> [!warning] Contradiction
> The Stripe Tax concept’s general statement that no manual rate management is needed is too broad for this preview. Merchants determined fallback rates and tax types and used invoice attribution to identify rules needing updates when rates changed (L62, L198–202).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-manual-rules-fallback-2026-11-07|tax/manual-rules-fallback · 2026-11-07]]
