---
title: "Stripe — BLIK recurring payments"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/blik/recurring-payments"
raw_files:
  - "stripe-payments-blik-recurring-payments-2026-12-29.md"
  - "stripe-payments-blik-recurring-payments-2026-11-07.md"
tags: [stripe, blik]
---

## December 29, 2026 · BLIK recurring payments

Merchants can save BLIK during a payment or without an initial charge and reuse it once the customer authorizes a Model O mandate in their banking app and the mandate becomes active. Subsequent recurring charges are off-session only, use `pln` and cannot exceed 2,000 PLN each.

- Verify that both `blik_payments` and `blik_recurring_payments` are `active` before creating a recurring payment, subscription or invoice. Connect platforms must request recurring access for themselves and each participating connected account, requesting base BLIK first for each connected account. Business and bank restrictions apply.
- Present mandate terms before collecting the code, including with hosted Checkout. Fully custom subscription forms must use **BLIK Recurring Payments** or **Płatności Powtarzalne BLIK** for Polish-language checkouts. Reserve **BLIK** alone for one-time payments. Show billing terms, recurring authorization, any initial charge, the first charge date, subsequent schedule or rule and supported banks. Offer another eligible BLIK account or payment method after `recurring_not_supported_by_bank`.
- Use `charge_automatically` for Billing. Checkout `subscription` mode collects authorization. Recurring invoices use an existing mandate. Create a billable Invoice Item first and set `pending_invoice_items_behavior` to `include` when creating the invoice to include the customer’s pending items. After mandate expiration, collect a new mandate before attempting another payment.

> [!warning] Contradiction
> The earlier wiki chapter reports that the May 3, 2026 bank-redirects matrix marked BLIK subscription mode unsupported. Both the November 7 and December 29, 2026 recurring guides explicitly describe Checkout `subscription` mode and automatic collection (lines 142–154 in both captures). These instructions do not establish eligibility for a particular account.

On November 7, 2026, the Accounts v2 instructions for restricted API keys specified `v2_account_storer_write` for capability requests and `v2_account_storer_read` for status retrieval, with `2026-10-28.preview` examples (lines 74, 81 and 104). On December 29, 2026, the Accounts v2 instructions for restricted API keys specify `v2_account_merchant_write` for both operations or `v2_account_merchant_read` for read-only access, with `2026-12-16.preview` examples (lines 74, 81 and 104). The November invoice example omitted pending-item selection and the custom form instructions covered disclosures without prescribing a label (lines 183–202 and 229–240). December explicitly instructs merchants to include pending items when creating the invoice and prescribes localized subscription labels (lines 183–205 and 232–251). The captures establish no change to invoice defaults.

Evidence — [[raw/stripe-payments-blik-recurring-payments-2026-12-29|BLIK recurring payments, December 29]] · December 29, 2026 — Mandate expiration, lines 31–40. Eligibility and capabilities through Limitations, lines 42–140. Use with Billing, lines 142–205. Supported banks and retry behavior, lines 207–230. Custom checkout pages, lines 232–251.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide describes how customers authorize a BLIK Model O mandate in their banking app during a payment or a no-charge setup. Once the mandate is active, merchants can reuse the saved PaymentMethod without a new BLIK code for off-session charges of up to 2,000 PLN each. The guide covers account and bank eligibility, mandate expiration, automatic Billing collection, merchant disclosures and decline recovery.

## Key takeaways and detail locators

