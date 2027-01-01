---
title: "Stripe — Tax with PaymentIntents"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/payment-intent"
raw_files:
  - "stripe-tax-payment-intent-2026-12-29.md"
  - "stripe-tax-payment-intent-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Stripe Tax with PaymentIntents

Calculate tax on the server with the Stripe Tax API and set the PaymentIntent `amount` to the calculation’s `amount_total`. Choose Basic for automatic transaction recording and flat-amount refund reversals or Custom for manual recording and line-item reversal control.

- Add registrations in the Dashboard for jurisdictions where you’re registered to collect tax. Each calculation API call incurs a fee. Address minimums vary by country, including a postal code or state in India (L20–22, L64–69, L71–83).
- Sandbox tax results can be outdated. The limit is 1,000 calculations per day unless Stripe grants a higher limit. The Dashboard Tax Transactions page shows recorded transactions only (L199–209).

> [!warning] Contradiction
> Earlier Stripe Tax guidance listed `automatic_tax: { enabled: true }` on a PaymentIntent. This guide documents a separate Tax API calculation and a choice of recording methods. It does not establish support for that setting on PaymentIntents (L7–18, L165–172, L192–197).

On November 7, 2026, the guide called the options Simplified and Custom and used the heading “Testing” (L15–16, L196–199, L213–214). On December 29, 2026, it used Basic Stripe Tax API, Custom Stripe Tax API and “Test your integration” at the same lines. The destinations, recording and reversal rules, payment amount instructions and sandbox limits stayed the same (both captures L15–16, L165–172, L196–203, L213–214).

Evidence — [[raw/stripe-tax-payment-intent-2026-12-29|Stripe Tax with PaymentIntents, December 29]] · L15–22, L64–83, L165–190, L192–209

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how to calculate and collect tax in custom PaymentIntent payment flows using the Stripe Tax API. It distinguished simplified handling, where Stripe recorded tax transactions and refund reversals, from custom handling, where the integration controlled recording and line-item reversals.

## Key takeaways and detail locators

- Stripe Tax calculated tax only in jurisdictions where the business was registered to collect it. The guide required adding registrations in the Dashboard and directed Checkout, Invoicing and Subscriptions users to their respective built-in integrations (L18–22).
- Client-side address collection was optional. The guide recommended a full address for accuracy and allowed an initial IP-based estimate. Minimum address inputs were a postal code in the US, a postal code or province in Canada, a postal code or state in India, and a country code elsewhere (L24–28, L64–69).
- The integration chose when to calculate tax on the server. Each calculation API call incurred a fee. The guide suggested throttling calls and prompting customers to correct invalid or insufficiently precise addresses when calculations returned `customer_tax_location_invalid` (L71–83, L174–190).
- The captured US examples used a tax-exclusive USD 10 item and a separate multi-item order with USD 5 shipping. The Irish examples used a tax-inclusive EUR 29.99 ebook and a separate EUR 59.99 item with EUR 5 tax-inclusive shipping, totaling EUR 64.99 (L85–163).
- The guide instructed integrations to set the PaymentIntent `amount` to the calculation’s `amount_total`. Exclusive tax increased that total. Inclusive tax was already included. `tax_breakdown` provided amounts by country or state tax rate (L165–172).
- In the simplified integration, attaching the calculation to the PaymentIntent let Stripe create a tax transaction when payment succeeded and record reversals on refunds using flat-amount distribution. In the custom integration, the merchant manually created tax transactions from calculations and controlled reversals by line item (L9–16, L192–197).
- Sandbox responses matched the structure of live responses, but tax results could be outdated. The documented limit was 1,000 calculations per day, with higher limits available by contacting support (L199–203).
- The Dashboard Tax Transactions page showed recorded transactions with jurisdiction and product breakdowns. Calculations alone did not appear there. The guide advised verifying successful transaction creation when an expected entry was missing (L205–209).

> [!warning] Contradiction
> The Stripe Tax concept lists `automatic_tax: { enabled: true }` as a PaymentIntent enablement step. This guide documented a separate Tax API calculation, setting the PaymentIntent amount from the result, and choosing simplified attachment or custom recording. It did not establish that PaymentIntents accepted that setting (L7–18, L165–172, L192–197). The [[source-stripe-tax-payment-intent-custom|custom guide]] (L57–61) gave no separate India minimum, so the difference from this overview (L64–69) remains unresolved.

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-payment-intent-2026-12-29|December 29, 2026 · Stripe Tax with PaymentIntents]]

- [[raw/stripe-tax-payment-intent-2026-11-07|tax/payment-intent · 2026-11-07]]
