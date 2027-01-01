---
title: "PayPal developer portal · Accept Latvia Banks payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/latvia-banks"
raw_files:
  - "paypal-new/latvia-banks-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Latvia Banks lets buyers in Latvia authorize immediate EUR bank transfers through internet or mobile banking. Each payment is a push payment. Sellers cannot debit the buyer’s account (lines 15–17).

Lines 25–37 list eligible seller countries, `CAPTURE` intent, required buyer country code and full name, and EUR settlement three days after the transaction. Refunds, disputes and vaulting are unsupported.

With Orders v2, the seller’s server creates the order and checkout redirects the buyer using PayPal’s `payer-action` link. PayPal captures automatically after buyer approval. The server must wait for `PAYMENT.CAPTURE.COMPLETED` before fulfillment. The buyer’s return does not confirm payment (lines 41–48).

## Integration detail

The JavaScript SDK checks eligibility, renders the Latvia Banks button and starts the payment flow. The guide specifies no SDK version (lines 58–60).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/latvia-banks-2026-12-26|December 26, 2026 website snapshot]]
