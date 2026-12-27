---
title: "Stripe — Collect tax on usage-based rate card subscriptions"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/subscriptions/rate-cards"
raw_files:
  - "stripe-tax-subscriptions-rate-cards-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide described how to collect recurring tax on basic usage-based rate card subscriptions through the Dashboard or the v2 Billing preview API. It recommended Metronome for new integrations, including adding usage-based pricing to existing flat-rate subscriptions, unless maintaining an existing Billing Meters integration.

## Key takeaways and detail locators

- Billing Meters aggregated usage at the end of the billing period. Credits reconciled at invoice time, so customers could exceed their balance mid-cycle. The guide contrasted this with Metronome’s real-time metering and credit tracking (L11–24).
- The guide called for activating Stripe Tax and supplying the customer’s location. If the rate card omitted a product tax code, Stripe Tax used the default from Tax Settings (L26–34).
- The client example created Elements in subscription mode without an Intent, mounted Address and Payment Elements, and re-estimated tax and the total after address changes. The guide advised waiting after the last keystroke and required awaiting `elements.submit()` before further operations (L36–104).
- On the server, the Customer v1 create and update examples set `tax[validate_location]=immediately`. Automatic tax required a valid location. Failed validation returned `customer_tax_location_invalid`. The guide suggested checking preview invoices’ `automatic_tax.status` and providing a full US address where possible. Changing the address could also change future invoice tax and totals for the customer’s other subscriptions with automatic tax enabled (L126–166).
- The billing cadence determined invoice timing and collection. Automatic charging created an invoice and charged the customer’s default payment method. Sending an invoice required the customer to pay manually. The Dashboard editor offered **Collect tax automatically with Stripe Tax** when creating the subscription (L168–182).
- The API flow accepted a Customer or a customer-configured Account as the starting point. Rate card cadences did not support `customer_account`. For an Account, the guide directed merchants to pass its ID to Retrieve a Customer and use the associated Customer ID for the payer (L188–190, L215–218).
- The `2026-10-28.preview` examples set `calculation.tax.type` to `automatic` on `/v2/billing/bill_settings`, then referenced those settings through `settings.bill.id` on `/v2/billing/cadences`. The cadence’s `billing_cycle` controlled invoice timing. Monthly billing on the 20th was an example (L192–232).
- The same preview used `/v2/billing/rate_card_subscriptions` with `rate_card` and `billing_cadence`. Merchants could select a specific rate card version. Omitting it applied the rate card’s live version (L234–246).
- The client example passed `latest_invoice.confirmation_secret.client_secret` to `stripe.confirmPayment`. The v2 subscription example showed only the request and did not establish how to obtain that secret from its response (L107–123, L239–246).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-subscriptions-rate-cards-2026-11-07|tax/subscriptions/rate-cards · 2026-11-07]]
