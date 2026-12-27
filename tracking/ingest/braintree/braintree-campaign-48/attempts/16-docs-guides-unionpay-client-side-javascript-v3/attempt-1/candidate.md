---
title: "Braintree UnionPay client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/unionpay/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/unionpay/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, payment-methods, javascript]
---

## Overview

The JavaScript v3 guide deprecates the dedicated UnionPay integration and points to credit card processing through Discover (line 9). Businesses outside China must let customers choose the network for dual-branded cards. Route directly through UnionPay only on request (lines 15–17).

- Authorize with a client token and check card capabilities. Credit requires CVV and expiration and permits immediate or delayed settlement. Debit may omit those fields and supports only immediate settlement (lines 21–30, 45–47).
- Enroll before tokenization. Enrollment locks the card number and expiration. Pass the enrollment ID and any required SMS code, omit `validate`, and send the nonce to the server (lines 150–156, 324, 559–582). Enrollment handles validation. Credit card AVS and CVV rules are ignored (line 703).
- The converted capture leaves reference templates unresolved and comments out closing syntax in some examples (lines 413, 571, 596, 697).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-methods]]

## Raw Sources

- [[raw/braintree/docs/guides/unionpay/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
