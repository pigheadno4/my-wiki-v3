<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/handle-errors.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Handle payment errors
badges:
  - type: neutral
    text: LIMITED
---

# Handle payment errors (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/handle-errors)



When a Klarna payment fails, PayPal sends webhook notifications to inform your system of the failure.

* **Listen for webhook events**: Monitor the following webhooks for Klarna payment failures:
  * PAYMENT.CAPTURE.DENIED: Payment capture failed after buyer approval.
  * CHECKOUT.ORDER.DECLINED: Order declined during payment processing.
  * CHECKOUT.PAYMENT-APPROVAL.REVERSED: A problem occurred after buyer approval and before auto-capture completion. Notify your buyer of the problem and the reversed order. See [Handle uncaptured payments](/v5/checkout/uncaptured-payments) for required actions.
* **Extract failure details**: Check reason for failure in webhook payload.
* **Display appropriate message**: Show localized error message to user.
* Offer next steps.
