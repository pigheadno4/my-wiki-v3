---
title: "PayPal developer portal · Test your Payouts API integration and go live"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/payouts/test-go-live"
raw_files:
  - "paypal-new/api/payouts/test-go-live-2026-12-26.md"
  - "paypal-new/api/payouts/standard/test-go-live-2026-07-15.md"
tags: [paypal, payouts]
---

## Overview

Developers can simulate positive and negative Payouts API responses in the sandbox after obtaining an access token. The guide uses case-sensitive test values in the request payload for payout creation and in URI paths for batch and item lookups, item cancellation and batch processing (lines 19–24 and 157–333).

- The `ERRPYO015` example shows batch status `SUCCESS` alongside a `FAILED` item with `CLOSED_MARKET` (lines 79–135). If you receive a webhook for a failed payout, retrieve the payout object with `GET` to investigate the payout failure because webhook resources omit error objects (line 337).
- The simulation links contain `v5/standard`, while the REST examples use `v1` (lines 24, 35 and 79). The item lookup table mixes `payouts-item` and `payouts-items` paths (lines 278–320).
- PayPal lists a `POST` limit of `400` without a time window and describes temporary limits for apparently abusive traffic. It recommends webhooks or IPN over polling and caching OAuth 2.0 tokens (lines 339–354).

To go live, switch all REST calls to `https://api-m.paypal.com`, replace sandbox credentials with live credentials and deploy any new or updated website pages. The guide also advises updating the JavaScript SDK client ID without specifying an SDK version (lines 356–364).

## Related July 15, 2026 guide

The July and December guides have different URLs (July line 5, December line 11). July’s test-value links point to `/api/payouts/v5/standard/test-go-live/` (July lines 157–161), while December’s point to `/api/payouts/test-go-live/` (December lines 161–165).

## Related

- Company [[paypal]]
- Topic [[paypal-payouts]]

## Raw Sources

- [[raw/paypal-new/api/payouts/test-go-live-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/api/payouts/standard/test-go-live-2026-07-15|July 15, 2026 related guide, different URL]]
