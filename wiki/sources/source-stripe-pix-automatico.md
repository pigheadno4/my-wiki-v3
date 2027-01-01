---
title: "Stripe: Pix Automático"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/payments/pix/pix-automatico"
original_format: webpage
raw_files:
  - "stripe-payments-pix-pix-automatico-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-04-22-pix-recurring-payments-support-2026-11-07.md"
  - "stripe-payments-pix-pix-automatico-2026-11-07.md"
  - "stripe-pix-automatico-2025.md"
tags: [stripe, real-time-payments, pix, brazil, brl, pix-automatico, recurring, mandates, pre-debit, iof]
---

## December 29, 2026 · Pix Automático

Stripe’s Pix Automático lets customers authorize recurring charges in their banking app. IOF applies to each recurring transaction when Brazilian customers pay businesses outside Brazil.

- Customers authorize an amount and permitted billing frequency. The mandate defaults to a maximum of 400 BRL and a monthly schedule. A daily schedule causes all payments to fail. The customer pays applicable IOF by default, or the business can absorb it.
- After the merchant confirms a recurring `PaymentIntent`, Stripe triggers the bank’s pre-debit notice and waits 3 days before attempting capture. Retryable capture failures receive one retry daily for the next 3 days by default. For payments never scheduled, Stripe Billing can retry once after 1 day if enabled through Stripe Support.

On 2026-11-07, line 54 said IOF applied to each recurring transaction without specifying the parties’ locations. On 2026-12-29, line 54 explicitly limits that statement to Brazilian customers paying businesses outside Brazil. Both captures retain the same mandate authorization, notice timing, defaults and retry rules at lines 13–25, 29–43 and 64–80.

Evidence — [[raw/stripe-payments-pix-pix-automatico-2026-12-29|Pix Automático, December 29]] · 2026-12-29, Handle Brazilian consumer tax (IOF), lines 52–54. See also Pre-debit notifications, lines 37–43, Pix Automático customization, lines 64–74, and Retries, lines 76–80.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Pix Automático is [[stripe]]'s mandate-based method for collecting recurring Pix payments from customers in Brazil. The May 6 and November 7, 2026 captures document the same bank-app authorization, pre-debit notice and capture process. Merchant domicile and IOF eligibility come from the separate [[source-stripe-pix|Pix overview]].

## Mandate authorization and recurring charges

