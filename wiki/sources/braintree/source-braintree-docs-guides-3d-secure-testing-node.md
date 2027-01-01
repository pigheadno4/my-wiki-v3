---
title: "Braintree 3DS sandbox testing (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/testing/node"
raw_files:
  - "braintree/docs/guides/3d-secure/testing/node-2026-12-26.md"
tags: [braintree, 3d-secure, node]
---

## Overview

Braintree’s Node.js guide maps sandbox test cards by brand to 3DS lookup, no-challenge, challenge and data-only outcomes (lines 28–213). Use expiration month `01` and the current year plus three. Braintree recommends disabling ad blockers because they can prevent device data collection (lines 18–22).

- A sandbox amount of `2099` simulates an issuer soft decline that may follow `Transaction.sale()` without 3DS authentication. The issuer may return `2099` or another soft decline code (line 26).
- A failed challenge moves from `challenge_required` after lookup to `authenticate_failed` after authentication. Merchants should request another payment method (line 170). The Cardinal SDK error on line 198 applies to web SDK testing.
- The Mastercard data-only test requires `dataOnlyRequested` for `data_only_successful` (lines 212–213).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/testing/node-2026-12-26|December 26, 2026 website snapshot]]
