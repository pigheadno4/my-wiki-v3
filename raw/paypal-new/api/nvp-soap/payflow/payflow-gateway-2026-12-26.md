<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/payflow-gateway.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payflow Gateway
---

# Payflow Gateway (/api/nvp-soap/payflow/payflow-gateway)



Payflow Gateway is PayPal's secure and open payment gateway. Using the Payflow Gateway APIs, merchants can process debit and credit card payments, PayPal, [PayPal Credit®](https://financing.paypal.com/ppfinportal/helpCenter/overview), authorizations, captures, and credit voids. [PayPal Payments Pro](/api/nvp-soap/paypal-payments-pro/integration-guide) internally utilizes Payflow Gateway and its API, providing the same features. PayPal Payments Pro merchants use PayPal as their credit card processor, while Payflow Gateway merchants can choose to process their online store payments with any major payment processor, bank, or card association. Merchants who want total control over the checkout experience can host their own checkout pages and send transactions to PayPal using the open Payflow Gateway API or choose to have PayPal host the checkout pages and manage security for sales and authorizations.

## Payflow Gateway lets merchants [#payflow-gateway-lets-merchants]

### Focus on their business [#focus-on-their-business]

* Use almost any merchant account, bank, and processor, including PayPal.
* Integrate using any one of the many well-known shopping cart solutions that have pre-integrated Payflow.

### Offer customers many ways to pay [#offer-customers-many-ways-to-pay]

* Accept all major debit and credit cards supported by their processor, including Visa, Mastercard®, American Express, Discover, JCB, and Diners Club. Payflow Gateway also supports L2/L3 purchase cards, prepaid cards, foreign currencies, TeleCheck, and ACH.
* Add Express Checkout and PayPal Credit®.

### Customize the checkout experience [#customize-the-checkout-experience]

* Completely control and customize the checkout process using APIs.
* Merchants can host checkout pages on their website or let PayPal host the checkout on their secure servers.

### Get paid quickly [#get-paid-quickly]

* Get paid daily as soon as PayPal sends payment data to processors.

### Simplify PCI compliance [#simplify-pci-compliance]

* PayPal processes payments behind the scenes, helping to reduce the merchant's workload for proving PCI compliance.
* Merchants can use PayPal's PCI-compliant hosted templates, or host checkout pages on their own website and let PayPal process payments behind the scenes (requires the Transparent Redirect feature). Both options will help merchants reduce their workload for proving PCI compliance.

### Stay informed with reporting [#stay-informed-with-reporting]

* Choose from various reports, including transaction status and settlement.
* Customize reporting with APIs that integrate into merchants' back-office applications.
* Use post-authorization APIs to send transaction data to your backend solution.

### Add levels of fraud protection [#add-levels-of-fraud-protection]

