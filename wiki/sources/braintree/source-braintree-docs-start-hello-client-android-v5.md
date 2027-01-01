---
title: "Braintree Client setup (Android v5)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/hello-client/android/v5"
raw_files:
  - "braintree/docs/start/hello-client/android/v5-2026-12-26.md"
tags: [braintree, android-sdk, android]
---

## Overview

The December 26, 2026 client setup guide says Android SDK v5 does not support Drop-In UI and directs developers to Android v4 documentation for Drop-In setup (line 36).

- Lines 18–20 warn that all customer traffic would fail unless developers retired affected app versions or forced upgrades by the March 30, 2026 SSL certificate expiry. The guide recommends Android SDK 4.45.0+ or 5.0.0+.
- Lines 26–30 date Drop-in SDK deprecation to October 1, 2026, ending new features, improvements and bug fixes. Payment processing support continues until October 1, 2027, when assistance ends and processing may be suspended at any time. The guide directs developers to migrate to the Braintree Android SDK.

> [!warning] Contradiction in Drop-in lifecycle dates
> **Website and README dates reconciled 2026-12-28.** The [[source-github-braintree-android-drop-in|Android Drop-in README]] at `72c0586` and `55fc0bd` used September 1 in both years. At `279ec67` the notice and v6 table agree with this December 26 guide: deprecated October 1, 2026 and unsupported October 1, 2027. Processing may be suspended from the latter date; it does not necessarily stop that day.

## Related

- Company [[braintree]]
- Topic [[braintree-android-sdk]]

## Raw Sources

- [[raw/braintree/docs/start/hello-client/android/v5-2026-12-26|December 26, 2026 website snapshot]]
