---
title: "Stripe — Treasury for platforms v1 regulatory receipts"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/regulatory-receipts"
raw_files:
  - "stripe-treasury-connect-legacy-v1-moving-money-regulatory-receipts-2026-11-07.md"
tags: [stripe, treasury-money-movement]
---

## Overview

The November 7, 2026 guide described hosted regulatory receipts for legacy Treasury for platforms v1, including the platform’s disclosure duties to customers and its obligation to provide connected accounts with in-product receipt access (L11–L17).

## Key takeaways and detail locators

- Stripe warned against building new v1 integrations because legacy v1 lacked many features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md) (L11).
- Every balance change had a corresponding `Transaction` summarizing money movement. Only some transaction types were regulated under Stripe’s money transmission licenses. For regulated transactions, the platform had to offer a receipt and present disclosures to the connected accounts’ customers (L13).
- Connected accounts lacked Stripe Dashboard access, so the platform had to let them retrieve receipts within its product. Hosted receipts included the transaction description, amount, timing information and relevant disclosures (L17).
- The guide identified `hosted_regulatory_receipt_url` on `InboundTransfer`, `ReceivedCredit`, `ReceivedDebit`, `CreditReversal`, `DebitReversal`, `OutboundTransfer` and `OutboundPayment`. The list identified receipt locations without establishing that every transaction on those resources was regulated (L13, L24–L32).
- Stripe warned against storing receipt URLs because they could change and were valid for only 60 days (L22).

## Related

- [[stripe]]
- [[stripe-treasury-money-movement]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-moving-money-regulatory-receipts-2026-11-07|treasury/connect/legacy/v1/moving-money/regulatory-receipts · 2026-11-07]]
