---
title: "Stripe: Pay by Bank Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/pay-by-bank"
raw_files:
  - "stripe-payments-pay-by-bank-2026-12-29.md"
  - "stripe-changelog-acacia-2025-01-27-pay-by-bank-lpm-2026-11-07.md"
  - "stripe-payments-pay-by-bank-2026-11-07.md"
  - "stripe-pay-by-bank-2025.md"
tags: [stripe, real-time-payments, pay-by-bank, open-banking, uk, europe, eur, gbp, connect]
---

## December 29, 2026 · Pay by Bank payments

Stripe’s December 29 guide adds Hong Kong and Japan to the business locations for accepting Pay by Bank and expands the documented integration options for its recurring private preview. Customers authorize a single bank payment, while the recurring preview pairs that first payment with a Bacs Direct Debit mandate for later payments.

- Check the customer’s bank account country separately from the Stripe business location. UK accounts pay in GBP and Finnish and Irish accounts pay in EUR. Belgian, French and German accounts require private-preview access and pay in EUR. The default GBP range is £0.50–£10,000. Contact Stripe support for larger payments.
- Sign in to request recurring preview access. The preview lists Checkout and Subscriptions separately. The general product table still excludes Checkout subscription mode and Express Checkout Element. The preview does not explicitly lift either exclusion.

On 2026-11-07, Stripe listed 35 business locations and described the recurring private preview for Elements and the `Payment Intents API` (lines 65–103, 266–277). On 2026-12-29, the list grew to 37 with HK and JP, and the preview also named Checkout, Invoicing, Subscriptions, Payment Links and the `Setup Intents API` (lines 65–105, 268–281). Customer bank markets, currencies and the general Checkout and Express Checkout Element exclusions stayed the same (2026-11-07 lines 17–27, 105–117 and 2026-12-29 lines 17–27, 107–119).

Evidence — [[raw/stripe-payments-pay-by-bank-2026-12-29|Pay by Bank payments, December 29]] · 2026-12-29 lines 9–27, 63–119, 133–135, 241–248 and 262–281.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 6 and November 7, 2026 method overviews describe Pay by Bank (`pay_by_bank`) as a single-use open-banking payment. Customers choose their bank and authorize in its app or web portal before returning to the merchant. The regular one-off path lists GBP and EUR presentment, no manual capture and standard payout timing. The default GBP range is £0.50–£10,000. Stripe directs merchants to contact support for larger amounts.

## Bank-account and business eligibility

- **May customer scope.** The overview lists Finland, France, Germany, Ireland and the UK, with France, Germany and Ireland in private preview.
- **November customer scope.** Bank accounts in Finland, Ireland and the UK are generally available. Belgium, France and Germany require private-preview access. UK bank accounts pay in GBP and accounts in the listed European countries pay in EUR. Availability depends on where the account is held and which banks the checkout provides. An account at the same bank in a different country does not qualify under that listing. The November interest-form heading names France and Germany, leaving Belgium's request route unresolved.
- **Merchant scope.** Both snapshots list the same 35 Stripe business locations (AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GB, GR, HR, HU, IE, IT, LI, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SG, SI, SK, US). This product list is separate from customer bank location, Checkout route eligibility and account activation.
- Enable Pay by Bank in Dashboard **Payment methods** for front-end products. Stripe dynamically selects relevant methods. The separate [[source-stripe-pay-by-bank-accept-payment|acceptance guide]] covers manual configuration with date and route qualifications.

## Product, API and recurring scope

- The product overviews list Connect, Payment Links, Checkout and Elements. Both exclude Checkout subscription mode and Express Checkout Element. The May method overview also excludes Mobile Payment Element. The November method overview omits that exclusion. The separate [[source-stripe-real-time-payments|real-time methods matrix]] changes the Mobile Payment Element cell from unsupported in May to supported in November. Neither the matrix nor the [[source-stripe-pay-by-bank-accept-payment|November acceptance selector]] establishes an SDK version or individual account eligibility.
- The May method overview lists recurring payments as unsupported. The November overview separately describes a request-access **private preview** for Elements with the Payment Intents API. It combines an initial Pay by Bank payment with a Bacs Direct Debit mandate for subsequent payments. For this preview, the guide describes immediate initial confirmation and an initial payout within three business days. It describes the strongly authenticated initial payment as non-disputable and says the preview verifies account ownership and the account holder’s name immediately. These are preview claims for the initial Pay by Bank step. The one-off product and subsequent Bacs debits have separate terms.
- In the separate November real-time matrix, Pay by Bank supports Invoicing and Subscriptions via `send_invoice` and does not support Setup Intents or Payment Intents `setup_future_usage`. The [Clover Billing changelog](https://docs.stripe.com/changelog/clover/2026-02-25/billing-api-pay-by-bank) adds the `pay_by_bank` enum to Billing operations, with REST examples on `2026-02-25.clover` and a separate preview reference for quotes. Enum availability establishes neither automatic collection on a one-off Pay by Bank method nor access to the Bacs-backed preview.

- [[raw/stripe-changelog-clover-2026-02-25-billing-api-pay-by-bank-2026-11-07]] — 2026-02-25.clover reference. Dated Billing Pay by Bank payment settings and named quote preview scope.

### January 2025 Acacia Pay by Bank API support

The `2025-01-27.acacia` changelog introduces Pay by Bank as a single-use local payment method. The buyer selects a bank and approves the payment through the bank’s app or portal. Stripe describes dynamic payment methods and Payment Intents as integration routes. See the separate [[source-stripe-pay-by-bank-accept-payment|acceptance guide]] and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]]. (Changelog raw lines 5–15 and 107–114.)

