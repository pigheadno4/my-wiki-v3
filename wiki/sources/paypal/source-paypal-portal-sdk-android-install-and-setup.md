---
title: "PayPal developer portal · Android SDK · Install and set up"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/install-and-setup"
raw_files:
  - "paypal-new/sdk/android/install-and-setup-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

The guide covers one-time setup of PayPal Mobile SDK v3 for Android without specifying an exact release. Developers need a PayPal developer account, client ID, merchant ID and Android Studio targeting Android SDK 23+. The merchant’s server must support order creation and capture through Orders v2. The setup guide calls for server-side setup and payment token creation through Payment Method Tokens v3 for vault flows (lines 20–27). The [[source-paypal-portal-sdk-android-add-payment-methods-card|card]] and [[source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout|PayPal Checkout]] guides distinguish saving without purchase through a setup token from saving with purchase through Orders v2 vault attributes and token retrieval after capture.

- Add `fraud-protection` and the feature modules you use. Reuse one `CoreConfig` across clients with the required encrypted merchant account ID. Switch from `SANDBOX` to `LIVE` for production (lines 29–61).
- For PayPal Checkout, register the App Link on the activity handling the buyer’s return before testing verified HTTPS links. App Switch requires at least one nonblank `returnAppUrl` or `fallbackSchemeUrl`. PayPal recommends registering both, with a separate intent filter for the fallback scheme (lines 63–99). Card (ACDC) does not require App Links (line 109).

## Integration detail

If Android cannot verify the App Link, it opens the buyer’s return in a browser and checkout completes through the in-browser path. The verification checklist covers `android:autoVerify`, the domain’s `assetlinks.json` and the buyer’s *Open supported links* setting (lines 101–107).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/install-and-setup-2026-12-26|December 26, 2026 website snapshot]]
