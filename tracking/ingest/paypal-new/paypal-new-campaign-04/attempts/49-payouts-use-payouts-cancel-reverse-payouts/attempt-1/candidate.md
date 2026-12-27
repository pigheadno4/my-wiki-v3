---
title: "PayPal developer portal · Cancel or reverse payouts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payouts/use-payouts/cancel-reverse-payouts"
raw_files:
  - "paypal-new/payouts/use-payouts/cancel-reverse-payouts-2026-12-26.md"
tags: [paypal, payouts]
---

## Overview

PayPal cannot reverse a payout sent to an incorrect email address or phone number. If the item is still `UNCLAIMED`, the payer can cancel it through the PayPal Business account dashboard or the Payouts API and create a new payout with the correct recipient details. Unclaimed payouts expire in 30 days, and PayPal returns the funds to the payer’s PayPal account (lines 19–23 and 97).

The dashboard instructions show how to find the payment by recipient email and date range, open its details and select **Cancel** (lines 27–36). A successful API call returns `200 OK` with JSON payout item details. The sandbox example shows `transaction_status` of `RETURNED` alongside a `RECEIVER_UNREGISTERED` error (lines 43–55, 73–77 and 93).

## Integration detail

For API cancellation, use a valid access token and send `POST /v1/payments/payouts-item/{PAYOUT-ITEM-ID}/cancel` with the `payout_item_id` from the Show payout batch details response (lines 40–41).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/payouts/use-payouts/cancel-reverse-payouts-2026-12-26|December 26, 2026 website snapshot]]
