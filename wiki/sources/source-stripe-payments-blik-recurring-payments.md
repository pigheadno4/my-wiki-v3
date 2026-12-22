---
title: "Stripe — BLIK recurring payments"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/blik/recurring-payments"
raw_files:
  - "stripe-payments-blik-recurring-payments-2026-11-07.md"
tags: [stripe, blik]
---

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

- [[raw/stripe-payments-blik-recurring-payments-2026-11-07|payments/blik/recurring-payments · 2026-11-07]]
