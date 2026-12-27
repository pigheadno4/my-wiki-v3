---
title: "Stripe — How tax remittance works"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/remittance"
raw_files:
  - "stripe-tax-remittance-2026-11-07.md"
tags: [stripe, tax]
---

## Overview

The November 7, 2026 guide explained when tax became collected, how it moved through the payments balance and how businesses funded remittance. It also described a limited US private preview of dedicated tax accounts and automatic remittance for supported automated filings.

## Key takeaways and detail locators

- Tax calculated by Stripe Tax became collected once Stripe confirmed full payment. Stripe ordinarily included it in the payments balance and paid it out on the existing payout schedule (L13–19).
- Tax on an unpaid invoice remained uncollected. When the customer paid through Stripe, the tax funds entered the payments balance. Reported off-Stripe transactions appeared in tax reports, but neither the payment nor the tax funds entered that balance (L33–38).
- The guide directed businesses to file and remit on each registered location’s schedule. Self-filers paid each authority using an accepted method. Businesses using a filing partner followed its funding instructions. For automated filing, Stripe prepared and filed supported returns, and the configured remittance method funded the amount due (L23–29).
- Refunds, credits, prepayments, filing discounts, jurisdiction-specific rounding and currency conversion could make the amount due differ from collected tax (L31).
- The private preview was limited to eligible US businesses using Stripe Tax and automated US filings. A dedicated financial account held tax separately from operating funds. With automatic tax transfers enabled, Stripe moved collected tax from eligible transactions into that account and used it to pay amounts due for supported automated US filings (L40–44).
- The email request example expressed interest in preview access or future availability. It did not establish enrollment or change the existing setup, payouts or filing payment method (L44–55).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-remittance-2026-11-07|tax/remittance · 2026-11-07]]
