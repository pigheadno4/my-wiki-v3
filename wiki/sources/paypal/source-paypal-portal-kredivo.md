---
title: "PayPal developer portal · Kredivo"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/kredivo"
raw_files:
  - "paypal-new/kredivo-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Kredivo offers buy now, pay later financing to Indonesian payers subject to eligibility and affordability assessment. Sellers in the countries listed on line 27 accept `IDR` payments with `CAPTURE` intent and settle in `USD` at T+3. Lines 26–34 list eligibility and required payer details.

Each payment requires approval in Kredivo by redirect. PayPal captures automatically on approval. Confirm payment asynchronously from the webhook, not the payer’s return. `PAYMENT.CAPTURE.COMPLETED` confirms capture and `PAYMENT.CAPTURE.DECLINED` signals failure (lines 47–55).

Vaulting, one-click checkout and subscriptions are unavailable. The guide calls payments final on approval. It excludes disputes, chargebacks and refunds through PayPal. Handle returns outside Kredivo (lines 39 and 59–63).

## Integration detail

The Orders v2 API route covers creating an order, redirecting the payer and confirming payment from the server. The JavaScript SDK route covers rendering the Kredivo button and payment field at checkout (December lines 67–68).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/kredivo-2026-12-26|December 26, 2026 website snapshot]]
