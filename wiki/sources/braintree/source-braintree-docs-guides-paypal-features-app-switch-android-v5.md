---
title: "Braintree PayPal App Switch (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/features/app-switch/android/v5"
raw_files:
  - "braintree/docs/guides/paypal/features/app-switch/android/v5-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, android]
---

## Overview

The December 26, 2026 Android v5 guide limits PayPal App Switch to US merchants using Pay Now for one-time checkout, saved payments or saving with purchase. One-time Continue is unsupported. Enable PayPal, complete onboarding, register and configure App Links, and enable switching on the request. After launch, the SDK attempts to switch for eligible buyers with PayPal installed, otherwise falling back to the web (lines 28–45, 73–84).

- Saving with purchase requires buyer approval of both actions and a server-side sale with `storeInVaultOnSuccess` set to true (lines 225–261).
- Register each App Link path using `pathPrefix` to prevent `NoResult` and failed OneTouch or long-lived returns. Contact PayPal support for production enablement (lines 366–393).
- The March 30, 2026 certificate expiry warning directs Android merchants to SDK 4.45.0+ or 5.0.0+ to avoid SSL/TLS failures (lines 17–24).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/features/app-switch/android/v5-2026-12-26|December 26, 2026 website snapshot]]
