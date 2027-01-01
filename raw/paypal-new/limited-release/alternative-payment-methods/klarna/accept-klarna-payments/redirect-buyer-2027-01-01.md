<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Redirect buyer for purchase approval
badges:
  - type: neutral
    text: LIMITED
---

# Redirect buyer for purchase approval (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/redirect-buyer)



After successful order creation, extract the `payer-action` link from the  `links` array in the [Create order](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/) response.

When the buyer chooses to pay with Klarna, redirect them to this URL. This sends the buyer to Klarna's Hosted Payment Page (HPP).

If the buyer approves the payment:

* The buyer is redirected to your `return_url`.
* The CHECKOUT.ORDER. APPROVED webhook is triggered.
* **Automatic authorization**: PayPal creates the authorization automatically.
* **Manual authorization**: Order status changes to `APPROVED`, ready for authorization.

If the buyer cancels or an error occurs:

* The buyer is redirected to your `cancel_url`.
* Order status remains `PAYER_ACTION_REQUIRED`.

### Next steps [#next-steps]

* **Automatic authorization**: Use the authorization ID from the response to capture the payment.
* **Manual authorization**: Call POST `/v2/checkout/orders/{order_id}/authorize` with Klarna payment source.
