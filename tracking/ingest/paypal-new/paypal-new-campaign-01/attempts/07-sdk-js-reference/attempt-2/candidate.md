---
title: "PayPal developer portal · JavaScript SDK v6 reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/reference"
raw_files:
  - "paypal-new/sdk/js/reference-2026-12-26.md"
  - "paypal-new/sdk/js/reference-2026-07-15.md"
tags: [paypal, web-sdk]
---

## Overview

The December 26, 2026 PayPal JavaScript SDK v6 reference covers web checkout eligibility, sessions, callbacks and buttons. Check transaction eligibility before displaying buttons. For one-time PayPal payments, use `onApprove` to capture or authorize on your server. Subscriptions require a plan and a promise resolving to an object containing `subscriptionId` (lines 490–538).

- Inline fields require `card-fields` and an `advanced_cards` eligibility check (lines 1626–1633). Guest checkout requires `paypal-guest-payments`. Its example checks `card`. Guest `start` lists only `auto`, without establishing rejection of other modes (lines 1893–1899, 1991–1997, 2020–2026). General presentation modes appear separately at lines 1032–1063.
- Apple Pay session creation documents a promise, but the example uses the result without awaiting it (lines 733, 801, 836).

## Changes since July 15, 2026

The July guest `start` table listed `auto` as the default alongside `modal`, `popup` and `redirect` (July line 1981). December lists only `auto` for guest payments (December line 1995) and expands the eligibility list to distinguish basic `card` from `advanced_cards` for inline fields and include Apple Pay and Google Pay (July lines 114–122, December lines 120–136).

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/js/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/reference-2026-07-15|July 15, 2026 comparison snapshot]]
