---
title: "PayPal developer portal · Universal Commerce Protocol integration with PayPal"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/agent-ready/universal-commerce-protocol-with-paypal"
raw_files:
  - "paypal-new/agent-ready/universal-commerce-protocol-with-paypal-2026-12-26.md"
tags: [paypal, agentic-commerce]
---

## Overview

PayPal merchants on direct, connected or embedded integrations can use Google Pay for Universal Commerce Protocol (UCP) checkout in Google AI Mode (Gemini) through Orders v2. The guide requires an active PayPal merchant account with Google Pay enabled, completed UCP merchant registration with Google and familiarity with Orders v2 and `payment_source.google_pay` (lines 15–26).

- Configure `PAYMENT_GATEWAY` with `gateway` set to `paypalppcp` and `gatewayMerchantId` set to the individual merchant’s encrypted PayPal account ID. UCP supports only `PAN_ONLY`. PayPal’s tokenization specification needs no SDK version or tokenization key (lines 84–90).
- Google tokenizes server-side and sends an encrypted ECv2 string to the merchant’s checkout completion endpoint. The instruction to forward it exactly as received (line 125) means preserving the original string before Base64 encoding. Do not parse, decrypt or call `JSON.stringify` on it. Put the Base64 result in `payment_source.google_pay.token` for PayPal to decode and decrypt (lines 19, 94, 165–167).
- Post the token inline to `/v2/checkout/orders` without a separate payment-source confirmation. `CAPTURE` creates the order and captures payment. `AUTHORIZE` leaves capture to the merchant later (lines 129–145). The `CAPTURE` example shows separate order and capture IDs, both with `COMPLETED` status (lines 191–218).

## Integration detail

For Google Pay UCP orders, include `Prefer: return=representation` to receive the `captures` array. Generate a unique `PayPal-Request-Id` for each request and reuse it when retrying that request to avoid creating a duplicate order (lines 182–187).

## Related

- Company [[paypal]]
- Topic [[agentic-commerce]]

## Raw Sources

- [[raw/paypal-new/agent-ready/universal-commerce-protocol-with-paypal-2026-12-26|December 26, 2026 website snapshot]]
