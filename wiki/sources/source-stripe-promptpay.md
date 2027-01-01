---
title: "Stripe: PromptPay Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/promptpay"
raw_files:
  - "stripe-payments-promptpay-2026-12-29.md"
  - "stripe-payments-promptpay-2026-11-07.md"
  - "stripe-promptpay-2025.md"
tags: [stripe, real-time-payments, promptpay, thailand, thb, qr-code, connect, billing]
---

## December 29, 2026 · PromptPay payments

Accept single-use PromptPay payments in THB from customers in Thailand. Customers scan a QR code and authorize in a participating bank app. Stripe confirms completion immediately, captures automatically and settles on the standard payout schedule.

- Stripe lists Thai B2B and B2C businesses, activation subject to review, no cross-border payments and a separate US private-preview waitlist. Default limits are 10.00–999,999.99 THB for Thai businesses and 20–699,999 THB outside Thailand. The latter limits do not establish eligibility. Smaller-payment access can lower the Thai minimum, settlement currency can raise the effective minimum and banking app limits apply.
- For hosted redirects, track asynchronous refunds through signed webhook events and the Refund status. For `promptpay_display_qr_code`, Stripe emails the customer for the original bank account number. Reusing a paid QR code can cause another debit. If Stripe credits excess funds to your balance and notifies you, refund the customer outside Stripe.

November 7, 2026 described email collection of bank details for refunds generally and limited Mobile Payment Element support to iOS (lines 69, 116–118). December 29, 2026 distinguishes hosted redirects from `promptpay_display_qr_code`, lists in-app payments as one-time only without specifying an OS, and adds transaction limits and settlement timing (lines 9–14, 41–52, 81–97, 111–132). Both retain the US private-preview waitlist, `send_invoice` restriction and warning about repeat QR debits (November lines 69–73, 124–126 and December lines 21–23, 135–139, 163–165).

Evidence — [[raw/stripe-payments-promptpay-2026-12-29|PromptPay payments, December 29]] · December 29, 2026 lines 9–52 for eligibility and limits, 77–101 for capture, refunds and disputes, 103–139 for product restrictions and 159–171 for descriptors, repeat debits and enablement.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview and eligibility

PromptPay (`promptpay`) is a customer-initiated real-time QR payment for customers in Thailand, with THB presentment. The May 6, 2026 and November 7, 2026 method overviews list TH as the standard Stripe account location. The November cross-method support matrix also lists TH for the merchant and customer. Separately, November documents a private-preview waitlist for US-based Stripe accounts. An applicant submits their email, Stripe reviews the application and contacts eligible applicants. This is an application route with eligibility and activation pending. See May lines 6–28 and 50–54, November lines 7–29, 51–55 and 71–81, and [[source-stripe-payment-method-support]].

## Payment and product support

The customer selects PromptPay, scans the displayed QR with a participating Thai bank app, authorizes and receives confirmation. Stripe immediately confirms to the merchant when the payment completes. Payout timing is unspecified in these overviews. The payment statement and bank app show `STRIPE PAYMENTS (THAILAND) LTD` in place of a custom statement descriptor. The statement also includes the amount and a unique reference. See May lines 8–10, 70–83 and 108–110 and November lines 9–11, 83–95 and 120–122.

Both captures list Connect, Checkout in payment mode, Payment Links, Elements, and Invoicing and Subscriptions with `send_invoice`. Checkout setup and subscription modes and Express Checkout Element are excluded. The Mobile Payment Element is iOS-only for PromptPay. Manual capture is unsupported. Stripe's front-end products can select eligible methods after Dashboard enablement. The separate November acceptance index lists Checkout and Direct API and serves as navigation for that guide. See May lines 34–68 and 85–102, November lines 35–69 and 97–114, and [[source-stripe-promptpay-accept-payment]].

## Refunds, repeated payments and irregularities

For a full or partial refund initiated through the Stripe Dashboard or API, Stripe emails the address supplied at PaymentIntent confirmation and requests the number of the bank account that originally funded the payment. Stripe automatically processes the refund after receiving that information. If the customer cannot provide the original account number, the refund might fail. See May lines 46–48 and 104–106 and November lines 47–49 and 116–118.

Reusing a completed PromptPay QR can debit the buyer again. If Stripe receives excess funds, it credits the merchant's Stripe balance and notifies the merchant. The merchant refunds that excess to the customer outside Stripe, for example by check, cash or store credit. The separate November PayNow overview describes rejection of further attempts to use a completed PayNow QR. See May lines 112–114, November lines 124–126 and [[source-stripe-paynow]].

The overview marks dispute support “Not applicable” and describes lower fraud risk due to customer authorization. Stripe can still review irregular, unexpected or repeated payments, contact the merchant or take other action if required. See May lines 38–40 and 116–118 and November lines 39–41 and 128–130.

## Related Pages

- [[stripe-real-time-payments#PromptPay Details|PromptPay in Stripe Real-Time Payments]]
- [[source-stripe-promptpay-accept-payment]] — Acceptance guide and variant navigation
- [[source-stripe-payment-method-support]] — Country, currency and product matrices
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-promptpay-2026-12-29|December 29, 2026 · PromptPay payments]]

- [[raw/stripe-payments-promptpay-2026-11-07|November 7, 2026 PromptPay payments]] — Full overview with the US private-preview application
- [[raw/stripe-promptpay-2025|May 6, 2026 PromptPay payments]] — Earlier full guide, including four captured flow illustrations
