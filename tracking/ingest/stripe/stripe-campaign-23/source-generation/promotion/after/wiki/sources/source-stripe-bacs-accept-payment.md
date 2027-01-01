---
title: "Stripe: Accept Bacs Direct Debit Payments"
type: source
date_ingested: 2026-05-02
date_updated: 2026-11-15
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bacs-debit/accept-a-payment"
raw_files:
  - "stripe-bacs-accept-payment-2025.md"
tags: [stripe, bacs, bank-debit, uk, gbp, checkout, elements, payment-element, webhooks, mandates]
---

## Summary

The May 2, 2026 full guide describes UK-bank-account Bacs Direct Debit payments in GBP through Checkout and web Elements with a PaymentIntent. It covers mandate acknowledgement, delayed payment-state webhooks, sandbox test accounts, failure codes, optional target dates, and mandate reference prefixes. The November 7, 2026 capture at the same canonical URL is only a Checkout/Elements variant index; it does not verify the current variant bodies or renew the May requirements and outcomes.

## Capture boundary

All operational details below come from the May 2, 2026 full capture. Its Checkout section states that UK Stripe users can use payment-mode Checkout for Bacs Direct Debit; its Elements section uses a PaymentIntent to track the payment. The new November index links to two variant URLs but contains no current setup, API-version, mandate, success, failure, or settlement detail. The May examples are dated documentation, not evidence of account eligibility or a completed debit.

## Key Details

### Checkout path (May 2, 2026)

1. Create a Product and GBP Price, or an ad-hoc Price at Session creation using an existing Product when the price is determined at checkout. The captured manually configured example is for UK Stripe users; the guide also points to dynamic payment methods.
2. Have the client call a server endpoint to create a payment-mode Checkout Session. The example sets `payment_method_types: ['bacs_debit']`. Its `payment_intent_data.setup_future_usage: 'off_session'` belongs to the **optional save-for-later** example, not every Bacs payment.
3. Handle three Checkout events: `checkout.session.completed` means the customer authorized the debit and payment can still be pending; `checkout.session.async_payment_succeeded` reports later payment success and is the guide's fulfillment trigger; `checkout.session.async_payment_failed` calls for contacting the customer to request a new order. The guide says the underlying PaymentIntent moves from `processing` to `succeeded` when payment succeeds.
4. Do not use `success_url` or a browser redirect as payment evidence. Direct navigation to the URL and closing the browser before redirect both break that inference. The Checkout passage says funds typically become available in three business days, while the Elements section gives a different dated timing description; neither is a universal or guaranteed settlement time.
5. Optional Checkout `payment_method_options.bacs_debit.target_date`: 3–15 days from the current date, best effort, shifted to the next available business day for a weekend, holiday, or fewer than three business days' lead time. Actual bank processing can vary.

### Elements path (May 2, 2026)

1. Create or retrieve a Customer to associate a bank account for future reuse. The guide also shows a customer-configured Account path under Accounts v2; at capture time this API was generally available to Connect users, in public preview for other Stripe users, and required a preview version for preview participants. `customer_account` is therefore a qualified alternative, not a blanket access claim.
2. Collect payment details and the customer's required Bacs mandate acknowledgement in the web Payment Element. The guide uses Stripe.js directly from `js.stripe.com` and requires HTTPS for live checkout; its HTML+JS and React examples are dated UI examples.
3. Have the server choose the GBP amount and create a PaymentIntent with `customer` or qualified `customer_account`. The manual-list examples set `payment_method_types: ['bacs_debit']`; Dashboard-controlled examples use configured methods. The client runs `elements.submit()`, obtains the PaymentIntent client secret, and calls `stripe.confirmPayment` with a `return_url`.
4. Handle `payment_intent.succeeded` to confirm payment success; the guide also recommends `payment_intent.processing` and `payment_intent.payment_failed`. Intent creation, client confirmation, and return-page arrival do not prove success or available funds. The Elements section describes four business days to confirm with an existing mandate and seven with a new mandate, plus a standard-settlement table of T+3 success and T+4 available from submission, subject to business-day/cutoff timing. A bank failure can arrive after a marked success and become a dispute.

