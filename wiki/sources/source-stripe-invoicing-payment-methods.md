---
title: "Stripe Invoicing Payment Methods"
type: source
date_ingested: 2026-12-12
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/invoicing/payment-methods"
raw_files:
  - "stripe-invoicing-payment-methods-2026-12-29.md"
  - stripe-invoicing-payment-methods-2026-11-07.md
tags:
  - stripe
  - invoicing
  - payment-methods
---

## December 29, 2026 · Payment methods

Stripe’s December 29, 2026 Invoicing guide allows bank transfer as a default for USD and GBP invoices and requires `send_invoice` for WeChat Pay. It also adds Hong Kong and Japan to the listed business locations for BLIK.

- Stripe automatically skips enabled methods whose restrictions apply to the invoice. Check currency, business location, amount and collection method before choosing defaults.
- When overriding `payment_settings.payment_method_types`, include the type of any default payment method configured on the associated customer-configured Account, Customer or Subscription. Otherwise, payment fails.
- If restrictions exclude every automatic choice or a manually selected method, Stripe sends `invoice.finalization_failed`. Inspect `last_finalization_error` and update `payment_settings` to include at least one valid method.

On November 7, 2026, bank transfer was limited to individual invoices, BLIK omitted Hong Kong and Japan from its business locations, and WeChat Pay listed no limitations (lines 23, 26 and 48). On December 29, 2026, bank transfer can be a default for USD and GBP only, BLIK adds both locations, and WeChat Pay requires `send_invoice` (lines 23, 26 and 48). Bank transfer and BLIK still require `send_invoice`. The revised curl example retains the same payment method types and override guidance (November 7, lines 78–89 and December 29, lines 78–87).

Evidence — [[raw/stripe-invoicing-payment-methods-2026-12-29|Payment methods, December 29]] · Supported payment methods, lines 15–48, especially bank transfer at 23, BLIK at 26 and WeChat Pay at 48. See lines 9 and 56–68 for defaults and lines 78–96 for overrides and finalization errors.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

This November 7, 2026 Stripe Docs capture describes how Stripe selects payment methods that are eligible for an invoice, how Dashboard and Connect settings affect defaults, and how invoice overrides can affect payment or finalization.

## November 2026 Invoicing payment method support

Stripe uses invoice template defaults to select methods automatically and skips methods whose limitations apply to the invoice, such as limits based on currency or amount. The dated table lists support by method, currency, business location, and limitations. [Dated capture, lines 7–48](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L7-L48)

- The rows for Affirm, Afterpay/Clearpay, bank transfer, and Klarna specify individual invoices and the `send_invoice` collection method. [Dated capture, lines 18–23 and 35](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L18-L35)
- BLIK (PLN), Crypto, Konbini, MB WAY, Multibanco, PayNow, and PromptPay have a `send_invoice` requirement in their respective rows. The table also gives each method’s other restrictions. [Dated capture, lines 26–44](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L26-L44)

The corresponding November 2026 cross-product matrix, summarized in [[source-stripe-payment-method-support#Product and Checkout mode|Stripe payment method support]], lists BLIK as supported for Invoicing without specifying collection mode and labels Afterpay/Clearpay for Invoicing as private preview. Use the invoice-specific table for its documented collection-mode restrictions. See [[source-stripe-invoicing-link#Invoice-Specific Payment Methods|Link with Invoicing]] for the Link-specific route and [[source-stripe-subscriptions-payment-methods-setting#Ineligible types and possible errors|subscription payment method settings]] for subscription eligibility errors.

## Dashboard and Connect defaults

Set invoice defaults in Dashboard **Invoice settings** and save the selection. A Connect platform can enable the Stripe **Default** configuration in the Dashboard or create a custom configuration for dynamic payment methods. The platform can also manage payment methods for individual connected accounts through the Payment Method Configuration API. Connected accounts can still enable and disable individual methods after the platform enables the default. [Dated capture, lines 50–68](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L50-L68)

An unpaid invoice becomes overdue after its due date. Stripe sends reminders by default, and the Dashboard lets users disable automatic collection once an invoice is past due. [Dated capture, lines 70–72](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L70-L72)

## Invoice overrides and finalization failures

Set `payment_settings.payment_method_types` to override the methods on an individual invoice. If an Account (when Accounts v2 is used for customer configuration), Customer, or Subscription has a default PaymentMethod, include its type in the override or the payment fails. [Dated capture, lines 74–89](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L74-L89)

Invoice finalization can fail when every automatically selected method is restricted or a manually selected method is restricted. Stripe sends `invoice.finalization_failed`. Inspect `last_finalization_error` and update `payment_settings` to include at least one valid method. Some methods also expose `payment_method_options`. See [[source-stripe-api-invoices#Invoice events|Stripe Invoices API events]] for the generic event and field. [Dated capture, lines 91–102](../../raw/stripe-invoicing-payment-methods-2026-11-07.md#L91-L102)

## Related

- [[stripe]]
- [[stripe-subscriptions-invoices]]
- [[stripe-index#Sources|Stripe sources]]

## Raw Sources

- [[raw/stripe-invoicing-payment-methods-2026-12-29|December 29, 2026 · Payment methods]]

- [[raw/stripe-invoicing-payment-methods-2026-11-07|Stripe Invoicing payment methods, November 7, 2026]]
