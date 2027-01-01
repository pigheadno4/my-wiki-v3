---
title: "Stripe: Affirm Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/affirm"
raw_files:
  - "stripe-payments-affirm-2026-12-29.md"
  - "stripe-changelog-basil-2025-04-30-affirm-send-invoice-2026-11-07.md"
  - "stripe-payments-affirm-2026-11-07.md"
  - "stripe-affirm-2025.md"
tags: [stripe, bnpl, affirm, buy-now-pay-later, installments, connect, disputes]
---

## December 29, 2026 · Affirm payments

Stripe’s December 29, 2026 guide distinguishes Affirm financing for direct businesses and platforms. For domestic, single-use B2C payments, check the business country, merchant category code and applicable financing table before presenting an offer.

- US and Canadian businesses share an MCC table. The UK has a separate private-preview table that restricts additional codes, including doctors and pharmacies. Prohibited codes exclude use. Restricted codes require additional information at account creation. Activation is immediate subject to review, and the business must provide a public website with prices in the customer’s local currency.
- Direct businesses have Standard and Enhanced tables. The platform table lists only Standard, with Pay in 4 (Pay in 3 in the UK) and interest-bearing monthly installments of 100–30,000, depending on term. Amounts use USD, CAD or GBP by market. Affirm determines terms and ranges. Connected accounts and platforms cannot use the documented Dashboard package controls.
- For dispute deadlines, read `evidence_details.due_by` on the Dispute. Submit uploaded file IDs in `evidence` when updating the dispute. For refund notifications, verify webhook signatures and check the Refund’s `status`. A failed refund requires another refund method.

> [!warning] Contradiction
> The December country tables show Pay in 4 or UK Pay in 3 through 500, while the financing tables stop at 499.99 for direct businesses and 249.99 for platforms. US Pay in 30 ends at 50 in the overview and 49.99 in the direct-business table. Do not promise an offer from the country table alone. December also explicitly excludes Subscriptions despite the earlier wiki’s April 2025 Basil `send_invoice` subscription entry. The overview does not resolve that historical discrepancy.

On November 7, 2026, Stripe supplied one MCC list and organized financing by package, expressly excluding platforms from Pay in 30 and monthly 0% APR plans (lines 42–163, 212–260). On December 29, 2026, it splits MCCs by business country and financing by business type, specifies the lower platform installment threshold and explicitly includes UK Pay in 3 in both direct packages (lines 41–284, 333–357). November named `evidence_due_by` and described updating dispute evidence (lines 330–344). December names `evidence_details.due_by` and the `evidence` update parameter (lines 432–449). This corrects the earlier wiki’s deadline lookup without establishing an API migration. December adds refund webhook signature verification and optional IP allowlisting (November lines 307–311, December lines 404–413). November marked Billing unsupported and listed off-session payments as unsupported. December separates unsupported Subscriptions from supported Invoicing and Customer Portal and still marks off-session payments unsupported with a private-preview label (November lines 366–380, December lines 471–487).

Evidence — [[raw/stripe-payments-affirm-2026-12-29|Affirm payments, December 29]] · December 29, 2026 — Account eligibility lines 18–48 and 157–284, Payment support and Payment options lines 298–331, Direct businesses and Platforms lines 339–357, Tracking refunds lines 404–413, Dispute notifications and Responding to disputes lines 424–449.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

[[stripe]] describes Affirm as a single-use, domestic B2C buy now, pay later method. The customer chooses Affirm, is redirected to Affirm's site or installed mobile app, selects a repayment plan, and authorizes it within 12 hours; Affirm collects the installments. After payment acceptance, Stripe says it makes the order amount less fees available to the business upfront. The November capture separately labels access **instant provisional**, confirmation **immediate**, and settlement **up to T+2**. A redirect, plan choice, or return to the merchant site alone does not establish a succeeded PaymentIntent, merchant access, or settlement. See [[stripe-bnpl]].

## Geography and eligibility

