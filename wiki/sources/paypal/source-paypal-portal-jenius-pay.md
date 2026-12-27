---
title: "PayPal developer portal · Accept Jenius Pay payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/jenius-pay"
raw_files:
  - "paypal-new/jenius-pay-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

Jenius Pay is Bank BTPN’s prepaid digital wallet for buyers in Indonesia. Buyers authorize each push payment in the Jenius app. The seller country list excludes Indonesia. Ecommerce payments use IDR for presentment and processing, with USD settlement at T+3. The guide lists only `CAPTURE` intent and no refunds, disputes or vaulting. See lines 25–37 for seller countries and required buyer information.

The merchant’s server creates an Orders v2 order. Checkout redirects the buyer using PayPal’s `payer-action` link. After buyer approval, PayPal captures automatically. The merchant’s server waits for `PAYMENT.CAPTURE.COMPLETED` before fulfillment. The buyer’s return does not confirm payment success (lines 41–48).

## Integration detail

The JavaScript SDK checks eligibility, renders the Jenius Pay button and starts the payment flow. The guide specifies no SDK version (December 26, lines 58–60).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/jenius-pay-2026-12-26|December 26, 2026 website snapshot]]
