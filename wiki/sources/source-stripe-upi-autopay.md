---
title: "Stripe: Recurring Payments (UPI AutoPay)"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/upi/upi-autopay"
raw_files:
  - "stripe-payments-upi-upi-autopay-2026-12-29.md"
  - "stripe-changelog-basil-2025-07-30-cs-upi-pmo-subscription-support-2026-11-07.md"
  - "stripe-payments-upi-upi-autopay-2026-11-07.md"
  - "stripe-upi-autopay-2025.md"
tags: [stripe, real-time-payments, upi, india, inr, upi-autopay, e-mandate, recurring, rbi, afa, pre-debit]
---

## December 29, 2026 · Recurring payments (UPI AutoPay)

When a customer starts a UPI AutoPay subscription with Adaptive Pricing, Stripe automatically creates the e-mandate in INR. Omit mandate-specific parameters from the `Checkout Session` to let Stripe determine the exchange rate automatically. Explicit values override the automatic ones.

- The customer authorizes the mandate with a UPI PIN. Stripe handles the initial charge within five minutes after setup. With a `SetupIntent`, the customer is debited and immediately refunded to avoid additional authentication for the intended later charge.
- After you confirm a recurring `PaymentIntent`, Stripe sends the pre-debit notice and waits at least 24 hours before attempting the charge. The customer must receive an SMS or app notice with the exact amount and a mandate cancellation option at least 24 hours before each recurring charge.

On November 7, 2026, Stripe described automatic mandate creation in the selected currency if mandates supported it and advised omitting parameters for local currency and exchange-rate selection (lines 48–50). On December 29, 2026, Stripe specified INR for customer-initiated UPI AutoPay subscriptions with Adaptive Pricing and retained the exchange-rate advice and explicit parameter override (lines 48–50).

Evidence — [[raw/stripe-payments-upi-upi-autopay-2026-12-29|Recurring payments (UPI AutoPay), December 29]] · How e-mandates work, lines 13–19. Initial payments and Subsequent payments, lines 23–33. Customize an e-mandate, lines 39–50.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 6 and November 7, 2026 [[stripe]] guides describe the same UPI AutoPay flow. A customer uses a UPI app to authorize an e-mandate, which supports subsequent automated payments within its terms.

## Mandate setup and initial charge

Both guides attribute the additional factor authentication (AFA) requirement to Reserve Bank of India rules. The customer must enter a UPI PIN to authorize the mandate at setup. The initial charge window is up to five minutes after the mandate is set up, and Stripe handles it automatically. In the SetupIntent flow, Stripe debits and immediately refunds the customer to avoid requiring AFA for the intended later charge. Setup PIN authorization still applies.

## Subsequent recurring payments

Both guides attribute the pre-debit notice requirement to the Reserve Bank of India. The customer must receive an SMS or app notice with the exact debit amount and a way to cancel the mandate at least 24 hours before each recurring charge.

After the merchant confirms a recurring PaymentIntent, Stripe sends that notice and waits at least 24 hours before attempting the charge. The guides describe no additional merchant action after confirmation. Sending the notice does not establish delivery, compliance, or the charge outcome.

- [[source-stripe-india-recurring-payments#Subscription integration and direct-API boundaries]] — The dated broader India recurring-payments guide documents card mandates and separate direct-API wording. This UPI AutoPay path remains method-specific.

## Mandate customization

Set `payment_method_options[upi][mandate_options]` to customize the mandate.

| Field | Default and scope |
| --- | --- |
| `description` | `Subscription`, shown in the UPI app when the customer approves the mandate |
| `amount` | `1500000` in minor units (15,000 INR), also the documented maximum for automatic AutoPay charges |
| `amount_type` | `maximum` allows charges up to the amount. Set `fixed` to authorize the exact amount. |
| `end_date` | Defaults to 10 years from mandate creation. The scheme allows up to 40 years from now. |

### July 2025 preview UPI mandates on Invoices and Subscriptions

The July 30, 2025 preview changelog documents UPI support for the Invoice and Subscription APIs. Use `payment_settings.payment_method_options.upi.mandate_options` to customize the description, expiry date and maximum amount presented for an e-mandate. The REST table separately adds the `upi` enum value to `payment_settings.payment_method_types`. Both rows cover Invoice and Subscription Create and Update requests, their objects, and the row labeled `QuotePreviewInvoice`. The `QuotePreviewInvoice` links point to the Invoice object. This release maps no Checkout Session endpoint. (Changelog raw lines 7–25.)

The direct upgrade header is `Stripe-Version: 2025-07-30.preview`. PHP lists only object-side method-type enums, and Go separately lists object enum bindings and object and Create options bindings. The .NET table lists options on object and Create-related types. The capture gives neither preview enrollment criteria nor a mandate approval or debit result. See the separate [[source-stripe-api-invoices-object#Payments and line collections|Invoice]] and [[source-stripe-api-subscriptions-object#Payment defaults and related objects|Subscription]] readback routes. (Changelog raw lines 43–47 and 69–94.)

## Adaptive Pricing

For a customer-initiated Adaptive Pricing subscription, Stripe automatically creates the e-mandate in the selected currency when mandates support that currency. Omit explicit mandate parameters on the Checkout Session to use the automatically determined local-currency and exchange-rate values. Explicit Checkout Session mandate parameters override the automatic values. The paired guides link to separate mandate currency guidance.

## Related Pages

- [[stripe-real-time-payments]] — UPI and other real-time payment methods
- [[source-stripe-upi-set-up-future-payments]] — separate UPI setup guide

## Raw Sources

- [[raw/stripe-payments-upi-upi-autopay-2026-12-29|December 29, 2026 · Recurring payments (UPI AutoPay)]]

- [[raw/stripe-changelog-basil-2025-07-30-cs-upi-pmo-subscription-support-2026-11-07|July 30, 2025 preview UPI payment settings for subscriptions and invoices]]
- [[raw/stripe-payments-upi-upi-autopay-2026-11-07|November 7, 2026 UPI AutoPay guide]]
- [[raw/stripe-upi-autopay-2025|May 6, 2026 UPI AutoPay guide]] — verbatim webpage content (49 lines)