| REST surface | January 2025 change |
| --- | --- |
| Charge and Checkout Session | Adds `pay_by_bank` to `Charge.payment_method_details`. Checkout Session Create adds `payment_method_options.pay_by_bank` and the `pay_by_bank` entry in `payment_method_types[]`. |
| PaymentIntent and ConfirmationToken | PaymentIntent Create, Update and Confirm gain `pay_by_bank` under `payment_method_data` and `payment_method_options`, and the PaymentIntent object gains the corresponding options. ConfirmationToken adds the method to `payment_method_preview` and Test Create `payment_method_data`. The REST rows separately list the applicable `type` enums. |
| PaymentMethod, PaymentMethodConfiguration and Payment Link | PaymentMethod and PaymentMethodConfiguration list the field for Create, Update and Object. `pay_by_bank` enters PaymentMethod Create and Object `type`, the PaymentMethod and Customer PaymentMethods List type filters, and Payment Link Create, Update and Object `payment_method_types[]`. |
| SetupIntent | Create, Update and Confirm list `payment_method_data.pay_by_bank` and `payment_method_data.type=pay_by_bank`. These are schema additions. The changelog describes the method as single-use and provides no reusable SetupIntent flow. See the separately dated recurring and preview scope above. |
| Accounts v1 | Adds the exact Connect capability `pay_by_bank_payments` to Account Create, Update and Object `capabilities`. |

These rows summarize the January REST change tables. The language-specific SDK tables list their own binding scopes. (Changelog raw lines 19–103.)

## Notification, transfer and refund outcomes

- **Timing disagreement.** The May 6 [[source-stripe-pay-by-bank-accept-payment|acceptance guide]] describes immediate notification of Pay by Bank success or failure. The April 20 [[source-stripe-checkout-dashboard-payment-methods|Dashboard-managed Checkout migration guide]] lists Pay by Bank among delayed notifications and advises waiting for success or failure when Checkout completion records authorization. Its 2–14 day illustration is generic. Keep bank authorization, browser return, verified success, available funds and merchant payout separate.
- **Late bank funds.** November says an authorized payment can fail with `payment_method_provider_timeout` if the bank funds miss the expected settlement window. Stripe automatically returns funds that arrive after the failure. That return is separate from a merchant-initiated refund or payout.
- **Refunds.** Both captures allow full or partial refunds to the original bank account for up to 730 days. Stripe charges no refund fee and does not return the original processing fee. Check the Refund object and `refund.updated` or `refund.failed` for `succeeded` or `failed`. Failure returns the amount to the Stripe balance and requires arranging an alternative refund.
- **Disputes.** May broadly describes no chargeback process. November specifies that ordinary inadequate-goods or services claims do not lead to a chargeback debiting the Stripe account through this process. The wording gives no general guarantee against all recourse and does not scope later Bacs debits.

## Connect

Both overviews list direct charges, destination charges, and separate charges and transfers. Connected accounts using the Stripe Dashboard can enable the method in Payment methods. For Express or non-Stripe-hosted dashboards, request `pay_by_bank_payments` through the Capabilities API. Check the Accounts API or account webhooks for `capabilities.pay_by_bank_payments` set to `active`. A capability request is separate from approval and activation.

## Detail locators

- November raw lines 17–27, 61–117 and 119–217 cover geography, business locations, preview and the country-specific bank directory. Lines 219–246 cover the customer flow and front-end enablement.
- November raw lines 248–277 cover the Refund object, dispute scope, late transfer and the separate Bacs-backed preview. Lines 279–293 cover Connect charge types and capability.
- May raw lines 14–54, 56–108 and 131–166 cover the historical availability, mobile and recurring exclusions, enablement, refunds and Connect.
- The April Dashboard-managed Checkout raw lines 66–84 and May acceptance raw lines 12 and 139 give the different notification statements. The separate November real-time matrix lines 25–40 and Clover Billing changelog lines 7–23 and 63–74 give product, API and version scope.

## Related

- [[stripe]] — Stripe company and source routes.
- [[stripe-real-time-payments]] — Pay by Bank and other real-time methods.
- [[source-stripe-pay-by-bank-accept-payment]] — May implementation and November variant selector.

## Raw Sources

- [[raw/stripe-payments-pay-by-bank-2026-12-29|December 29, 2026 · Pay by Bank payments]]

- [[raw/stripe-changelog-acacia-2025-01-27-pay-by-bank-lpm-2026-11-07|January 2025 Acacia Pay by Bank API support changelog]]
- [[raw/stripe-payments-pay-by-bank-2026-11-07|Pay by Bank overview captured 2026-11-07]] — full overview with country-specific bank list, timeout, recurring preview and Connect.
- [[raw/stripe-pay-by-bank-2025|Pay by Bank overview captured 2026-05-06]] — verbatim webpage content (166 lines); fixed `*webhook*` ×1; 6 SVG flow diagrams downloaded to assets/
