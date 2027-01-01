---
title: "PayPal developer portal · Integrate LinkAja using JavaScript SDK v6"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/linkaja/js-sdk"
raw_files:
  - "paypal-new/linkaja/js-sdk-2026-12-26.md"
tags: [paypal, apm]
---

## Overview

PayPal’s JavaScript SDK v6 renders the LinkAja button and handles one-time buyer approval in a pop-up. Request enablement approval. Partners must onboard sellers before payment because Progressive Onboarding is unsupported. Check seller, buyer-country and currency eligibility before rendering. Remove sandbox-only `testBuyerCountry` in live (lines 24–29, 45–47, 96–100, 236).

The server creates an Orders v2 order with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`. PayPal completes it automatically on buyer approval. In `onApprove`, read the order by ID. Manual capture returns `422 ORDER_COMPLETION_IN_PROGRESS` (lines 128, 155, 188).

Buyers may close checkout before the callback runs. Verify webhook signatures server-side, discard failed verification and fulfill idempotently on `PAYMENT.CAPTURE.COMPLETED`. `CHECKOUT.ORDER.APPROVED` indicates approval only (lines 222–230, 240).

## Integration detail

The SDK hosts only the buyer’s name field. Collect the required email address, phone country code and phone number separately and send them to the server for `payment_source.linkaja`. Set `payment_source.linkaja.country_code` to `ID` (lines 124–128).

## Related

- Company [[paypal]]
- Topic [[paypal-apm]]

## Raw Sources

- [[raw/paypal-new/linkaja/js-sdk-2026-12-26|December 26, 2026 website snapshot]]
