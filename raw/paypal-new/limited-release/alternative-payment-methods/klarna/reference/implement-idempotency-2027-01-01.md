<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/reference/implement-idempotency.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Implement idempotency
badges:
  - type: neutral
    text: LIMITED
---

# Implement idempotency (/limited-release/alternative-payment-methods/klarna/reference/implement-idempotency)



To prevent duplicate captures or order creation in failure scenarios, implement idempotency:

* Set a unique `PayPal-Request-Id` header for each API call.
* Reuse the same ID when retrying after network issues or `5xx` server errors.
* If a duplicate request is made with the same ID, PayPal returns the existing result instead of processing it again.

For more information, see
[PayPal-Request-Id](/api/rest/requests/#link-paypalrequestid).
