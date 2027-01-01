---
title: "Braintree PayPal integration overview (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/overview/ios/v7"
raw_files:
  - "braintree/docs/guides/paypal/overview/ios/v7-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, ios]
---

## Overview

The December 26, 2026 guide helps merchants choose a PayPal payment flow for the Braintree iOS v7 SDK. One-time checkout leaves the payment method unsaved. Vaulted purchases save it for future use after initial authorization. Recurring payments store it for recurring billing with the customer’s upfront agreement to billing terms at checkout. Lines 34–44 compare use cases, storage and authorization.

**Drop-in SDK warning (lines 19–24).** Deprecation began October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when SDK support ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree iOS SDK.

> [!warning] Contradiction in Drop-in lifecycle dates
> **Resolved 2026-12-28.** The [[source-github-braintree-ios-drop-in|iOS Drop-in README]] at `ae66bc6` used September 1 in both years. At `42749c1` the notice and v9 table agree with this December 26 guide: deprecated October 1, 2026 and unsupported October 1, 2027. Processing may be suspended from the latter date; it does not necessarily stop that day.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/overview/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
