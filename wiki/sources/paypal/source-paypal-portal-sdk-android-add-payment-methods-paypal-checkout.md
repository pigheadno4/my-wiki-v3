---
title: "PayPal developer portal · Android SDK · Accept a PayPal payment"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/android/add-payment-methods/paypal-checkout"
raw_files:
  - "paypal-new/sdk/android/add-payment-methods/paypal-checkout-2026-12-26.md"
tags: [paypal, android-sdk]
---

## Overview

The Android Mobile SDK v3 guide covers PayPal Checkout and saving a buyer’s PayPal account. Install `paypal-payments` and `payment-buttons` and configure `PayPalClient` (lines 71–80).

- For one-time checkout or saving with purchase, call `createPayPalSession()` with `ORDER_ID` on tap, before or alongside server-side Orders v2 creation. Collect device data before order creation and send the metadata ID with the request. Call `start()` with the order ID after initiating the session (lines 24–30, 109–150).
- `start()` and `vault()` callbacks report challenge launch only. Forward the return intent to `finishStart()` for checkout. On approval with an order ID, capture server-side to complete payment (lines 179–187, 307–335).
- Saving with purchase requires vault attributes and return and cancel URLs. Although line 239 says approval completes the purchase, lines 181 and 331 direct merchants to capture. Retrieve the vaulted token server-side after capture (lines 217–239).
- To save without purchase, start a `VAULT_ID` session, create a setup token server-side, call `vault()` and store the approval session ID from `finishVault()` (lines 241–283, 337–347). This identifies approval. The [[source-paypal-portal-sdk-android-install-and-setup|setup guide]] and [[source-paypal-portal-sdk-android-save-without-purchase-paypal|wallet guide]] require the server to exchange the approved setup token for a payment token for future charges.
- App Switch requires a US merchant and buyer, an eligible integration, a physical device with PayPal installed, matching buyer email, extended login and fingerprint enabled. Otherwise checkout uses a Chrome Custom Tab. Contact PayPal for production enablement (lines 351–362, 383).

## Integration detail

Pay Later and PayPal Credit support one-time checkout and saving with purchase. Neither supports saving without purchase. App code uses `PayPalCheckoutFundingSource` to track the buyer’s selection and map it to the corresponding API value. The merchant’s server sets `payment_source.paypal.experience_context.payment_method_selected` to that value when creating the order. The SDK does not pass the enum to any `PayPalClient` method (December lines 288–300).

## Related

- Company [[paypal]]
- Topic [[paypal-android-sdk]]

## Raw Sources

- [[raw/paypal-new/sdk/android/add-payment-methods/paypal-checkout-2026-12-26|December 26, 2026 website snapshot]]