### Sandbox test accounts (sort code `108800`, May 2, 2026)

These are synthetic sandbox scenarios, not live timing or settlement guarantees. The May guide recommends three-minute-delay accounts to simulate the delayed live flow. Debit notification emails are not sent in sandboxes; test success can also be followed by a dispute.

| Account | Token | Behavior |
| --- | --- | --- |
| `00012345` | `pm_bacsDebit_success` | Transitions from `processing` to `succeeded`; no immediate duration specified |
| `90012345` | `pm_bacsDebit_successDelayed` | Succeeds after 3 min |
| `33333335` | `pm_bacsDebit_debitNotAuthorized` | Fails immediately; mandate → inactive |
| `93333335` | `pm_bacsDebit_debitNotAuthorizedDelayed` | Fails after 3 min; mandate → inactive |
| `22222227` | `pm_bacsDebit_insufficientFunds` | Fails; mandate stays active |
| `92222227` | `pm_bacsDebit_insufficientFundsDelayed` | Fails after 3 min; mandate stays active |
| `55555559` | `pm_bacsDebit_dispute` | Succeeds then dispute created |
| `00033333` | `pm_bacsDebit_mandateRefused` | PM created; mandate → inactive |
| `00044444` | — | Setup fails immediately (invalid account) |
| `34343434` | `pm_bacsDebit_exceedsWeeklyLimit` | Fails: `charge_exceeds_source_limit` |
| `12121212` | `pm_bacsDebit_exceedsTransactionLimit` | Fails: `charge_exceeds_transaction_limit` |

### Failure codes (May 2, 2026)

The guide reads these from `charge.failure_code` and says the list can grow. Its retryability table is not an exhaustive current enum; it recommends contacting the payer before retrying a retryable PaymentIntent with the same PaymentMethod.

| Code | Retryable |
| --- | --- |
| `account_closed` | No |
| `bank_ownership_changed` | No |
| `debit_not_authorized` | No |
| `invalid_account_number` | No |
| `generic_could_not_process` | Yes |
| `insufficient_funds` | Yes |

### Mandate reference prefix (May 2, 2026)

The optional `payment_method_options.bacs_debit.mandate_options.reference_prefix` appears in PaymentIntent, SetupIntent, and Checkout Session examples for payment or setup mode. It must be at most 12 characters, **start with a number or uppercase letter**, contain only uppercase letters, numbers, spaces, or `.`, `/`, `&`, `-`, `_`, and cannot start with `DDIC` or `STRIPE`. Include a desired delimiter because Stripe adds none by default; trailing spaces are trimmed to at most one. A valid prefix yields an 18-character reference. This rule is from the May capture, not the November index.

The May Elements path also documents an optional PaymentIntent `target_date` of 3–15 days, best effort, with cancellation possible up to three business days before that date. Its Checkout target-date example does not itself establish the PaymentIntent cancellation rule.

- [[raw/stripe-changelog-acacia-2024-11-20-checkout-sessions-sepa-debit-bacs-debit-mandate-options-2026-11-07]] — 2024-11-20.acacia reference. Checkout Session SEPA and Bacs mandate-option changes.

- [[raw/stripe-changelog-acacia-2024-12-18-mandate-reference-prefix-2026-11-07]] — 2024-12-18.acacia reference. Versioned SEPA Direct Debit and Bacs Direct Debit mandate reference prefixes.

## Related

- [[stripe]] — provider
- [[stripe-bacs-direct-debit]] — Bacs Direct Debit concept, mandate and delayed-state context
- [[source-stripe-bacs-direct-debit]] — Bacs method overview and scheme context

## Raw Sources

- [[raw/stripe-bacs-accept-payment-2025|May 2, 2026 full Bacs payment guide]] — dated Checkout and Elements sections with examples, events, sandbox cases, target dates, and prefix rules.

## Related raw API references

- [[raw/stripe-payments-bacs-debit-accept-a-payment-2026-11-07|November 7, 2026 Checkout/Elements variant index]] — navigation only; linked variant bodies are not part of this evidence packet.
