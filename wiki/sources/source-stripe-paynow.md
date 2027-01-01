---
title: "Stripe: PayNow Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/paynow"
raw_files:
  - "stripe-payments-paynow-2026-12-29.md"
  - "stripe-payments-paynow-2026-11-07.md"
  - "stripe-paynow-2025.md"
tags: [stripe, real-time-payments, paynow, singapore, sgd, qr-code, connect, terminal, billing]
---

## December 29, 2026 · PayNow payments

Stripe’s December 29, 2026 guide covers single-use domestic PayNow payments from Singapore customers to Singapore businesses for SGD 0.50 to SGD 200,000.00. Customers authorize each QR payment in a participating app within 1 hour.

- Activation is immediate subject to review. Contact Stripe support with questions about disabled access. PayNow prohibits MCCs 5172, 5541, 5542 and 5983 in addition to Stripe’s category restrictions.
- For Connect, enable PayNow on the platform, request `paynow_payments` for accepting connected accounts and set correct MCCs for those without the full Stripe Dashboard. Charge type determines the merchant of record. The bank or app may show neither account’s name. The default payee is `STRIPE PAYMENTS SINGAPORE PTE. LTD.`, and `PaymentIntent.statement_descriptor` cannot change it for an individual payment.

November 7, 2026 excluded Radar and said the Connect app displayed the merchant name determined by charge type (lines 120, 161, 203–207). December 29, 2026 lists Radar with plan-dependent features and separates merchant of record from the payee name shown by the bank or app (lines 137–142, 171, 213–217). Both require `send_invoice` for Billing invoices and subscriptions. December explicitly says customers authorize each invoice themselves (November lines 131–145, December lines 141–155).

Evidence — [[raw/stripe-payments-paynow-2026-12-29|PayNow payments, December 29]] · December 29, 2026 lines 11–14, 24–61, 113–161, 163–171, 173–209 and 211–217.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

PayNow (`paynow`) lets Singapore customers pay Singapore-based [[stripe|Stripe]] accounts in SGD through a participating bank or non-bank payment app. The November 7, 2026 overview documents single-use, domestic payments, instant provisional access, merchant and Connect platform or marketplace accounts, B2B and B2C, and an SGD 0.50 to SGD 200,000.00 range. November identifies prohibited MCCs 5172, 5541, 5542 and 5983 and retains Stripe-wide category restrictions. See November lines 9–15 and 22–58.

## Customer authorization and payment outcome

Stripe displays a QR code. The customer can scan it from a computer display using the app or save the image on mobile and upload it in a participating app. The customer reviews and authorizes the transaction in the app within one hour. Stripe receives confirmation after successful authorization and reports the payment outcome immediately.

Attempting to use an expired QR triggers `payment_intent_payment_attempt_expired`. The guide recommends using a webhook to bring the customer back to the payment page, where a new payment session creates a new PaymentIntent and QR. After successful payment, further attempts with the same QR are rejected. How the bank or app communicates the rejection can vary. See May lines 8–10 and 103–115, and November lines 163–199.

## Balance availability and pricing

The May 6, 2026 guide defaults to funds becoming available in the Stripe balance the day after the transaction. November likewise describes one-day balance availability. The bank payout follows the account schedule. A Wednesday payment becomes available Thursday, for example, with a Thursday payout on the guide's daily schedule or the following Monday on its weekly schedule. May quotes 1.3%, while November supplies a pricing link. See May lines 54–56 and 123–127 and November lines 12–20.

## Refunds and disputes

Both guides support full and partial asynchronous refunds for up to 90 days from the original payment. November specifies processing of up to five minutes, an initial `pending` status and no cancellation. Check status in the Dashboard or retrieve the Refund object. Stripe documents final status notifications through `refund.updated` or `refund.failed`; verify webhook signatures and use the Refund status to confirm `succeeded` or `failed`. A failed refund returns the amount to the merchant's Stripe balance, which requires the merchant to refund the customer by another method.

Stripe attributes low fraud risk to payment authentication in a participating app. Its guides say PayNow has no standard dispute or chargeback process and no Stripe balance debits from such disputes. See May lines 97–101 and 129–131, and November lines 76–103.

## Product and integration support

The November product matrix lists full-page and embedded Checkout, Payment Links, Payment Element and in-app payments, plus Checkout Sessions, Payment Intents, Connect, Billing, Invoicing and Terminal. It excludes Express Checkout Element, Payment Method Messaging Element, Managed Payments, Customer Portal, and Radar. PayNow is single-use. Checkout excludes setup and subscription modes, and the guide excludes SetupIntents, `setup_future_usage`, off-session and recurring payments. The guide lists manual, partial, multi- and overcapture as unsupported, along with the stated authorization adjustments.

Billing supports PayNow on invoices generated by subscriptions or one-off invoices through `send_invoice`. Customers pay the invoice rather than being charged automatically. Both dated guides require PayNow to be listed manually for Terminal. The November guide labels Terminal support public preview.

The separate [[source-stripe-paynow-accept-payment|May 2026 acceptance guide]] describes Checkout and Direct API procedures. Its November companion links those two variants at lines 9–14. The November overview lists Payment Element at product level. See May lines 64–95 and 117–121, and November lines 60–74 and 105–151.

## Connect and statement information

Direct, destination, and separate charges and transfers are supported. The platform enables PayNow and requests `paynow_payments` for connected accounts accepting it. May describes setting correct MCCs for Express or non-Stripe-hosted Dashboards. November describes that requirement for connected accounts without the full Stripe Dashboard. The May guide relates the merchant of record to the Stripe account authorized to create payments with a particular PaymentMethod. November explicitly connects charge type, merchant of record and the platform or connected-account merchant name in the PayNow website or app flow.

On the bank statement and in bank or app payment details, the customer sees `STRIPE PAYMENTS SINGAPORE PTE. LTD.`, the amount and a Stripe-generated reference. Stripe ignores a customized PaymentIntent `statement_descriptor`. Retrieve the reference from `charge.payment_method_details.paynow.reference`. This statement information and the Connect merchant name describe different surfaces. See May lines 109–111 and 142–160, and November lines 153–161 and 201–207.

## Related Pages

- [[stripe]] — provider overview
- [[stripe-real-time-payments#PayNow Details|PayNow in Stripe real-time payments]]
- [[source-stripe-paynow-accept-payment]] — Checkout and Direct API acceptance
- [[source-stripe-terminal-additional-payment-methods]] — separate Terminal integration guidance

## Raw Sources

- [[raw/stripe-payments-paynow-2026-12-29|December 29, 2026 · PayNow payments]]

- [[raw/stripe-payments-paynow-2026-11-07]] — November 7, 2026 full PayNow overview
- [[raw/stripe-paynow-2025]] — May 6, 2026 full PayNow overview, including dated pricing
