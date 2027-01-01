---
title: "Adyen · KCP Direct Card Capture"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/korean-cards-direct"
raw_files:
  - "adyen/docs/payment-methods/cards/korean-cards-direct/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

KCP Direct Card Capture lets you collect details for South Korean-issued cards directly on your checkout page using the Adyen card component. The guide covers single-branded and co-branded cards and points to the Web integration (lines 23–25 and 47–53).

## Key takeaways

The direct flow covers credit and debit cards in South Korea (KR) with KRW payments. It supports one-time payments, tokenization for stored credentials and recurring payments, authorization and capture, and installments (lines 32–37 and 43–45). The Adyen card component is required. Drop-in and Sessions are unsupported (lines 39–41). The component renders two required fields. Collect the cardholder’s birthdate for a private card or the corporate registration number for a corporate card, plus the first two digits of the card password in either case. These requirements apply to all Korean-issued cards, including co-branded Visa, Mastercard, JCB, Diners and UnionPay cards. Without the required fields, transactions will be flagged and you risk termination of your MID (lines 25–30). The feature table supports refunds and separate captures, including partial and multiple partial refunds and captures. It marks chargebacks as unsupported (lines 43–45).

> [!info] Scope and limitations
> For KCP Direct Card Capture, the Web integration uses the Adyen card component. The Web link to pre-built UI solutions does not extend support to Drop-in or Sessions (lines 39–41 and 47–53).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/korean-cards-direct/2026-12-27|December 27, 2026 snapshot]]
