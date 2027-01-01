---
title: "Stripe — Create and send a quote"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-billing-quotes]
canonical_url: "https://docs.stripe.com/quotes/create"
raw_files:
  - "stripe-quotes-create-2026-12-29.md"
  - "stripe-quotes-create-2026-11-07.md"
---

## December 29, 2026 · Create and send a quote

Finalize a quote to open it for customer review, then download and email the PDF. After the customer agrees, mark the quote as accepted in the Dashboard or API to create a one-off invoice, subscription or subscription schedule.

- Sandbox testing is available in the guide. Finalizing, downloading or accepting live-mode quotes for one-time invoices requires Invoicing Plus through either channel. Stripe Billing includes live-mode subscription quotes.
- Restricted API keys need `quote_write` to create, update, finalize, accept or cancel quotes. PDF downloads alone need `quote_read` and do not require `quote_write`.
- An API draft can omit the recipient and line items. Before finalization, attach a customer-configured Account through `customer_account` or a Customer through `customer`, and add at least one line item. The guide explicitly permits either recipient but leaves precedence unspecified if both are supplied. Accounts v2 is generally available for Connect and Global Payouts and in public preview for other Stripe users. Preview participants must specify a preview version in code.
- Apply coupons to drafts after attaching the customer. Check currency, product eligibility and duration. Choose automatic or manual tax, never both. Resolve missing tax location information before finalization. Item-specific manual rates override defaults.
- A Dashboard draft preview does not finalize the quote. Finalization assigns its number, changes `draft` to `open` and emits `quote.finalized`. Keep it open during review. Acceptance emits `quote.accepted`. Draft or open quotes can be canceled and expire automatically. Canceled quotes cannot be accepted.
- With only one-time prices, acceptance creates a draft invoice with `auto_advance=false`. At least one recurring price selects a subscription or schedule. A future `subscription_data.effective_date` creates a schedule. Otherwise the first invoice is a draft with `auto_advance=true`, and a trial starts the subscription in `trialing`. Invoice finalization timing depends on invoice settings and webhook responses. The default `charge_automatically` does not collect payment details. Collect them and set a default payment method before payment is due for automatic charging.

November 7, 2026 retained the create, send and accept purpose but supplied only an index linking Dashboard and API variants (lines 5–14). December 29, 2026 retains that purpose and includes both workflows directly, with plan and permission requirements, recipient alternatives, PDF delivery and acceptance outcomes (lines 5–19, 52–68, 115–166 and 178–211). The guide explicitly documents a customer-configured Account as an alternative to a Customer before finalization. The earlier selector cannot establish what its variants said or when any service behavior became available.

Evidence — [[raw/stripe-quotes-create-2026-12-29|Create and send a quote, December 29]] · December 29, 2026 lines 11–15 for live access, 17–52 for Dashboard setup and restricted keys, 54–111 for API recipients, drafts, coupons and tax, 113–148 for subscriptions and finalization, 150–176 for PDF delivery, 178–211 for acceptance and 213–232 for cancellation.

## Related

[[stripe]] · [[stripe-billing-quotes]]

## Raw Sources

- [[raw/stripe-quotes-create-2026-12-29|December 29, 2026 · Create and send a quote]]

- [[raw/stripe-quotes-create-2026-11-07|Previous November 7 capture for comparison]]

