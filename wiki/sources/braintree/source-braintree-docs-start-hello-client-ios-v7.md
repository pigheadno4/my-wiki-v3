---
title: "Braintree Client setup (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/hello-client/ios/v7"
raw_files:
  - "braintree/docs/start/hello-client/ios/v7-2026-12-26.md"
tags: [braintree, ios-sdk, ios]
---

## Overview

The December 26, 2026 client setup guide states that Braintree iOS v7 does not support Drop-In UI and directs developers to the iOS v5 documentation for setup (line 32).

- Line 18 warns of complete customer traffic failure unless developers retire affected app versions or force an upgrade by the March 30, 2026 SSL certificate expiration. The warning covers iOS and Android but specifies upgrade versions only for Android.
- Lines 22–26 date Drop-in SDK deprecation to October 1, 2026, ending feature updates, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when assistance ends and processing may be suspended at any time. Braintree directs developers to migrate to the Braintree iOS SDK.

> [!warning] Contradiction in Drop-in lifecycle dates
> **Resolved 2026-12-28.** The [[source-github-braintree-ios-drop-in|iOS Drop-in README]] at `ae66bc6` used September 1 in both years. At `42749c1` the notice and v9 table agree with this December 26 guide: deprecated October 1, 2026 and unsupported October 1, 2027. Processing may be suspended from the latter date; it does not necessarily stop that day.

## Related

- Company [[braintree]]
- Topic [[braintree-ios-sdk]]

## Raw Sources

- [[raw/braintree/docs/start/hello-client/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
