---
title: "Stripe: Bancontact Payments"
type: source
date_ingested: 2026-05-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/bancontact"
raw_files:
  - "stripe-payments-bancontact-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-bancontact-off-session-payments-checkout-2026-11-07.md"
  - "stripe-payments-bancontact-2026-11-07.md"
  - "stripe-bancontact-2025.md"
tags: [stripe, bancontact, belgium, eur, bank-redirect, sepa-debit, authenticated]
---

## December 29, 2026 · Bancontact payments

Accept single-use Bancontact payments of at least 0.50 EUR from customers in Belgium. Customers authenticate by card or app within one hour, Bancontact immediately confirms success or failure, and settlement follows the standard payout schedule.

- Enable Bancontact in payment method settings for Stripe front-end products or configure it manually if you list methods yourself. For connected accounts using Express Dashboard or no Stripe-hosted Dashboard, request `bancontact_payments` and verify it is `active` before accepting payments.
- Submit full or partial refunds within 730 days of payment. Submission is irreversible. Verify webhook signatures and check Refund `status` after `refund.updated` or `refund.failed`. If `failed`, Stripe returns the funds to your balance and you must refund another way.

On 2026-11-07 the guide listed Billing and Invoicing with an unassigned `send_invoice` footnote and marked off-session payments unsupported (lines 100–116). On 2026-12-29 it attaches that restriction specifically to Subscriptions, lists Invoicing separately and adds a private preview label to the still-crossed-out off-session entry (lines 104–122). Refund tracking now explicitly directs readers to verify webhook signatures and offers optional IP allowlisting (2026-11-07 lines 74–78, 2026-12-29 lines 73–82).

Evidence — [[raw/stripe-payments-bancontact-2026-12-29|Bancontact payments, December 29]] · Lines 9–21, 35–54, 65–86, 104–122, 123–147 and 155–161

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

[[stripe]]'s Bancontact overview describes a single-use, customer-authenticated bank redirect for customers in Belgium paying in EUR with a Bancontact card or app linked to a Belgian bank account. The 2026-11-07 capture distinguishes instant provisional access, immediate payment success or failure confirmation, and settlement on the standard payout schedule. Neither authentication nor the browser return alone establishes settlement. See [[stripe-bancontact]] and [[stripe-bank-redirects]].

## Key takeaways

> [!warning] Contradiction
> The legacy Bancontact Sources guide specified a 1 EUR minimum and 180 days for refunds, while the November Bancontact overview specified 0.50 EUR and 730 days. Live applicability remains undetermined. See [[source-stripe-sources-bancontact]] for the November 7, 2026 evidence.

- **Eligibility and limits (2026-11-07):** Belgian customer location, EUR presentment, domestic or cross-border payments, and a 0.50 EUR minimum. The page lists supported merchant and Connect business locations and B2B/B2C models; it warns that accounts can be reviewed after activation. Listed countries do not establish an individual account's eligibility.
- **Refunds (2026-11-07):** Full or partial refunds may be submitted within 730 days/two years of the original payment, through the Dashboard or Refunds API. This replaces the 180-day limit stated by the 2026-05-03 capture. Submission cannot be canceled and is not proof of completion. Bancontact refunds are separate bank credits, not reversals; funds typically reach the bank in 2–5 days, varying by bank. Check Refund `status` or final `refund.updated`/`refund.failed` events. On failure, Stripe returns funds to the Stripe balance and the customer must be refunded another way. A refund reference may be shared after `succeeded`, if available.
- **Disputes and capture:** The page says Bancontact does not support the standard dispute/chargeback process; customers who contact their bank are directed to the merchant, who can refund. Manual, partial, multi- and over-capture are unsupported.
- **Products and APIs (2026-11-07):** Full-page Checkout, Payment Links, embedded form, Payment Element and in-app payments are listed, as are Checkout Sessions and Payment Intents. Express Checkout Element, Customer Portal, Terminal, off-session Bancontact payments, native recurring payments, PaymentIntents with `setup_future_usage`, and SetupIntents are marked unsupported. Billing and Invoicing are marked supported with a `send_invoice`-only collection-method footnote. The May capture listed Invoicing as invite-only; the new matrix does not establish when or for whom that gate changed.
- **Customer and Connect flow (2026-11-07):** The customer selects Bancontact, is redirected, pays by card or app/QR, authenticates within one hour, sees an immediate success/failure result, and is described as automatically returning to the merchant page. The May diagrams called merchant return optional; do not make return a payment-proof or universal guarantee. For connected accounts using Express or no Stripe-hosted Dashboard, request `bancontact_payments` and check that the capability is `active` before accepting payments. Enabling the method alone is not charge success.

