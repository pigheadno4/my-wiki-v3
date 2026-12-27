---
title: "Braintree ACH Direct Debit client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/ach/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/ach/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, payment-methods, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide limits ACH Direct Debit to eligible merchants and excludes Drop-in UI. The client collects customer consent and tokenizes bank details. The server must vault and verify the account before using its payment method token. A one-time charge using an unverified account nonce fails (lines 23–38).

- Network check requires the consumer notice at lines 42–52 for `PROCESSOR_DECLINED` codes 2046 or 2092. Micro-transfers allow five confirmation attempts and require confirmation and settlement. Independent check automatically sets `verified` (lines 54–77).
- Display the exact standing or one-time mandate near the final purchase button and pass it as `mandateText`. Lines 233–252 retain escaped placeholders. Examples at lines 272 and 297 abbreviate the wording.
- Scripts show 3.147.0, while the Client link points to 3.92.1 (lines 88–106).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-methods]]

## Raw Sources

- [[raw/braintree/docs/guides/ach/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
