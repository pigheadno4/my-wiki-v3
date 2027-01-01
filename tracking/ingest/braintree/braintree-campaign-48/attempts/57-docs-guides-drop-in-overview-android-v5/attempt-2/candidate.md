---
title: "Braintree Drop-in overview (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/drop-in/overview/android/v5"
raw_files:
  - "braintree/docs/guides/drop-in/overview/android/v5-2026-12-26.md"
tags: [braintree, android-sdk, android]
---

## Overview

The Android v5 guide describes Drop-in’s ready-made card form and optional payment buttons. Braintree advises merchants operating in Finland to display non-credit payment methods first and credit-based methods last at checkout (line 28). When a user successfully completes the UI, client code obtains a payment method nonce for server use. Line 26 merges Apple Pay and Google Pay button lists and does not establish Apple Pay availability on Android.

**Migration warning (lines 18–22).** Drop-in was deprecated October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when SDK assistance ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree Android SDK.

Lines 36–57 describe typical SAQ A eligibility and merchant responsibility for card, PayPal and Venmo tokenization in custom integrations.

## Related

- Company [[braintree]]
- Topic [[braintree-android-sdk]]

## Raw Sources

- [[raw/braintree/docs/guides/drop-in/overview/android/v5-2026-12-26|December 26, 2026 website snapshot]]
