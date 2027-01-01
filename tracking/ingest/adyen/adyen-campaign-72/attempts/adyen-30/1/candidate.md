---
title: "Supported payout currencies | Adyen Docs"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/account/supported-currencies"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/supported-currencies/2026-12-27.md"
  - "adyen/docs/account/supported-currencies/2026-09-15.md"
tags: [adyen, payout-currencies, settlement-currencies, acquiring, bank-accounts]
---

## Overview

Adyen’s December 27 guide maps settlement currencies, where Adyen holds funds and available payout routes by acquiring connection. Adyen acquires the payment, settles funds into its own bank account and then pays the merchant’s bank account. Settlement currency depends on the acquiring region and payment method. The currency and acquiring entity determine where Adyen holds funds, which affects payout rails (lines 19–29).

## Key takeaways

For each merchant account, add a payout account per payout currency. A multi-currency bank account can supply the same details for several payout accounts. If your country is absent, consult the acquiring connection that routes your transactions (lines 42–44).

Local payouts require a bank account where the currency is legal tender and avoid SWIFT fees. The guide describes SWIFT for accounts outside that area, with possible incoming fees and longer transfers. Check the connection’s table for route restrictions (lines 31–40, 48–223).

The prose limits BRL, INR, MYR, MXN and AED to local payouts. Mexico’s MXN and the UAE’s AED rows agree, but the EU and UK tables mark both currencies as cross-border only. Verify the applicable route with Adyen before relying on either interpretation (lines 40, 123, 137, 153, 165, 210, 219).

> [!warning] Contradiction
> Conflict over MXN and AED persists in both captures. The local-only rule at line 40 conflicts with cross-border-only entries in the EU and UK tables on 2026-09-15 (lines 123, 138, 154, 166) and 2026-12-27 (lines 123, 137, 153, 165). The 2026-09-15 EU table listed KWD held in the Netherlands with cross-border payout only (lines 119–122, 136–138). The 2026-12-27 EU table goes directly from JPY to MXN and no longer lists KWD (lines 119–122, 136–137). The omission establishes neither withdrawal of support nor an effective date. The remaining payout rows and setup guidance are unchanged (2026-09-15 lines 19–44, 48–224 and 2026-12-27 lines 19–44, 48–223). The setup, regional and related links now use absolute URLs (2026-09-15 lines 42, 46, 228–229 and 2026-12-27 lines 42, 46, 227–228).

## Related

- [[adyen]] · [[adyen-currencies-and-fx]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide to **supported payout currencies** (last modified 2023-02-22; captured 2026-09-15) explains an acquiring → settlement → payout path and lists settlement currencies, Adyen funds locations, and local or cross-border payout availability by **acquiring connection**. Its tables are a dated route matrix, not a universal promise of merchant-account enablement, payment-method support, a conversion-free path, payout initiation, or bank arrival. [[adyen-currencies-and-fx]]

### Key takeaways · 2026-09-15

- Adyen says settlement currency depends on acquiring region **and payment method**. The Adyen bank-account location depends on settlement currency and acquiring entity and affects payout rails. The methods acquired include regional or alternative methods only when enabled on the merchant account. The bank-account payout is a later step, separate from acquiring and settlement. See raw lines 19–29.
- A local payout uses the currency's local rails and requires a bank account in a country where that currency is legal tender; cross-border payout uses SWIFT and can take longer or incur the receiving bank's fees. A merchant account can configure multiple payout currencies but needs a payout account for each currency; the same details can serve multiple payout accounts for a multi-currency bank account. See raw lines 29–44.
- **Internal conflict:** the prose says BRL, INR, MYR, MXN, and AED cannot use SWIFT and can only be paid to a local bank account (raw line 40), but the EU and UK tables mark cross-border payout available for AED and MXN (raw lines 123, 138, 154, 166). Do not silently choose one rule; verify the current acquiring connection, method, account configuration and receiving-bank route with Adyen.
- The regional tables are keyed to acquiring connections, not simply the merchant's location. If a country is absent, the page directs the reader to the country or region of the acquiring connection that routes the transaction. The tables do not guarantee like-for-like processing/settlement/payout currency or specify merchant-specific FX rates. See raw lines 44–224 and [[source-adyen-docs-development-resources-currency-codes]] for separate FX terms.

### Detail locators · 2026-09-15

- **Acquiring, settlement currency, bank location and payout sequence:** raw lines 19–32.
- **Local/SWIFT bank location rule, named-currency restriction and account setup:** raw lines 34–44.
- **APAC acquiring-connection tables:** raw lines 48–115.
- **Europe acquiring-connection tables, including AED/MXN conflicting rows:** raw lines 117–176.
- **North America, South America and Middle East tables:** raw lines 178–224.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-currencies-and-fx]]
- [[adyen-account-structure]] — merchant-account hierarchy and payout-account context
- [[source-adyen-docs-development-resources-currency-codes]] — separate currency decimals and contract-qualified FX information

## Raw Sources

- [[raw/adyen/docs/account/supported-currencies/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/supported-currencies/2026-09-15|Adyen supported payout currencies — collected 2026-09-15]]
