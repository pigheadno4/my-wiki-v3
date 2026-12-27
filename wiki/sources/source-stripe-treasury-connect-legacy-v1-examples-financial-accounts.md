---
title: "Stripe — Legacy Treasury for platforms v1 and Issuing financial account and card setup"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/financial-accounts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-financial-accounts-2026-11-07.md"
tags: [stripe, treasury-financial-accounts]
---

## Overview

The November 7, 2026 capture illustrated how the fictional Homebox platform onboarded Custom connected accounts, requested financial account features and set up cards against a US dollar FinancialAccount balance. Stripe warned against building new Treasury for platforms v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L5–L17, L79–L99, L103–L107, L203–L216).

## Key takeaways and detail locators

- Homebox already had Payments and Connect enabled, and its Custom connected accounts had `card_payments`. The guide said Accounts v2 did not support Treasury for platforms workflows. For accounts created with Accounts v2, platforms could use Accounts v1 to manage `treasury` and `card_issuing` (L15–L25).
- Homebox requested both capabilities for its connected accounts and additionally requested `us_bank_account_ach_payments` for ACH transfers. Each account had to onboard before financial account creation. Homebox provided an expiring hosted onboarding link and checked `account.updated` for active capabilities (L25–L36, L39–L50, L61–L76).
- Once Stripe added `treasury`, Homebox created a USD FinancialAccount for the connected account. It requested card issuing, deposit insurance, an ABA address, inbound ACH transfers, intra-Stripe flows, and outbound payments and transfers by ACH and US domestic wire. Homebox listened for `treasury.financial_account.features_status_updated` to confirm activation after processing (L79–L99).
- The sample marked the account `open` with `card_issuing` active and other features pending. Its `livemode` value did not establish live execution, and the pending `deposit_insurance` request did not establish insurance eligibility (L121–L126, L138–L158).

> [!warning] Contradiction
> The sample populated `financial_addresses` while ABA was pending, although its comment said the field stayed empty until activation. It also showed a full account number despite specifying expansion and showing no expansion in the request. The open account had a `closed` object where the comment specified null (L84–L96, L108–L120, L123–L139, L154–L159).

- Homebox first created cardholders for the plumbers who owned the connected accounts. With an associated FinancialAccount and an available cardholder, Homebox could create a card whose available balance came from that FinancialAccount (L203–L205, L214–L216).
- Both the cardholder and card sections listed [Dashboard](https://docs.stripe.com/treasury/connect/legacy/v1/examples/financial-accounts.md?testing-method=without-code) followed by [API](https://docs.stripe.com/treasury/connect/legacy/v1/examples/financial-accounts.md?testing-method=with-code). Neither variant was collected. The query parameters select variants and supply no implementation steps (L207–L212, L218–L223). The [money movement example](https://docs.stripe.com/treasury/connect/legacy/v1/examples/moving-money.md) and [Financial Accounts API reference](https://docs.stripe.com/api/treasury/financial_accounts.md) were separate reading links (L13, L225–L228).

## Related

- [[stripe]]
- [[stripe-treasury-financial-accounts]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-financial-accounts-2026-11-07|treasury/connect/legacy/v1/examples/financial-accounts · 2026-11-07]] — Variant links provide navigation only. Missing implementations remain unverified.
  **Create a payment cardholder**
  - Dashboard `?testing-method=without-code` (uncollected)
  - API `?testing-method=with-code` (uncollected)
  **Create payment cards**
  - Dashboard `?testing-method=without-code` (uncollected)
  - API `?testing-method=with-code` (uncollected)
