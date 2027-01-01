---
title: "PayPal developer portal · Send payouts with the Payouts API"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/payouts"
raw_files:
  - "paypal-new/api/payouts-2026-12-26.md"
  - "paypal-new/api/payouts/standard-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

The December 26, 2026 guide shows how a merchant server sends a batch to multiple PayPal or US-only Venmo recipients. Complete sandbox setup, set up and fund a PayPal Business account, then call `POST /v1/payments/payouts` with a valid access token. PayPal recommends the Payouts SDK without specifying a version (lines 15–17, 33–53 and 73).

- The guide lists 400 `POST` requests per minute and warns of temporary throttling for unusual or abusive traffic (line 27). Cross-currency payouts incur conversion fees and are subject to country restrictions (line 70).
- Venmo instructions conflict. The recipient type row directs senders to use `USER_HANDLE`, while the wallet row also permits `PHONE` and `EMAIL`. The sample mentions Venmo in a note but omits `recipient_wallet`, which defaults to PayPal (lines 72–73 and 98–107).
- `201 Created` can return a `PENDING` batch. After a server error, retry with the same `sender_batch_id` within 30 days. Poll with the returned `payout_batch_id` or use webhooks. The server handler acknowledges notifications and verifies their source (lines 112–149 and 288–302).
- Check individual items even when the batch succeeds. The sample shows `SUCCESS` alongside `UNCLAIMED` and `FAILED` items. PayPal returns unclaimed funds to the sender after 30 days (lines 37, 169–192, 241 and 277–279). Lines 317–328 cover sandbox testing and simulated errors without actual payouts.

## Related July 15, 2026 guide

The July 15 guide at `/api/payouts/standard` and the December 26 guide at `/api/payouts` have different URLs. July instructs Venmo senders to include a US mobile number and a note (July lines 5 and 90), while December gives conflicting recipient type instructions and lists phone, email and handle in the US-only Venmo wallet row (December lines 11 and 72–73).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/api/payouts-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payouts/standard-2026-07-15|July 15, 2026 related guide, different URL]]