- **2026-05-06 capture**: US and Canada customer and business locations, with USD or CAD presentment.
- **2026-11-07 capture**: US/CA remain listed; GB business and customer locations and GBP presentment are marked **private preview**, not general availability. The business and customer must be in the same country; cross-border transactions are excluded. The November account matrix permits merchant and platform/marketplace account types but excludes B2B.
- The November guide says an account might undergo review after activation and requires a publicly accessible website displaying customer-local-currency prices. Its MCC table distinguishes **prohibited** codes from **restricted** codes requiring additional account information. The older broad category list also names B2B services, home improvement, titled goods/auto loans, professional services, NFTs, and pre-orders; healthcare has additional requirements. Use the actual MCC and account review, not the category label alone, to assess a particular merchant.
- Dynamic payment methods on Payment Element or Checkout Session filter country by shipping-address country first, then geocoded client IP. With explicit `payment_method_types`, the integration must present Affirm only to eligible customers or use dynamic payment methods. Display or configuration does not prove a buyer's loan approval.

## Payment options and financing

- **US (November)**: Pay in 30, USD 35–50 in the payment-options table (the package table caps its row at USD 49.99); Pay in 4, USD 50–500; monthly installments, USD 100–30,000 and up to 36 months.
- **CA (November)**: Pay in 4, CAD 50–500; monthly installments, CAD 100–30,000.
- **GB private preview (November)**: Pay in 3, GBP 50–500; monthly installments, GBP 100–30,000. The Standard package table lists UK Pay in 3 rows, while Enhanced does not; do not infer an Enhanced UK Pay in 3 option from the overview.
- Standard is the default financing package; Enhanced adds listed 0% APR monthly tiers. Affirm sets term and cart ranges, which can change at its discretion, and rates can be 10–36% APR subject to eligibility. Businesses with Dashboard access can view or change packages, except connected accounts and platforms. The captures exclude platforms from **Pay in 30 and monthly 0% APR plans**; they list Pay in 4 as 0% APR, so the exclusion is not every 0% plan.

## Product and transaction boundaries

The November support matrix lists full-page Checkout, Payment Links, embedded form, Payment Element, Payment Method Messaging Element, in-app payments, Connect, Invoicing, Customer Portal, Terminal, Checkout Sessions, and PaymentIntents. It excludes Express Checkout Element, Billing, Managed Payments, Radar, SetupIntents, PaymentIntents with `setup_future_usage`, and off-session payments. The capabilities matrix says **no recurring payments**; Invoicing or Customer Portal checkmarks do not imply subscriptions. The May guide specifically excludes Checkout subscription/setup modes and subscription invoices.

Manual capture is listed, while partial, multi, and over-capture are excluded. Extended, flexible extended, incremental, decremental, and re-authorizations are also excluded in the November matrix. Full and partial refunds are supported; partial disputes are not.

### April 2025 Basil Affirm on the Hosted Invoice Page

The April 30 changelog pins `Stripe-Version: 2025-04-30.basil` and documents Affirm on the Hosted Invoice Page for Invoices and Subscriptions with `collection_method=send_invoice`. For dynamic payment methods, enable Affirm in Dashboard payment method settings. With an explicit list, include `affirm` in `payment_settings.payment_method_types` when creating the Invoice or Subscription. The REST row also lists Update inputs and both response objects. SDK change tables vary and mark Ruby and .NET unaffected (changelog raw lines 9–21, 23–59 and 63–70).

