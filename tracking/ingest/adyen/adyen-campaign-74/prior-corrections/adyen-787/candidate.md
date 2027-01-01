---
title: "Adyen Alipay+ overview"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/2026-09-15.md"
tags: [adyen, alipay-plus, wallets, redirect, online-payments]
---

## Overview

Ant International operates Alipay+, a cross-border payment network connecting merchants to 11 wallets through one online integration. Adyen supports browser and mobile app redirects. The overview marks refunds, partial refunds and multiple partial refunds as supported. It marks recurring payments, separate captures, partial captures, multiple partial captures and chargebacks as unsupported (December 27, lines 25–33).

## Key takeaways

NAVER Pay onboarding is temporarily suspended. Each wallet reviews bundle requests independently. Adyen expects onboarding within one month. Adyen Support submits TrueMoney’s separate form without delaying other wallets. MYR payments require a dedicated MYR-only merchant account, a local Malaysian legal entity and a Malaysian settlement bank account (lines 35–63).

First verify that the API credential has the Management API—Payment methods read and write role (line 67). Then POST to /merchants/{merchantId}/paymentMethodSettings. Use alipay_plus for the bundle or separate wallet-specific requests for selected or individually displayed wallets. See lines 73–159 for required configuration, TrueMoney fields, platform and store conditions, and variant codes. Processing and settlement currency lists differ. Settlement defaults to USD (lines 161–171).

Configure a payment method webhook. On paymentMethod.created, identify the variant by data.type. A data.status of success confirms setup. The example shows enabled as false, and bundled wallets can become available at different times (lines 173–202).

> [!info] Documentation changes
> On 2026-09-15, lines 23–31 and 33–53 described a cross-border network, 11 wallets, independent reviews, an expected one-month onboarding window and a separate TrueMoney form. On 2026-12-27, lines 25–57 identify Ant International as operator, clarify that Alipay+ itself is not a wallet and retain the same wallet list, browser and app flows, capability marks and expected timing. December qualifies the earlier general onboarding description by tying review by all wallets to the bundle, flagging a temporary NAVER Pay onboarding suspension and explaining that TrueMoney’s form does not delay other wallets. September proceeded directly from onboarding to integration links (lines 49–79). December adds MYR prerequisites, Management API bundle and individual requests, currency rules and asynchronous setup confirmation (lines 59–202), retaining the integration routes (lines 204–228). Neither the listed NAVER Pay variant nor successful bundle setup establishes availability of every wallet.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen overview presents Alipay+ as a cross-border digital-payment network connecting merchants to multiple local wallets through one integration. It describes a “wallet of wallets” analogy, where underlying wallets are likened to issuers, and lists online browser and mobile-app flows. This network description does not establish identical wallet eligibility or capabilities for each merchant. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The page names 11 included wallets: Alipay, AlipayHK, DANA, Kakao Pay, K Plus, NAVER Pay, Touch 'n Go eWallet, Toss, TrueMoney, GCash, and Rabbit LINE Pay. Its summary table labels the payment type “Wallets,” flow “redirect,” countries “International,” and currencies “Multiple”; it does not give wallet-by-wallet country or currency eligibility.
- In the summary table, recurring, separate captures, partial captures, multiple partial captures, and chargebacks carry `x` marks. Refunds, partial refunds, and multiple partial refunds carry checkmarks. These are dated, overview-level marks; the table does not state ordinary-capture behavior, individual-wallet differences, merchant enablement, or a completed financial operation.
- An onboarding request goes to all wallets for separate review under each wallet's own risk requirements. The page describes an *expected* SLA for all wallets to be onboarded within one month, not an approval guarantee. TrueMoney has an additional form completed by Adyen Support and submitted to Alipay+ on the merchant's behalf.
- Navigation links lead to Web, iOS, Android, and Pay by Link routes. Their presence is not implementation guidance or proof of current channel availability.

### Detail locators · 2026-09-15

- Network definition, “wallet of wallets” analogy, and 11-wallet claim: pinned raw lines 23–27; summary capability table: lines 29–31.
- Wallet list: lines 33–47; onboarding and TrueMoney exception: lines 49–53.
- Channel navigation and “See also” links: lines 55–86.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/2026-09-15|Alipay+ overview, 2026-09-15]]