## Dated setup boundary

The May overview called recurring payments possible through [[stripe-sepa-debit]], and separate May [[source-stripe-bancontact-set-up-payment|setup]] and [[source-stripe-bancontact-save-during-payment|save-during-payment]] guides describe Bancontact-initiated SetupIntent or PaymentIntent `setup_future_usage` flows that generate a SEPA Direct Debit PaymentMethod. The November overview marks native Bancontact recurring, SetupIntents and Bancontact PaymentIntents with `setup_future_usage` unsupported. These captures do not establish whether the older Bancontact-to-SEPA paths remain supported for a given account or integration. Do not reinterpret the newer exclusions as a proven ban on all SEPA reuse, or the older guides as proof of current setup support.

### September 2026 Endive Bancontact Checkout off-session reuse

The September 30, 2026 Endive changelog documents a [[source-stripe-api-checkout-sessions-create|Checkout Session Create]] path. Set `payment_method_options.bancontact.setup_future_usage` or `payment_intent_data.setup_future_usage` to `off_session`. After the customer completes the Bancontact payment, Stripe generates a reusable [[stripe-sepa-debit|SEPA Direct Debit]] payment method. Checkout can thereby collect a mandate for later recurring SEPA Direct Debit payments without requiring customers to re-authenticate. The subsequent payment method is SEPA Direct Debit (changelog raw lines 9–13).

The REST and SDK tables widen the Bancontact-specific `payment_method_options.bancontact.setup_future_usage` on Checkout Session Create and the returned Session from `none` to `none` or `off_session`. The `payment_intent_data` option is separately described in the prose. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 17–74).

This release covers Checkout. The broader PaymentIntent and SetupIntent support differences above remain unresolved. The note gives no precedence if both inputs are set, account eligibility, mandate UI, generated method retrieval, or failed-payment behavior. See [[stripe-bancontact#Integration|Bancontact integrations]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Detail locators

- New raw lines 18–40: account, customer and payment eligibility; lines 41–65: capability matrix.
- New raw lines 66–88: refund submission, separate credit, final status, failure and standard dispute boundary.
- New raw lines 90–116: Checkout, product and API support; `send_invoice` footnote.
- New raw lines 117–147: redirect, one-hour authentication, result and return wording; statement descriptors, including platform default for Connect destination charges and connected-account descriptor with `on_behalf_of`.
- New raw lines 149–155: method enabling, manual configuration and active Connect capability.
- Old raw lines 14–54, 101–111, 113–141 and 166–168: historical properties, invite-only Invoicing footnote, optional merchant return and 180-day refund claim.

## Related

- [[source-stripe-bancontact-accept-payment]] — Bancontact acceptance integration variants.
- [[source-stripe-bancontact-set-up-payment]] and [[source-stripe-bancontact-save-during-payment]] — dated Bancontact-to-SEPA setup/save guides; see setup boundary above.

## Raw Sources

- [[raw/stripe-payments-bancontact-2026-12-29|December 29, 2026 · Bancontact payments]]

- [[raw/stripe-changelog-endive-2026-09-30-bancontact-off-session-payments-checkout-2026-11-07|September 2026 Endive Bancontact Checkout off-session reuse]]
- [[raw/stripe-payments-bancontact-2026-11-07|Bancontact overview, captured 2026-11-07]] — full later overview and support matrix.
- [[raw/stripe-bancontact-2025|Bancontact overview, captured 2026-05-03]] — earlier properties, illustrated flows and historical refund limit.
