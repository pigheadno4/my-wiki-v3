---
title: "PayPal developer portal · Create a partner referral URL and client token"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/create-onboarding-credentials"
raw_files:
  - "paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Platforms initialize the Partner SDK for embedded merchant onboarding with a referral URL and a browser-safe client token. Use a valid access token to create the referral. The guide requires `tracking_id` in prose but leaves it unmarked in the table. Without `SHARE_DATA_CONSENT`, PayPal does not store customer data (lines 19, 86–92).

Save the single-use `action_url`. The table calls it a self-link, but the example distinguishes it from `self`, which supports GET to reinitialize it (lines 61–73, 100–101).

Request `client_token` server-side with `sdk_init` and root domains only. Verify the returned `access_token` is a client token before passing it to the SDK. It expires after nine hours. Keep standard access tokens server-side (lines 109–119, 154–166).

## Changes since July 15, 2026

December line 165 documents a nine-hour client token lifetime, replacing the 15 minutes stated in July line 158. Both sample responses show 32,400 seconds (July line 145, December line 145).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/create-onboarding-credentials-2026-07-15|July 15, 2026 comparison snapshot]]
