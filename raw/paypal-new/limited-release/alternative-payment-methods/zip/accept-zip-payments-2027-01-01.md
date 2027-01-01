<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Accept Zip payments
badges:
  - type: neutral
    text: LIMITED
---

# Accept Zip payments (/limited-release/alternative-payment-methods/zip/accept-zip-payments)



To accept Zip payments with PayPal, follow these steps in order:

1. [Create order](/limited-release/alternative-payment-methods/zip/accept-zip-payments/create-order/): Send a request with `intent` set as `CAPTURE` and Zip as the payment source to create an order for buyer approval.
2. [Redirect buyer](/limited-release/alternative-payment-methods/zip/accept-zip-payments/redirect-buyer/): Use the payer-action link from the order response to redirect your buyer to Zip's platform for payment approval.
3. Payment completion &#x2A;*:** Payment is automatically captured immediately upon buyer approval. No additional capture call is required.
4. [Track payment status](/limited-release/alternative-payment-methods/zip/accept-zip-payments/track-payment-status/): Monitor payment completion using webhooks for real-time updates or poll the Orders API if webhooks are unavailable.
