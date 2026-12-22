---
title: "Stripe: Nacha Compliance for Online Consumer Purchases"
type: source
date_ingested: 2026-05-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/ach-direct-debit/nacha-purchase-rule"
raw_files:
  - "stripe-payments-ach-direct-debit-nacha-purchase-rule-2026-11-07.md"
  - "stripe-ach-nacha-compliance-2025.md"
tags: [stripe, ach, us-bank-account, nacha, compliance, sec-codes, web, tel, transaction-purpose]
date_updated: 2026-12-20
---

## November 2026 · payments/ach-direct-debit/nacha-purchase-rule

The November 7, 2026 guide confirms the March 20, 2026 Nacha `PURCHASE` requirement documented on May 2 and clarifies which Dashboard setting applies to each Connect charge type. It also confirms how Stripe classifies ACH debits when a PaymentIntent omits `transaction_purpose`.

- **Qualifying debits** — Effective March 20, 2026, Nacha requires `PURCHASE` in the Company Entry Description when a consumer authorizes an online purchase of physical or digital goods and the ACH debit uses SEC code `WEB` or `TEL`. Services, donations and bill payments are excluded. (L9–16, “Nacha compliance for online consumer purchases”)
- **Dashboard options** — Under Settings > Payment methods > ACH Direct Debit > ACH classification, Stripe can classify transactions automatically using signals such as business information and transaction details. Stripe recommends classifying all transactions as goods for businesses that exclusively sell physical or digital products, and none as goods for businesses that provide services, accept donations or collect bill payments instead of selling goods. (“Classification option” and “Configure Nacha classification”)
- **Connect scope** — The May 2 description of a global setting needs qualification. The platform setting covers direct charges on the platform account, plus destination charges and separate charges and transfers that omit `on_behalf_of`. For direct charges on connected accounts or charges that set `on_behalf_of`, use Settings > Connect > Payment methods > ACH Direct Debit > Configure Nacha classification. (“Configure Nacha classification for Connect platforms”)
- **Per-transaction classification** — On the Payment Intents API, `payment_method_options.us_bank_account.transaction_purpose` is optional. `goods` includes `PURCHASE` in the Company Entry Description. `services` and `other` omit it. If the field is omitted, Stripe uses the applicable Dashboard setting. If no setting is configured, Stripe classifies the transaction automatically. (“Configure Nacha classification through the API”, L55–99)

See [[stripe-ach-direct-debit]].

> [!warning] Contradiction
> The May 2 summary below calls the Dashboard setting global. Use the November 7 Connect distinction above to choose the applicable setting. See [[stripe-ach-direct-debit#Nacha Compliance (effective 2026-03-20)]].

## Summary

Effective March 20, 2026, Nacha requires businesses to include `PURCHASE` in the Company Entry Description for qualifying ACH e-commerce transactions. Stripe provides both a Dashboard setting and a per-transaction API field to comply.

## Key Details

**Qualifying transaction**: consumer-authorized online purchase of physical or digital goods using WEB or TEL SEC code. Excludes services, donations, and bill payments.

**Dashboard configuration** (global): Settings > Payment methods > ACH Direct Debit > ACH classification. Three options:
- **Automatically classify** — Stripe infers from business and transaction signals (default fallback)
- **Classify all as goods** — for businesses that exclusively sell physical/digital products
- **Don't classify any as goods** — for services, donations, or bill payments

**API configuration** (per-transaction): `payment_method_options.us_bank_account.transaction_purpose` on PaymentIntent:
- `goods` — adds `PURCHASE` to company entry description
- `services` / `other` — no `PURCHASE` label
- Omitted — falls back to Dashboard setting, then auto-classify

**Connect**: Platform Dashboard setting covers direct charges + destination charges + separate charges without `on_behalf_of`. Connected account settings configured separately under Settings > Connect > Payment methods.

## Related

- [[stripe]]

## Raw Sources
- [[raw/stripe-payments-ach-direct-debit-nacha-purchase-rule-2026-11-07|payments/ach-direct-debit/nacha-purchase-rule · 2026-11-07]]

- [[stripe-ach-nacha-compliance-2025]] — verbatim webpage content
