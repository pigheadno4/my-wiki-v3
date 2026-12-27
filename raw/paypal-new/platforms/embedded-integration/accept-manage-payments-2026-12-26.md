<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/accept-manage-payments.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept and manage payments with embedded integration
description: Find the guides for accepting payments, capturing, refunding,
  resolving disputes, and generating reports.
---

# Accept and manage payments with embedded integration (/platforms/embedded-integration/accept-manage-payments)



Use the following topics to accept payments and manage payment operations for your merchants.

## Accept payments [#accept-payments]

Integrate payment methods and checkout flows for your merchants. For more information, see [Accept payments](/platforms/checkout/standard/).

> **Note:** **Note**: Fastlane is available by default with the Expanded Checkout solution on embedded integration and requires no additional steps to enable.

## Capture and instant transfer [#capture-and-instant-transfer]

Capture authorized payments and transfer money. For more information, see [Immediate capture](/platforms/checkout/immediate-capture/).

## Manage refunds [#manage-refunds]

Process refunds for transactions at any stage of the payment flow using the Refunds API.

Include the `PayPal-Partner-Attribution-Id` header for tracking and the `PayPal-Auth-Assertion` header, which contains a JSON Web Token (JWT), for merchant authentication. For JWT creation guidance, see [API requests](/api/rest/requests/#paypal-auth-assertion). For more information, see the [Refunds API](/api/payments/v2/captures-refund).

## Manage disputes [#manage-disputes]

Implement customer dispute resolution for your platform. For more information, see [Manage disputes and chargebacks](/platforms/disputes/overview/).

## Generate reports [#generate-reports]

Generate daily reports for transaction reconciliation, revenue management, and operational insights. For more information, see [Reports](/platforms/reports/partner-reports-overview/).
