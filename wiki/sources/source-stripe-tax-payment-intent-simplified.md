---
title: "Stripe — Basic Tax API integration with PaymentIntents"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/tax/payment-intent/simplified"
raw_files:
  - "stripe-tax-payment-intent-simplified-2026-12-29.md"
  - "stripe-tax-payment-intent-simplified-2026-11-07.md"
tags: [stripe, tax]
---

## December 29, 2026 · Basic Stripe Tax API

With the basic Stripe Tax API integration, your server links a Tax Calculation to a PaymentIntent and sets the payment amount to the calculated total. Stripe records the tax transaction after payment succeeds and handles flat-amount refund reversals automatically.

- Without an active registration in the customer’s jurisdiction, the calculation returns zero tax. Set `hooks.inputs.tax.calculation` to the calculation ID and `amount` to `tax_calculation.amount_total`. Metadata alone does not establish the link. For an existing Payment Element integration, update before confirmation and show the customer the total. Recalculate, update both fields and refresh the displayed total after cart or address changes (L20, L79–81).
- Create, Update, Confirm and Capture accept a calculation until `succeeded`. Only the first successful PaymentIntent sharing a calculation counts for accounting. Avoid duplicate tax recording and reversal calls. Keep the fulfillment webhook and verify its signature. Stripe does not adjust tax to the captured amount or automatically reverse disputes. Create both objects on the liable Connect account. Use the custom integration for destination charges with connected-account liability, line-item reversal control or control over recording time (L17–18, L92–115, L123–134).

> [!warning] Contradiction
> The earlier Stripe Tax concept listed `automatic_tax: { enabled: true }` for PaymentIntents. This guide documents a separate calculation linked through `hooks.inputs.tax.calculation`. Its `automatic_payment_methods` example does not establish support for that `automatic_tax` setting (L79–90).

On 2026-11-07, the guide specified the calculated total, showed the calculation hook in the request and left recalculation and amount updates to the integrator (L79–88, L119–124). On 2026-12-29, it explicitly named the server-side hook, ruled out metadata alone and described Payment Element updates before confirmation and after cart or address changes (L79–89). It also warned against duplicate tax recording and reversal calls while retaining a signature-verified fulfillment webhook (L115). Both captures documented automatic recording after `succeeded`, flat-amount refund reversals and the same Connect account restrictions (2026-11-07 L106–111, L128–130 and 2026-12-29 L108–113, L132–134).

Evidence — [[raw/stripe-tax-payment-intent-simplified-2026-12-29|Basic Stripe Tax API, December 29]] · L77–104 for linking and limits, L106–128 for automatic actions and exclusions, L130–134 for Connect and L136–148 for the optional Tax Association lookup and several-minute reversal delay.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described the basic PaymentIntents integration, recommended for most PaymentIntents use cases. The merchant calculated tax and linked the calculation to the payment. Stripe then managed tax transaction recording and flat-amount refund reversals.

## Key takeaways and detail locators

> [!warning] Contradiction
> The Stripe Tax concept lists `automatic_tax: { enabled: true }` as a PaymentIntent setting. This guide documented a separate Tax Calculation linked through `hooks[inputs][tax][calculation]`. Its example enabled `automatic_payment_methods`, which did not establish support for Checkout’s `automatic_tax` setting on PaymentIntents (L77–97).

- Stripe calculated tax only in jurisdictions with an active tax registration. Without registration in the customer’s location, the calculation returned zero tax. The guide described address collection and IP-based estimates, with the server requesting a calculation and displaying the adjusted total and tax information to the client (L20–47).
- The merchant set the PaymentIntent `amount` to the calculation’s `amount_total`. Create, Update, Confirm and Capture supported linking a calculation until the PaymentIntent reached `succeeded`. Each calculation could produce only one tax transaction. If several linked PaymentIntents succeeded, accounting reflected only the first (L77–102).
- With a correctly linked calculation, Stripe created the tax transaction after payment success and included total tax on receipts. API and Dashboard refunds triggered flat-amount tax reversals. If a refund failed, Stripe reversed the earlier reversal (L106–111).
- The merchant remained responsible for recalculating tax after payment changes and updating the payment amount. Stripe did not adjust the tax transaction to match the captured amount or automatically reverse tax for disputes (L119–124).
- For Connect, both objects had to be created on the liable account. If `automatic_tax[liability]` assigned liability to the connected account, both belonged there. If the platform was liable, both belonged on the platform. `on_behalf_of` did not permit a connected-account calculation with a platform PaymentIntent. The guide directed destination charges with connected-account liability, line-item reversal control and control over recording time to the [custom integration](https://docs.stripe.com/tax/payment-intent/custom.md) (L17–18, L128–130).
- Automatically recorded transactions had Stripe Data `source_type` of `external` because Stripe created them from the linked calculation. The tax report `id` column held the associated PaymentIntent ID. The deprecated `payment_intent` source type could still appear in historical data (L113–117).
- The optional `GET /v1/tax/associations/find` lookup used `payment_intent` as a query parameter to inspect successful or failed tax transaction creation. Reversals took several minutes to be recorded and appear in the association. The example showed a successful payment followed by a refund, with both attempts committed. It included no failed-attempt example (L132–170).

## Related

- [[stripe]]
- [[stripe-tax]]

## Raw Sources

- [[raw/stripe-tax-payment-intent-simplified-2026-12-29|December 29, 2026 · Basic Stripe Tax API]]

- [[raw/stripe-tax-payment-intent-simplified-2026-11-07|tax/payment-intent/simplified · 2026-11-07]]
