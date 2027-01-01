---
title: "Braintree PayPal integration overview (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/overview/android/v5"
raw_files:
  - "braintree/docs/guides/paypal/overview/android/v5-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, android]
---

## Overview

Braintree’s Android v5 guide helps merchants choose a PayPal payment flow. One-time checkout leaves the payment method unsaved. Vaulted payments save it for future purchases. For recurring payments, customers agree to billing terms at checkout and authorize recurring charges upfront. Lines 40–46 compare use cases, storage and checkout experiences.

**Drop-in SDK warning (lines 19–24).** Braintree dates deprecation to October 1, 2026, with no new features, improvements or bug fixes afterward. Payment processing remains supported until October 1, 2027, when SDK support ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree Android SDK as soon as possible.

> [!warning] Contradiction in Drop-in lifecycle dates
> **Website and README dates reconciled 2026-12-28.** The [[source-github-braintree-android-drop-in|Android Drop-in README]] at `72c0586` and `55fc0bd` used September 1 in both years. At `279ec67` the notice and v6 table agree with this December 26 guide: deprecated October 1, 2026 and unsupported October 1, 2027. Processing may be suspended from the latter date; it does not necessarily stop that day.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/overview/android/v5-2026-12-26|December 26, 2026 website snapshot]]
