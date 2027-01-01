---
title: "Stripe — Tax compliance and payment integrations"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax"
raw_files:
  - "stripe-tax-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 overview described how Stripe Tax helped businesses manage sales tax, VAT, and GST compliance across Stripe and off-Stripe payments. It covered calculation, obligation monitoring, registration, filing, and collection for connected accounts.

## Key takeaways and detail locators

- Setup began with tax settings in the Dashboard. Monitoring compared past sales with local registration thresholds and alerted businesses to possible obligations. An alert did not establish that registration was required. (L23–27, L53)
- Stripe described assistance with calculations, registrations, and filings directly or through integrated partners. The offer to register for sales tax on a business’s behalf linked to the US guide at `/tax/use-stripe-to-register/united-states.md`. The overview did not establish that registration, filing, or remittance had been completed. (L27–29, L50, L54)
- Automatic calculation used product type, customer location, and business location to determine rates. The overview linked to country-specific coverage and described support for international and cross-border sales. (L19, L51–55)
- Checkout covered one-time and recurring payments. The overview separately listed no-code Payment Links, subscription collection and reporting, and automatic invoice tax calculation and collection. (L33–39)
- The custom-flow introduction and the PaymentIntents entry both linked to `/tax/payment-intent/custom.md`. The latter described control over calculations, transactions, and reversals for Stripe payments. For payments processed by third-party or in-house systems, the overview directed readers to `/tax/off-stripe.md` for calculation and reporting. These links supplied no implementation parameters. (L9–12, L41–43)
- Connect enabled platforms and marketplaces to calculate and collect tax on behalf of connected accounts. (L45, L56)
- The overview listed pay-as-you-go and subscription pricing, with fees based on usage and integration type. (L57)

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-2026-11-07|tax · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-tax-tax-for-tickets-integration-guide-2026-11-07|tax/tax-for-tickets/integration-guide · 2026-11-07]] — Stripe Tax on admission fees and tickets by event location for Checkout Sessions or Payment Intents and Custom Calculation
  - Checkout Sessions `?tax-api-path=checkout` (uncollected)
  - Payment Intents and Custom Calculation `?tax-api-path=elements` (uncollected)
