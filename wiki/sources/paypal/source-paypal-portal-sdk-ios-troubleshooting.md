---
title: "PayPal developer portal · iOS SDK · Troubleshooting"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/ios/troubleshooting"
raw_files:
  - "paypal-new/sdk/ios/troubleshooting-2026-12-26.md"
tags: [paypal, ios-sdk]
---

## Overview

The December 26, 2026 guide helps iOS developers diagnose PayPal Mobile SDK v3.0.0 integration problems by symptom and verify each fix (lines 7–20).

- Call `createPayPalSession()` on `PayPalClient` in the button action before `start()` or `vault()`. For checkout, prepare the session before or alongside order creation. For saving without purchase, the [[source-paypal-portal-sdk-ios-add-payment-methods-paypal-checkout|PayPal Checkout guide]] starts a `.vaultWithoutPurchase` session before server setup-token creation and `vault()`. Check the environment and required `merchantID`, which differs from `clientID` (lines 36–46).
- If the buyer never returns, check Universal Link association and return/cancel domains. If the buyer returns but the completion handler never fires, forward the URL to `PayPalClient` using `handleReturnURL(url)` (lines 52–62).
- Check for `paypal` in `LSApplicationQueriesSchemes`. Browser fallback can be expected if the buyer is ineligible or outside the US, the PayPal app is absent, or the identity email differs from the signed-in account (lines 64–68).
- PayPal and Card cancellations surface as `.failure`. Check the corresponding checkout, vault or Card 3D Secure cancellation helper before treating the result as an error (lines 74–78).

## Integration detail

For Card 3D Secure, `approveOrder()` checks for a genuine PayPal Helios `flow=3ds` page before opening the challenge URL. The weaker `vault()` check only confirms that the URL contains `helios` (December 26, line 82).

## Related

- Company [[paypal]]
- Topic [[paypal-ios-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/ios/troubleshooting-2026-12-26|December 26, 2026 website snapshot]]
