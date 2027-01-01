---
title: "PayPal developer portal · Accept Pix International payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/pix-international"
raw_files:
  - "paypal-new/pix-international-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Pix International lets ecommerce sellers in the countries listed on line 26 accept push bank transfers from buyers in Brazil. Buyers authorize each payment. Presentment and processing are in BRL, with USD settlement at T+2. The guide lists `CAPTURE` intent, supports disputes and excludes refunds and vaulting (lines 25–37).

With Orders v2, the seller’s server creates the order and checkout redirects the buyer through PayPal’s `payer-action` link. After buyer approval, PayPal captures automatically. Fulfill only after the server receives `PAYMENT.CAPTURE.COMPLETED`. The buyer’s return does not confirm payment (lines 41–48). The JavaScript SDK checks eligibility, renders the button and starts payment (lines 58–60).

## Integration detail

The guide requires the buyer’s country code, email, full name, tax ID and tax ID type (line 34).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/pix-international-2026-12-26|December 26, 2026 website snapshot]]
