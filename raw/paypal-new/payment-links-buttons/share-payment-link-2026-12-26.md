<!-- Source URL: https://developer.paypal.com/payment-links-buttons/share-payment-link.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Share a payment link or QR
description: Share a payment link with customers and verify they can complete payment.
badges:
  - type: neutral
    text: No-code
  - type: neutral
    text: UI Editor
---

# Share a payment link or QR (/payment-links-buttons/share-payment-link)



Share a payment link with customers through email, text message, social media, or your website. When customers open the link, they are directed to the PayPal payment page where they can complete their payment.

## Prerequisites [#prerequisites]

* [PayPal business account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483)
* (Optional) [PayPal sandbox account](https://www.sandbox.paypal.com/signin) to test the payment link before using it in production

## Share a payment link [#share-a-payment-link]

1. Log in to your [PayPal business account](https://www.paypal.com/business/open-business-account?_ga=2.49411041.673139926.1760916697-1259758161.1760473483).
2. From the navigation menu, select **Sales** > **Payment Links and Buttons**.
3. Locate the payment link you want to share, select the three-dot menu, and select **Copy URL**.

## Generate QR code [#generate-qr-code]

Customers can scan a QR code to open the same payment page as your payment link.

1. Log in to your PayPal Business account.
2. From the navigation menu, select **Sales** > **Payment Links and Buttons**.
3. Locate the payment link you want to share, select the three-dot menu, and select **View**.
4. Select the **QR code** > **Download QR code** to share the QR code with customers for in-person or offline payments.

The QR code doesn't expire. If you delete the payment link, scanning the code redirects customers to a **Page not found** error.

## Test your payment link or QR code [#test-your-payment-link-or-qr-code]

Test your payment link or QR code by following these steps before sharing it with customers:

1. Open the payment link (or scan the QR code) and confirm the correct product name, price, and payment options appear.
2. Complete a test payment:
   * Use a low-value transaction if testing in live mode.
   * Use a sandbox buyer account if testing in sandbox.
3. Confirm the payment completes successfully and appears in your Dashboard activity.
4. If **Auto-return** is set, confirm customers are redirected to the correct URL.

## Common issues [#common-issues]

**Customer cannot see all payment methods**

* Payment method availability depends on the customer's country and eligibility. Not all payment methods appear for every buyer.
