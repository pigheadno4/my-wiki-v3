<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/zip/accept-zip-payments/notify-buyer.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Notify buyer of payment success
badges:
  - type: neutral
    text: LIMITED
---

# Notify buyer of payment success (/limited-release/alternative-payment-methods/zip/accept-zip-payments/notify-buyer)



After a successful Zip payment, notify the buyer that the transaction is complete. You can do this by:

* Displaying a confirmation message on your checkout page showing the Zip payment schedule.
* Sending an order confirmation email with payment details.
* Updating your internal order status and triggering fulfillment.

> **Note:** **Note:** Since Zip uses automatic capture with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`, the payment is fully processed once the buyer approves. You receive full payment upfront while buyers pay Zip according to their selected payment plan.
