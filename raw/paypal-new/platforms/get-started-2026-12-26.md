<!-- Source URL: https://developer.paypal.com/platforms/get-started.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate PayPal Complete Payments
description: Onboard your platform, choose a payment solution, build and test,
  complete the integration checklist, and go live.
---

# Integrate PayPal Complete Payments (/platforms/get-started)



Create an onboarding and payments solution for your marketplace or payments platform by following these steps, from onboarding your platform to going live.

## 1. Onboard your platform [#1-onboard-your-platform]

Complete the [platform information form](/platforms/overview#tell-us-about-your-platform) to tell PayPal about your platform and business, including the services and products your platform provides. PayPal uses this information to determine the most suitable integration for you. A PayPal representative evaluates your business needs and contacts you about your approval.

> **Info:** **Note:** The PayPal Complete Payments platform is available only to approved partners. Calls to the PayPal Complete Payments platform APIs without approval return a `401 Unauthorized` HTTP status code. You can call and test the PayPal Complete Payments platform APIs with your sandbox credentials before you are approved.

## 2. Configure your sandbox and live accounts [#2-configure-your-sandbox-and-live-accounts]

Log into your sandbox API caller account to create a Platform REST app and get your API credentials. Then, set up your live account. For instructions, see [Configure your sandbox and live accounts](/platforms/create-account/).

## 3. Choose your payment solution [#3-choose-your-payment-solution]

Decide how you want to accept payments and [select a solution](/platforms/overview#packaged-solutions) for your use case. Consider the following:

* How to onboard your sellers
* Which payment methods your sellers can use
* How to manage disputes and refunds
* How to generate reports

## 4. Build and test your integration [#4-build-and-test-your-integration]

Test your integration in the sandbox. Test seller onboarding, show specific payment methods, and configure back-end management. For demos, see the [PayPal Demo](https://demo.paypal.com/us/demo/home) and the [Interactive Buttons Demo](/checkout).

### Onboard sellers [#onboard-sellers]

Your sellers complete onboarding so they can accept PayPal payments on your platform.

There are 3 ways to onboard sellers:

* Onboard sellers before payment
* Onboard sellers after payment
* Build onboarding into software

PayPal recommends [onboarding your sellers before payment](/platforms/seller-onboarding/before-payment/) because it supports both the PayPal Checkout and Expanded Checkout solutions. This method has a few limitations and is the most common way to onboard sellers.

For more information, see [Onboard sellers overview](/platforms/seller-onboarding/).

### Process checkout [#process-checkout]

There are two packaged solutions for checkout: [PayPal Checkout](/platforms/checkout/standard/) and [Expanded Checkout](/platforms/checkout/advanced/).

#### PayPal Checkout [#paypal-checkout]

Add PayPal Checkout to your platform to:

* Add [Pay Later buttons](/pay-later/overview) and messaging to your checkout.
* Add the [Venmo button](/platforms/checkout/pay-with-venmo/) to your integration.

#### Expanded Checkout [#expanded-checkout]

This solution includes the PayPal Checkout solution and customizable credit and debit card fields.

### Manage back-end operations, disputes, and reporting [#manage-back-end-operations-disputes-and-reporting]

You can include the following in your back-end management:

* Issue a [refund](/platforms/checkout/issue-refund/).
* Include your [`PayPal-Partner-Attribution-Id`](/platforms/create-account/#bn-code) in your API call headers.
* Configure [webhook notifications](/api/rest/webhooks/event-names/) for all events, such as onboarding and transactions.
* Sellers handle their disputes in the PayPal Account Resolution Center. For more information, see [Understanding disputes](https://www.paypal.com/brc/article/customer-disputes-claims-chargebacks-bank-reversals).
* Create an [SFTP user account](/platforms/reports/sftp-access/) to access your reports. Use the [Transaction Search v1 API](/api/transaction-search/v1/) for custom reporting. For setup instructions, see [Generate reports](/platforms/reports/partner-reports-overview/).

## 5. Complete the integration checklist [#5-complete-the-integration-checklist]

Review and complete the [integration checklist](/platforms/integration-checklist). The checklist provides recommended practices.

## 6. Go live [#6-go-live]

Make sure you have completed the platform information form to become an approved partner. After you test your integration, contact your PayPal representative to go live. Share the email addresses and client IDs for your sandbox and live accounts with your PayPal representative. After you complete the integration checklist, a PayPal representative can copy your sandbox configuration to your live account.
