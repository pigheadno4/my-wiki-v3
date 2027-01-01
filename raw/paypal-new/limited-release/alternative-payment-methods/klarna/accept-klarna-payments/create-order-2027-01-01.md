<!-- Source URL: https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order.md -->
<!-- Fetched: 2027-01-01 -->
<!-- Discovery: paypal-new linked supplement -->

---
title: Create order
badges:
  - type: neutral
    text: LIMITED
---

# Create order (/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order)



Create an order to begin the Klarna payment process. Configure your order by selecting when [authorization occurs](#authorization-flows) and when [payment source details are provided](#payment-source-configuration) based on your business requirements.

## Authorization flows [#authorization-flows]

Choose when the payment authorization occurs:

* [Manual authorization](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization/): Requires a separate authorization call after buyer approval. You can either exclude `processing_instruction` or set it to `NO_INSTRUCTION`.
* **\[Recommended]** [Automatic authorization](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-auto-authorization/): Authorization happens immediately after buyer approval when `processing_instruction` is set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`.

Choose the appropriate authorization flow based on your integration needs. Manual authorization provides more control over the payment process, while automatic authorization streamlines the flow by combining order creation and authorization.

## Payment source configuration [#payment-source-configuration]

Choose when to include payment source details:

* **\[Recommended]** [Single-step flow](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization/#single-step-flow): Include payment source details (`payment_source.klarna`) in the create order request.
* [Multi-step flow](/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization/#multi-step-flow): Create order without payment source details. Add them during payment source confirmation or authorization.

Both flows are independent and can be combined based on your business requirements.

> **Note:** **Note**: The recommended approach is automatic authorization with a single-step flow for the simplest implementation.
