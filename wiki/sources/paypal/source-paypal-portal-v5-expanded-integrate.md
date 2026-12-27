---
title: "PayPal developer portal · Integrate Card Fields"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/expanded/integrate"
raw_files:
  - "paypal-new/v5/expanded/integrate-2026-12-26.md"
tags: [paypal, expanded-checkout]
---

## Overview

PayPal’s December 26, 2026 guide covers branded credit and debit card entry in HTML and React for troubleshooting existing JavaScript SDK v5 `CardFields` integrations only. It directs new integrations to v6 and `HostedFields` users to separate instructions (lines 18–30).

- Obtain a client ID and secret. The Server SDK uses them to retrieve OAuth tokens automatically and defaults to sandbox. Both front ends mark `buyer-country` and `currency` as sandbox-only (lines 30, 51–52, 310, 665–670).
- Card fields appear only for eligible payments. The HTML example checks `isEligible()` before rendering. React offers a default form or individual fields (lines 99, 151–180, 318–330).
- For 3D Secure, the guide limits support to countries with a PSD2 mandate. In the Create order payload, `SCA_ALWAYS` requests authentication every time and `SCA_WHEN_REQUIRED` only when regionally mandated (lines 281–288, 640–647).
- The merchant server creates an Orders v2 order. Although the prose describes `onApprove` as following payment completion, both examples use it to request server capture by order ID after payer confirmation. The sandbox PayPal test describes the redirect as completion but also instructs merchants to verify receipt in account activity for both payment methods (lines 103, 222–242, 336, 422–449, 649–688, 1713–1729).

## Integration detail

Both front-end examples describe `INSTRUMENT_DECLINED` as recoverable and mention `actions.restart()` in comments, but their handlers throw on any returned error detail without calling restart (lines 232–253 and 435–460).

## Related

- Company [[paypal]]
- Topic [[paypal-expanded-checkout]]

## Raw Sources

- [[raw/paypal-new/v5/expanded/integrate-2026-12-26|December 26, 2026 website snapshot]]
