---
title: "Braintree 3DS Authentication Insight (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/authentication-insight/android/v5"
raw_files:
  - "braintree/docs/guides/3d-secure/authentication-insight/android/v5-2026-12-26.md"
tags: [braintree, 3d-secure, android]
---

## Overview

Braintree’s Android v5 guide describes how merchants use Authentication Insight to decide whether to perform 3D Secure verification with a payment method nonce. For the supplied nonce and merchant account, `psd2` indicates likely PSD2 SCA scope and requires 3D Secure. `unregulated` indicates no SCA regulation is believed to apply. `unavailable` means scope could not be determined (lines 16–30).

Request insight with the merchant account ID during card tokenization. The prose names `authenticationInsightRequested`, while Kotlin sets `isAuthenticationInsightRequested` to `true` (lines 34–55). For vaulted methods, server examples request insight when creating a nonce from the payment method token and specify the merchant account ID (lines 65–142). The Node example has malformed object syntax (lines 110–113). Lines 153–155 merge Irish test card results with their acquirer-country conditions.

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/authentication-insight/android/v5-2026-12-26|December 26, 2026 website snapshot]]