- **Authorization and reuse** (`# BLIK recurring payments`, `## How it works`, `## BLIK Model O`, `## Limitations`). The customer enters a BLIK code and accepts a recurring mandate in their banking app. Model O allows variable amounts and schedules without fixing either at authorization. Later recurring PaymentIntents use the saved PaymentMethod off-session only, in `pln`, with a 2,000 PLN limit per charge.
- **Banking-app invitation** (`### What customers see when authorizing a mandate`). The BLIK Alias invitation identifies the merchant and website, explains automatic future charges without further explicit approval, and shows the initial amount or 0 PLN for setup alone, plus any expiration date. The alias label combines a masked customer email with optional SetupIntent or PaymentIntent `description` text, up to 35 characters total.
- **Expiration** (`## Mandate expiration`). Optional `expires_at` takes an absolute Unix timestamp no more than 10 years after mandate creation. Omission makes the mandate indefinite. Collect a new mandate before attempting another payment after expiration. PaymentIntents, SetupIntents and Checkout Sessions use `payment_method_options[blik][mandate_options][expires_at]`. Subscriptions use `payment_settings[payment_method_options][blik][mandate_options][expires_at]`.
- **Activation and Connect** (`## Eligibility and capabilities`, `### Request from the Dashboard`, `### Request with the API`). Enable recurring payments under BLIK in Dashboard payment method settings. Connect platforms must request recurring access for the platform and each participating connected account. For connected accounts, request `blik_payments` before `blik_recurring_payments`. Resolve outstanding requirements and verify both statuses are `active` before creating a recurring payment, subscription or invoice. Recurring access requires no additional account information beyond base BLIK, but Stripe evaluates additional business restrictions when access is requested.
- **Account APIs** (`#### Accounts v1`, `#### Accounts v2`). With v1, request and retrieve each Account capability separately. For an existing v2 connected account, update its merchant capabilities in sequence and retrieve the Account with `configuration.merchant` and `requirements` included. The v2 examples use `2026-10-28.preview`. Restricted keys need `v2_account_storer_write` to request capabilities and `v2_account_storer_read` to retrieve status.
- **Excluded businesses** (`## Business eligibility`). Telecommunications, money transfer, currency exchange, cash disbursement, stored-value and payment-intermediary services, securities brokerage, insurance, gambling and wagering cannot use recurring BLIK.
- **Billing** (`## Use with Billing`, `### Checkout subscriptions`, `### Subscriptions API`, `### Invoices API`). Set `collection_method` to `charge_automatically`. A Checkout Session in `subscription` mode collects the code and mandate authorization for automatic future invoice payments. For a subscription with an existing BLIK PaymentMethod, include `blik` in the subscription payment method types. Recurring invoices use an existing mandate. Create a billable Invoice Item first, then include `blik` in the invoice payment method types. `mandate_options` is optional when creating a mandate through Checkout or a Subscription. The linked Billing API references specify `2026-09-30.endive`.
- **Supported banks on November 7, 2026** (`## Supported banks and retry behavior`). The guide lists Alior Bank, Credit Agricole, ING Bank Śląski, Millennium Bank, mBank, Nest Bank, PKO Bank Polski, Santander Bank Polska and SGB Cooperative Banks. Unsupported-bank setup or payment fails with `recurring_not_supported_by_bank`. Offer a retry with another eligible BLIK account or a different payment method.
- **Other declines** (`## Supported banks and retry behavior`). Use `error.decline_code` to select the recommended response. For `customer_declined`, ask the customer to retry and approve. For `insufficient_funds`, `payment_limit_exceeded` or `partner_generic_decline`, ask them to add funds, adjust their BLIK limit or contact their bank, respectively, or offer another payment method.
- **Merchant disclosures** (`## Custom checkout pages`). Present recurring mandate terms before collecting the code, including when using hosted Checkout. The merchant remains responsible for billing and mandate disclosures. A fully custom form must show the agreement and explicit authorization for recurring off-session payments, any initial charge, the first charge date, the cadence or rule for later charges, and supported banks. A SetupIntent charges nothing. Saving during a payment charges the initial payment amount.

> **Warning:** The May 3, 2026 bank-redirects matrix marked BLIK subscription mode unsupported. The November 7, 2026 recurring guide explicitly documents Checkout `subscription` mode and automatic invoice collection. Keep the May finding dated and distinguish this full guide from the November acceptance and setup variant indexes.

## Related

- [[stripe]]
- [[stripe-blik]]

## Raw Sources

- [[raw/stripe-payments-blik-recurring-payments-2026-12-29|December 29, 2026 · BLIK recurring payments]]

- [[raw/stripe-payments-blik-recurring-payments-2026-11-07|payments/blik/recurring-payments · 2026-11-07]]