> [!warning] Dated invoice and subscription support differs
> The April 2025 release names Subscription and Invoice `send_invoice` use. The May 6, 2026 Affirm overview expressly excludes subscription invoices (May Affirm raw lines 63–75). The separate November 7, 2026 [[source-stripe-payment-method-support#Product and Checkout mode|product support matrix]] marks Affirm Subscriptions Unsupported and Invoicing Supported only for `send_invoice` (November support raw lines 124–140). These captures leave the reason for the difference and current account eligibility unresolved. The April note gives no evidence of automatic recurring charges.

See [[source-stripe-invoicing-link#Invoice-Specific Payment Methods|Invoice-specific payment methods]] for the separate controls and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Refunds

Both captures permit submitting full or partial refunds within **120 days of the original payment** through Dashboard or Refunds API. The November guide says processing is asynchronous and takes up to two days; refunds cannot be canceled. Check the Refund object's `status` or Dashboard, and use final `refund.updated` or `refund.failed` events. A failed refund returns the amount to the Stripe balance and requires another customer-refund method. Submission or `pending` is not success.

The November guide says a refund cancels remaining scheduled payments and returns amounts the customer already paid, less interest paid. The May guide instead says Affirm **pauses** the customer plan after initiation. Preserve this as a dated wording difference rather than equating the downstream states. May alone also states multiple partial refunds are possible, processing fees are not credited back, and an active dispute blocks refund creation; these are May-dated details not revalidated by omission in November.

## Disputes and fraud

> [!warning] Dated dispute-timing conflict
> The May capture says customers have **no filing time limit**, Stripe withholds the disputed amount for resolution of up to **30 calendar days from creation**, and Affirm decides within **15 days of evidence submission**. The November capture instead says customers have **120 calendar days from purchase** to file and Affirm issues a decision within **60 calendar days of dispute creation**. The merchant evidence deadline is **15 calendar days from dispute opening/creation** in both. Use the November statement as the newer captured overview; keep the May terms visible as historical claims rather than treating the two timelines as compatible.

On a November-documented dispute, Stripe immediately withholds the disputed amount. Affirm can receive multiple disputes for one payment; each is an independent object requiring its own response and counted in metrics. Email, Dashboard, and `charge.dispute.created` notify the business. The Dashboard and Dispute `reason` and `evidence_due_by` fields identify reason and deadline. In Dashboard, **Needs response → Counter dispute** submits evidence or **Accept dispute** accepts loss; the Disputes API can submit evidence using Files API IDs. A merchant win returns the disputed amount to the Stripe balance; a customer win makes the balance charge permanent. These are documented outcomes, not a guarantee that submitted evidence wins.

The guide says customers authenticate in their Affirm account and Affirm covers losses from **customer fraud**. Stripe may ask the business on Affirm's behalf to stop or pause shipment before losses occur; comply promptly with that request. This is not a blanket protection for all dispute reasons.

## Connect and transaction identity

The **May guide** specifies direct charges, destination charges, and separate charges and transfers. Platforms must enable Affirm and request the connected account's `affirm_payments` capability; correct connected-account MCC matters, and charge type can affect the merchant name displayed at Affirm redirect and merchant-of-record identity. November's generic Connect checkmark does not independently renew those specific configuration claims.

The **November guide** says the customer's bank statement shows Affirm plus a merchant identifier derived from business information or the configured descriptor suffix. Set a custom descriptor on the PaymentIntent before confirmation if desired. After payment completion, expand `latest_charge` on the PaymentIntent; `latest_charge.payment_method_details.affirm.transaction_id` is the Affirm transaction ID for customer support. The identifier is post-completion data, not evidence that a redirect or browser return succeeded.

- [[raw/stripe-changelog-acacia-2024-09-30-affirm-transaction-id-dashboard-2026-11-07]] — Acacia archived Affirm transaction identifier scope.

## Raw Sources

- [[raw/stripe-payments-affirm-2026-12-29|December 29, 2026 · Affirm payments]]

- [[raw/stripe-changelog-basil-2025-04-30-affirm-send-invoice-2026-11-07|April 30, 2025 Basil Affirm hosted invoice changelog]]
- [[raw/stripe-payments-affirm-2026-11-07|2026-11-07 Affirm overview]] — full newer page capture (426 lines).
- [[raw/stripe-affirm-2025|2026-05-06 Affirm overview]] — prior full page capture (242 lines); historical terms retained, including the original summary's italic-markup normalization and MP4 link note.
