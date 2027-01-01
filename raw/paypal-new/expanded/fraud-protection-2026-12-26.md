<!-- Source URL: https://developer.paypal.com/expanded/fraud-protection.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Fraud protection
description: Use PayPal's fraud protection to reduce chargebacks. Benefit from
  machine learning, real-time filters, and actionable recommendations to
  safeguard your business.
---

# Fraud protection (/expanded/fraud-protection)



Fraud protection is a robust risk management toolkit for PayPal merchants who have integrated Advanced Credit and Debit Card Payments.

Fraud causes many problems for digital business, such as chargebacks and penalty fees. Fraud protection automatically accepts good transactions and rejects fraudulent ones, helping to reduce chargebacks and false positives.

The adaptive machine learning engine monitors card transactions on your website or mobile app to learn new fraud patterns and improve the machine learning models' performance.

Fraud protection provides insight and control through:

* Out-of-the-box filters tuned for your business
* Simulated filter impact before you activate the service
* Real-time actionable filter recommendations
* Dashboard and visualization

> **Note:** Important: Fraud protection is available through your PayPal Business account and requires no additional onboarding or integration.

## Enable fraud protection tool [#enable-fraud-protection-tool]

1. Log into your [PayPal business account](https://www.paypal.com).
2. In the App Center, go to Manage Risk > Fraud Protection > Get Started.
3. Select Enable Fraud Protection to launch the Fraud Protection tool.

## Ensure optimal performance [#ensure-optimal-performance]

Send the following fields in the transaction payload:

1. [Buyer's phone number](/api/orders/v2#definition-payer).
2. [Buyer's email](/api/orders/v2#definition-payer).

## Next steps [#next-steps]

> ### Test in PayPal sandbox [#test-in-paypal-sandbox]
>
> [A self-contained, virtual testing environment.](/sandbox-testing/overview)

> ### Go live [#go-live]
>
> [Move from PayPal's production environment to go live.](/api/rest/production/)