* Add Basic or Advanced Fraud Protection Services to help protect against fraud risks. Available for an additional fee.
* Add 3D-Secure to support the Verified By Visa and Mastercard SecureCode programs. 3D-Secure providers; such as [Cardinal Commerce](https://www.cardinalcommerce.com/), are compatible with Payflow.

### Set up recurring payments [#set-up-recurring-payments]

* Add the Recurring Billing Service to automatically debit customers' debit or credit cards. Available for an additional fee.

## Related products [#related-products]

Payflow refers to a suite of products. The following table explains the main differences between these products:

| Product                                                                    | PayPal hosted checkout page or template | Merchant's checkout page | Processor               | Merchant Bank      | Availability       |
| -------------------------------------------------------------------------- | --------------------------------------- | ------------------------ | ----------------------- | ------------------ | ------------------ |
| [PayPal Payments Pro](/api/nvp-soap/paypal-payments-pro/integration-guide) | ✓                                       | ✓                        | PayPal                  | PayPal             | US & UK            |
| Payflow Link                                                               | ✓                                       |                          | Any supported processor | Any supported bank | Legacy \*          |
| Payflow Pro                                                                | varies                                  | ✓                        | Any supported processor | Any supported bank | CA, AU, NZ, and US |

\* Legacy products remain available for pre-existing users.

## Availability and support [#availability-and-support]

Create a free developer account [using these instructions](/api/nvp-soap/payflow/test-hosted-pages/). Or, sign up for a live Payflow Gateway account today. Select a country in which you conduct business from the following list:

* United States
  * [Payflow Link](https://registration.paypal.com/welcomePage.do?partner=PayPal\&producttype=C1\&country=US)
  * [Payflow Pro](https://registration.paypal.com/welcomePage.do?partner=PayPal\&producttype=C2\&country=US)
* Canada
  * [Payflow Link](https://registration.paypal.com/welcomePage.do?partner=PayPalCA\&producttype=C1\&country=CA)
  * [Payflow Pro](https://registration.paypal.com/welcomePage.do?partner=PayPalCA\&producttype=C2\&country=CA)
* Australia
  * [Payflow Link](https://registration.paypal.com/welcomePage.do?partner=VSA\&producttype=C1\&country=AU)
  * [Payflow Pro](https://registration.paypal.com/welcomePage.do?partner=VSA\&producttype=C2\&country=AU)
* New Zealand
  * [Payflow Link](https://registration.paypal.com/welcomePage.do?producttype=C1\&country=NZ\&partner=PayPalNZ)
  * [Payflow Pro](https://registration.paypal.com/welcomePage.do?producttype=C2\&country=NZ\&partner=PayPalNZ)

Payflow Gateway is available in the following countries. If your country does not appear in the list and you use Payflow without PayPal as your processor, Payflow is not available.

* United States          —           [Fee structure](https://www.paypal.com/us/webapps/mpp/merchant-fees)
* Australia          —           [Fee structure](https://www.paypal.com/au/webapps/mpp/merchant-fees)
* Canada          —           [Fee structure](https://www.paypal.com/ca/webapps/mpp/merchant-fees)
* New Zealand          —           [Fee structure](https://www.paypal.com/nz/webapps/mpp/paypal-fees)

When you purchase Payflow Gateway, PayPal provides localized email and phone support. Choose your country from the following list:

United States      &       Canada
[Email](mailto:payflow-support@paypal.com)     888-883-9770 (8:00 AM - 8:00 PM CDT, Monday - Friday)

Australia      &       New Zealand
[Email](mailto:gateway-ausupport@paypal.com)     1 800 073 263 (9:00 AM - 5:00 PM AEDT, Monday - Friday)

## Documentation [#documentation]

* [Payflow Payment Gateway Get Started Guide](/api/nvp-soap/payflow/gs-payflow/)
* [Create a test account](/api/nvp-soap/payflow/test-hosted-pages/)
* [PayPal Processor Setup Guide](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/processorsetupguide.pdf) (PDF)
* [Payflow Gateway Developer's Guide](/api/nvp-soap/payflow/integration-guide/)
* [Payflow Gateway Reporting Developer's Guide](/api/nvp-soap/payflow/reports/)

### Additional features [#additional-features]

* [PayPal Express Checkout for Payflow](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/pfp_expresscheckout_pp.pdf) (PDF)
* [Recurring Billing Service Guide for Payflow Pro](/api/nvp-soap/payflow/recurring-billing/)
* [Payflow Fraud Protection Services User's Guide](/api/nvp-soap/payflow/fraud-protection/)
* [Moneris Receipts Specification](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/monerisreceipts_guide.pdf) (PDF)
* [Payflow ACH Payment Service Guide](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/pp_achpayment_guide.pdf) (PDF) Only for current ACH merchants. Payflow is no longer boarding new ACH accounts.
* [Payflow XMLPay Developer's Guide](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/pp_payflowpro_xmlpay_guide.pdf) (PDF)

### Other resources [#other-resources]

* [Payflow Gateway SDK](https://github.com/paypal/payflow-gateway)

### Video Tutorials [#video-tutorials]

The following video tutorials explain how to integrate Payflow with PayPal hosted checkout pages:

* [Integrating Payflow with PayPal hosted checkout pages (Part 1)](https://www.youtube.com/watch?v=qyiv3ndRcZI)
* [Integrating Payflow with PayPal hosted checkout pages (Part 2)](https://www.youtube.com/watch?v=2Z5v-ha0YII)
