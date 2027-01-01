---
title: "Stripe — Adds PayPay payment method support to the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/paypay-payment-method-support-accounts-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds PayPay payment method support to the Accounts v2 API

Stripe’s `2026-11-18.endive` release adds PayPay merchant settings and capability requests to Accounts v2 Create and Update. The release covers one-time online payments in JPY for direct merchants in Japan.

- Configure `configuration.merchant.paypay_payments` with settings such as `goods_type`, `specified_commercial_transactions_act_url` and `additional_files`. Request the capability through `configuration.merchant.capabilities.paypay_payments.requested`.
- For this release, upgrade to the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` on requests without an SDK. Upgrade the webhook endpoint API version and test the integration, including Connect if used. The SDK upgrade instructions give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api-2026-12-29|Adds PayPay payment method support to the Accounts v2 API, December 29]] · What’s new, lines 9–16. Impact, line 20. Changes → REST API, lines 24–32. Upgrade → REST API, lines 98–105, and language-specific SDK instructions, lines 109–184.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api-2026-12-29|December 29, 2026 · Adds PayPay payment method support to the Accounts v2 API]]