- The customer authorizes the payment amount and permitted billing cycle in their banking app. The initial flow takes the first charge when applicable. A subscription with a free trial creates the mandate without a charge. The Pix overview identifies a SetupIntent for setup alone and a PaymentIntent for an initial charge with mandate creation.
- For a later charge, the merchant confirms the recurring PaymentIntent. Stripe triggers the pre-debit notification process. The customer's bank generates and sends the notice with the exact amount and an option to cancel. Stripe waits three days before attempting automatic capture. No further merchant action is required for this sequence.
- The PaymentIntent is `processing` during the wait and retries. Confirmation typically comes three days after the notice and may take up to seven days with retries. The November diagram illustrates a September 1 initial payment, October 1 notice on the next monthly cycle, and October 4 debit.
- If the scheduled capture fails for a retryable reason such as insufficient funds or network failure, Stripe retries once daily for the next three days by default. Separately, Stripe Billing can retry once after one day if the payment was never scheduled, for example after a partner error. Contact Stripe Support to enable that Billing behavior.
- The guide describes an eventual successful or failed outcome. The November [PaymentIntent API object](https://docs.stripe.com/api/payment_intents/object#payment_intent_object-status) includes `succeeded` in its status enum. The guide uses “failed” as outcome wording and leaves the exact API failure state and webhook mapping unspecified.

## Mandate options

Configure `payment_method_options.pix.mandate_options`. Both full guide captures document these defaults.

| Field | Meaning | Default |
| --- | --- | --- |
| `reference` | Subscription name displayed in the customer's banking app at enrollment | Business display name |
| `amount` | Amount that bounds the charge under a maximum mandate or specifies the charge under a fixed mandate | 400 BRL |
| `amount_type` | `maximum` authorizes up to the amount and `fixed` authorizes the exact amount | `maximum` |
| `amount_includes_iof` | Controls whether the customer pays applicable IOF or the business absorbs it | `never` (customer pays when applicable) |
| `payment_schedule` | Permitted billing frequency. Later charges must follow the mandate's terms. | `monthly` |
| `end_date` | Mandate expiry | No expiry if omitted |
| `start_date` | Mandate start in YYYY-MM-DD, at least three days in the future | Current date plus three days |

The billing cycle defines permitted frequency. A daily `payment_schedule` causes all payments to fail. Factor potential price changes, conversion fees and customer-paid Stripe Tax into a maximum mandate amount where applicable.

### April 2026 Dahlia Pix recurring payments

The April 22, 2026 Dahlia changelog adds Pix recurring billing for customers in Brazil. The prose describes configuring mandate terms on PaymentIntent, SetupIntent, or Checkout Session creation. It names `amount`, `amount_type` (fixed or maximum), `currency`, `payment_schedule`, customer-visible `reference`, and mandate validity through `start_date` and `end_date`. The prose also points to top-level `setup_future_usage=off_session` on PaymentIntent Create, and says SetupIntent supports QR authentication.

| REST change | Surfaces |
| --- | --- |
| Adds `mandate_options` and expands `setup_future_usage` from literal `none` to `none` or `off_session` | `payment_method_options.pix` on Checkout Session Create and object, and PaymentIntent Create, Update, Confirm, and object. This row concerns the method-specific future-use field. |
| Adds `pix` options and type selection | `payment_settings.payment_method_options.pix` and the `payment_settings.payment_method_types` enum on Invoice and Subscription Create, Update, and objects. |
| Adds `pix` options and details | `payment_method_options.pix` on SetupIntent Create, Update, Confirm, and object, and `payment_method_details.pix` on Mandate and SetupAttempt objects. |
| Adds QR action and mandate readback | `SetupIntent.next_action.pix_display_qr_code`, `Mandate.multi_use.amount` and `.currency`, and `payment_method_details.pix.mandate` on Charge, PaymentAttemptRecord, and PaymentRecord. |

The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The release leaves mandate defaults, field precedence, account eligibility, and bank authorization outcomes unspecified. See [[source-stripe-pix#Pix Automático|Pix overview]], [[source-stripe-pix-save-payment-details#May setup and payment paths|the May setup paths]], [[source-stripe-pix-accept-payment#July 2025 Basil Pix Checkout future-use restriction|the earlier Basil restriction]], and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Merchant scope and IOF

The separate [[source-stripe-pix|Pix overview]] says Stripe accounts in Brazil can accept one-time Pix in BRL and that businesses outside Brazil can accept eligible recurring Pix Automático payments from customers in Brazil. Pix Automático is unavailable to businesses domiciled in Brazil. The standalone guide points to the same IOF handling as one-time Pix. The Pix overview scopes IOF to foreign-exchange transactions when Brazilian customers pay international businesses and records a 3.5% rate in the November capture, subject to change. Apply that scope to each qualifying recurring transaction.

The separate [2026-04-22.dahlia changelog entry](https://docs.stripe.com/changelog/dahlia/2026-04-22/pix-recurring-payments-support) covers versioned Pix mandate options on PaymentIntents, SetupIntents and Checkout Sessions for recurring payments from customers in Brazil.

## Related

- [[source-stripe-pix-save-payment-details]] — mandate setup and saved payment details.
- [[source-stripe-subscriptions-pix]] — Pix subscription integration.
- [[source-stripe-pix-accept-payment]] — one-time Pix acceptance.
- [[stripe-real-time-payments]] — Pix and other real-time payment methods.

## Raw Sources

- [[raw/stripe-payments-pix-pix-automatico-2026-12-29|December 29, 2026 · Pix Automático]]

- [[raw/stripe-changelog-dahlia-2026-04-22-pix-recurring-payments-support-2026-11-07|April 2026 Dahlia Pix recurring payments changelog]]
- [[raw/stripe-payments-pix-pix-automatico-2026-11-07]] — full Pix Automático guide captured 2026-11-07 (86 lines).
- [[raw/stripe-pix-automatico-2025]] — historical full guide captured 2026-05-06 (79 lines).
