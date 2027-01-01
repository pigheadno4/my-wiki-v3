<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/website-payments-pro.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Website Payments Pro
---

# Website Payments Pro (/api/nvp-soap/payflow/website-payments-pro)



Website Payments Pro is an API-based solution that lets merchants and developers accept credit and debit cards directly on their website. Buyers paying with PayPal or [PayPal Credit®](https://financing.paypal.com/ppfinportal/helpCenter/overview) (formerly Bill Me Later® ) check out securely on PayPal.com. Website Payments Pro includes Direct Payment, Express Checkout, and additional PayPal solutions and tools — like Virtual Terminal, Fraud Management Filters, and reference transactions.

> **Note:** **Important**: PayPal isn't accepting new users for this feature, and we require existing users to upgrade to our Advanced Debit and Credit solution that supports EMV 3D Secure 2.0 for PSD2. Our Advanced Debit and Credit solution enables highly customizable custom-card fields and reduced PCI Compliance requirements. For more information, see [Set up Advanced Credit and Debit Card Payments](/platforms/checkout/advanced/integrate).

## Why use Website Payments Pro [#why-use-website-payments-pro]

Website Payments Pro includes the Direct Payment APIs. These enable merchants to:

|                                                                    |                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Personalize customers' experience**<br />                        | Design and host their checkout pages themselves.Keep customers on their website for credit card transactions. (Customers who choose to pay with the PayPal payment method would still be redirected to PayPal.com.)Authorize transactions in real-time.                                                                                   |
| **Get started accepting credit and debit cards**<br />             | Use pre-integrated with many popular shopping carts.Integrate the PayPal API into their website using PayPal's SDK toolkit or directly integrate with APIs using SOAP or Name Value pair format.                                                                                                                                          |
| **Offer PayPal customers a streamlined checkout experience**<br /> | Customize the look and feel of payment pages on the PayPal site to match their website.Eliminate the need for customers to enter personal details including shipping, billing, or payment information.Process customers' payments on PayPal's secure site.Automatically return customers to the merchant's website to complete the order. |
| **Accept phone, mail, fax payments**<br />                         | Includes [Virtual Terminal](/api/nvp-soap/payflow/virtual-terminal/), a web-based application that turns any computer into a credit card terminal. Merchants can log in to their PayPal account and enter offline credit card orders. (PayPal Virtual Terminal is not available in US territories.)                                       |
| **Get paid quickly**<br />                                         | After a payment is processed, receive payments in your PayPal account in minutes unlike other providers who can take from two to three days to deposit funds into your account.                                                                                                                                                           |
| **Stay informed with reporting**<br />                             | Choose from various reports, including transaction status and settlement.Customize reporting with APIs that integrate into merchants' back-office applications.Use post-authorization APIs to send transaction data to your back-end solution.                                                                                            |
| **Securely manage transactions**<br />                             | Use the Direct Payment API to flag potentially fraudulent transactions. Address Verification Service (AVS) and Card Security Code (CVV2) is built in.                                                                                                                                                                                     |
| **Set up recurring payments**                                      | Securely add recurring payments, storing and encrypting customers' information.With your customers' permission, bill their card for recurring payments without asking for their payment information again.Add the Recurring Billing Service which automatically debits customers' debit or credit cards. Available for an additional fee. |

## How to get started [#how-to-get-started]

To implement Website Payments Pro:

1. Verify your account status. Go to your PayPal Profile under **My settings** and verify that your **Account Type** is **Business**, or upgrade your account.

2. Complete the Website Payments Pro application.  PayPal reviews your application (typically within 2 business days).  You can begin integration with PayPal sandbox environment while you are being approved, but remember that you must be approved to go live.

3. Choose an integration method:

   * Many leading e-commerce solutions are pre-integrated with Website Payments Pro. For more information, see [PayPal Partner Solutions](https://www.paypal-marketing.com/emarketing/partner/directory/directory.page).

   * Use the Website Payments Pro APIs to implement Direct Payment and add Express Checkout. Create a custom application using the Website Payments Pro APIs. Your application must implement both an Express Checkout flow and a Direct Payment flow. For information on APIs, see [API Reference](/api/nvp-soap/) or the integration guide listed under Documentation.

After you verify that your implementation works correctly in the sandbox, you can go live. For details, see [PayPal Sandbox](/sandbox-testing/overview).

## International availability and fees [#international-availability-and-fees]

* Website Payments Pro is also available in Canada and the United Kingdom. There are minor regional differences, including transaction limits, the kinds of credit cards accepted, and address information.

* There are fees for currency conversion and to receive payments from another country. For details, see [Transaction Fees for Cross-border Payments](https://www.paypal.com/cgi-bin/webscr?cmd=_display-xborder-fees-outside\&countries=).

* Credit is a regulated activity in the UK. Before integrating a PayPal Credit button, you must be authorized to act as a credit broker and have a credit agreement with PayPal. For more information, contact business customer support through [paypal.com](https://www.paypal.com/uk/webapps/mpp/contact-us) or by calling 0800 358 7929.

## Additional information [#additional-information]

* [Website Payments Pro Integration Guide](/api/nvp-soap/paypal-payments-pro/integration-guide)

### SDKs [#sdks]

You can choose to download the Merchant API SDK. See [NVP/SOAP API SDKs](/api/nvp-soap/nvpsoap-sdks/) for information about the SDKs.

### Support [#support]

* For answers to PayPal frequently asked questions, go to our [Help Center](https://www.paypal.com/cgi-bin/helpweb?cmd=_help).

* For more help, visit [Merchant Technical Support](https://www.paypal.com/mts).

* To get help with API questions, discuss issues and share ideas, see:

  * [PayPal Merchant Integration and Technical Support forum](https://www.paypal-community.com/t5/Merchant-Integration-Technical/ct-p/mts)

  * [Stack**overflow** PayPal Forum](https://stackoverflow.com/questions/tagged/paypal)

* To learn about partnership opportunities to help launch and grow your online business, see the [PayPal Partner Directory](https://www.paypal-marketing.com/emarketing/partner/directory/directory.page?bn_r=m).
