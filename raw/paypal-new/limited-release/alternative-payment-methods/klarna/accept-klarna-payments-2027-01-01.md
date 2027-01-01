<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Accept Klarna payments
badges:
  - type: neutral
    text: LIMITED
---

# Accept Klarna payments (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments)



To accept Klarna payments with PayPal, follow these steps in order:

1. [Create order](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/): Send a request with `intent` set as `AUTHORIZE` and Klarna as the payment source to create an order for buyer approval.
2. [Redirect buyer](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer/): Use the payer-action link from the order response to redirect your buyer to Klarna's Hosted Payment Page (HPP) for payment approval.
3. [/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment/](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment/)[Authorize payment](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment/)[/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment/](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/authorize-payment/): After buyer approval, authorize the payment to capture funds.
4. [Capture payment](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/capture-payment/): Capture the authorized payment when you're ready to fulfill the order.
5. [Track payment status](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/track-payment-status/):Monitor payment completion using webhooks for real-time updates or poll the Orders API if webhooks are unavailable.
