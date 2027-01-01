---
title: "Stripe: Multibanco Payments"
type: source
date_ingested: 2026-05-07
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/multibanco"
raw_files:
  - "stripe-payments-multibanco-2026-12-29.md"
  - "stripe-payments-multibanco-2026-11-07.md"
  - "stripe-multibanco-2025.md"
tags: [stripe, vouchers, multibanco, portugal, eur, online-banking, atm, connect, billing]
---

## December 29, 2026 · Multibanco payments

Stripe documents Multibanco subscriptions with `send_invoice` only. Customers in Portugal pay each single-use EUR voucher through online banking or an ATM, and merchants can fulfill orders once Stripe confirms the PaymentIntent as `succeeded`.

- Stripe marks recurring payments and off-session payments unsupported. The off-session entry carries a private preview label. Invoicing is listed separately without the subscription footnote.
- Vouchers expire after seven days. The PaymentIntent stays in `requires_action` while awaiting payment and can remain in `processing` for up to four days after expiry pending delayed notifications.
- For connected accounts using the Express Dashboard or no Stripe-hosted Dashboard, platforms must request `multibanco_payments` and verify that it is `active` before accepting payments.

On November 7, 2026, Stripe listed Billing and Invoicing with a `send_invoice` footnote that had no visible marker in the product table (lines 100–116). On December 29, 2026, Stripe explicitly attached that restriction to Subscriptions and listed Invoicing separately (lines 111–122). This clarifies subscription collection without establishing a change to standalone invoice collection. Off-session payments remained marked unsupported, now with a private preview label (November line 114, December line 109).

Evidence — [[raw/stripe-payments-multibanco-2026-12-29|Multibanco payments, December 29]] · December 29, 2026, lines 9–16 and 20–43 for eligibility and payment limits, 94–122 for API and Billing support, 123–143 for voucher expiry and fulfillment, and 151–157 for activation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 7 and November 7, 2026 overviews describe Multibanco (`multibanco`) as a single-use EUR voucher for customers in Portugal. Eligible merchants are in 33 listed European and US locations, including Gibraltar. The customer pays by bank transfer outside checkout, via online banking or ATM. The documented payment range is EUR 0.50–99,999, with delayed confirmation and standard payout timing.

## Customer payment and fulfillment

1. The November walkthrough shows the customer choosing Multibanco and providing an email address. Stripe displays the voucher's entity, reference, amount and expiry seven days after creation. Checkout can optionally email the voucher instructions.
2. While awaiting payment, the PaymentIntent is `requires_action`. The customer pays outside checkout and Multibanco does not redirect back after payment. The May Checkout guide's redirect to `hosted_voucher_url` displays payment instructions after the checkout form is submitted. The deprecated Sources API separately describes returning to `redirect[return_url]` even when the customer hasn't sent funds.
3. Payment confirmation can take several days, particularly over weekends. Separately, after voucher expiry, the November overview says the PaymentIntent can remain in `processing` for up to four days while Stripe waits for delayed notifications. Stripe confirms successful payments asynchronously as `succeeded`. Fulfill after verified success. Voucher display, a customer's funds-sent confirmation, processing and standard payout are distinct.
4. The May [[source-stripe-multibanco-accept-payment|acceptance guide]] documents `payment_intent.processing` on expiry, `requires_payment_method` with `payment_intent.payment_failed` if the payment does not complete during the buffer, and automatic initiation of a refund for funds received after the buffer. Its separate November acceptance capture links Checkout, Direct API, iOS and Android variants. Their bodies are outside that capture.

## Refunds and disputes

> [!warning] Contradiction
> The legacy Sources guide specified a 180-day refund window, while the separate Multibanco guide recorded 365 days in May and 456 days in November. The evidence does not reconcile their applicability to individual charges. See [[source-stripe-sources-multibanco]] for the November 7, 2026 evidence.

- **Submission window.** The May overview gives 365 days from the original payment. The November overview gives 456 days and says submission cannot be canceled. Both document full and partial refunds from the Dashboard or Refunds API, with funds typically reaching the customer's bank account within one day depending on the bank. The captures leave any retroactive application of the longer window unspecified.
- **Final status.** Read the final status in the Dashboard refund entry, on the retrieved Refund object's `status` field, or from a `refund.updated` or `refund.failed` event after verifying the event signature. If the refund status is `succeeded`, share `destination_details.multibanco.reference` if available. If it is `failed`, Stripe returns the amount to the merchant's Stripe balance and the merchant must refund the customer another way.
- **Dispute scope.** The overviews describe no Multibanco dispute process that can result in a chargeback withdrawing funds from the merchant's Stripe account.

## Enablement, product support and Connect

- The November overview describes instant provisional access and possible review after activation. Multibanco adds no extra website requirement beyond Stripe account activation. Stripe Support can receive capability appeals. Enable Multibanco in Dashboard Payment methods for Stripe front-end products; Stripe selects the relevant methods for eligible customers.
- The November overview lists full-page and embedded Checkout, Payment Links, Payment Element, in-app payments, Billing/Invoicing, Radar and Connect. It excludes Express Checkout Element, Payment Method Messaging Element, Managed Payments, Customer Portal and Terminal. The named APIs are Checkout Sessions and PaymentIntents. It excludes SetupIntents, PaymentIntents with `setup_future_usage`, off-session payments and manual capture.
- In the May overview and November [[source-stripe-vouchers|vouchers matrix]], invoices and subscriptions support `send_invoice` only. The November method overview separately marks recurring payments unsupported. The customer pays each voucher.
- May describes direct charges, destination charges, and separate charges and transfers. Connected accounts using the standard Stripe Dashboard can enable the method in Payment methods. For connected accounts with Express Dashboard or no Stripe-hosted Dashboard, November directs platforms to request `multibanco_payments` and verify that it is `active` before accepting the method.
- In November, a payment-level `statement_descriptor` can be set. Otherwise Stripe uses the account-level descriptor. For Connect, direct charges and charges using `on_behalf_of` use the connected account's descriptor. Destination and separate charges and transfers without `on_behalf_of` use the platform's descriptor. The display varies by bank.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-mutlibanco-support-2026-11-07]] — Acacia Billing Multibanco support.

## Related

- [[stripe]]
- [[stripe-vouchers]]
- [[source-stripe-multibanco-accept-payment]] — dated voucher creation, display, expiry and state transitions

## Raw Sources

- [[raw/stripe-payments-multibanco-2026-12-29|December 29, 2026 · Multibanco payments]]

- [[raw/stripe-payments-multibanco-2026-11-07|November 7, 2026 full Multibanco overview]] — 151 lines. Eligibility and limits at 9–67, refund and dispute flow at 68–88, product and API support at 90–116, customer lifecycle at 117–137, and descriptor and activation at 139–151.
- [[raw/stripe-multibanco-2025|May 7, 2026 full Multibanco overview]] — 199 lines. Refunds at 173–179, Billing and Connect at 181–199. The original capture preparation fixed `*invoices*` ×1 and `*subscriptions*` ×1 and downloaded seven SVG flow diagrams to `raw/assets/`.
