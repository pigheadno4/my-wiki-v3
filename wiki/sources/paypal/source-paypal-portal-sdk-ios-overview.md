---
title: "PayPal developer portal · iOS SDK · Overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/overview"
raw_files:
  - "paypal-new/sdk/ios/overview-2026-12-26.md"
  - "paypal-new/sdk/ios-2026-07-15.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 PayPal Mobile SDK v3 overview explains how iOS checkout divides buyer approval and order processing. Obtain the client ID and merchant ID and enable payment methods in the Developer Dashboard. The app renders payment UI before creating an order. When the buyer initiates payment, the server creates the order through Orders v2 and the app passes its ID to the SDK (lines 28–31, 45–47, 58).

- For PayPal, call `createPayPalSession()` before `start()` or `vault()` to avoid a session-not-started error. Cards skip that session. The app builds and validates card fields, and the SDK handles required 3D Secure challenges through `ASWebAuthenticationSession` (lines 37, 48, 52–56).
- PayPal decides app-switch eligibility server-side. Pass return and cancel URLs through SDK configuration, matching the registered associated domain’s host and path prefix (lines 32, 38–39, 59).
- The SDK reports success, cancellation or failure. After approval, the server still captures the order. For saving without purchase, the overview says to store the setup token. The [[source-paypal-portal-sdk-ios-install-and-setup|iOS setup guide]] also requires server-side creation of a payment token through Payment Method Tokens v3 before future charges. On cancellation, return the buyer to checkout (lines 49–50, 57).

## Related July 15, 2026 guide

The July guide at `/sdk/ios` describes `PayPalWebCheckoutClient.start()` and delegate callbacks for browser checkout (July lines 284–288, 384–403). The December overview at the different URL `/sdk/ios/overview` identifies Mobile SDK v3 and requires a PayPal session before `start()` or `vault()`, while cards skip that session (December lines 11–14, 52–56).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/overview-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/ios-2026-07-15|July 15, 2026 related guide, different URL]]
