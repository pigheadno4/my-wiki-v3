---
title: "PayPal developer portal · Pay with PayPal for vaulted payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/best-practice/vaulted"
raw_files:
  - "paypal-new/v5/checkout/best-practice/vaulted-2026-12-26.md"
  - "paypal-new/v5/checkout/best-practice/vaulted-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

PayPal’s v5 checkout guide helps merchants store PayPal for frequent, low-value repeat purchases in mobile-first online-to-offline services such as ride-hailing and food delivery. It recommends vaulted payments for businesses averaging less than $40 per transaction and one-time payments for customer-initiated, nonrecurring purchases (lines 17–29).

During onboarding, PayPal recommends using its APIs to identify customers with a valid payment method saved in their PayPal wallet and preselecting PayPal for those customers (lines 35–42). For frictionless login, lines 46–52 recommend the PayPal Android or iOS SDK for native apps, the PopUp Bridge SDK for hybrid apps and a manually rendered secure webview for merchants without an SDK.

## Changes since July 15, 2026

July lines 44–49 and 53–57 discussed App Switch, described JavaScript SDK website support as coming soon and referred native apps to the PayPal Native SDK. December lines 46–54 name the Android and iOS SDKs for native apps and omit the App Switch guidance and website forecast, leaving availability unspecified.

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/best-practice/vaulted-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/best-practice/vaulted-2026-07-15|July 15, 2026 comparison snapshot]]
