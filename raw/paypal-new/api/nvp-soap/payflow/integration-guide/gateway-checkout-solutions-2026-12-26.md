<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/integration-guide/gateway-checkout-solutions.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payflow Gateway Checkout Solutions
---

# Payflow Gateway Checkout Solutions (/api/nvp-soap/payflow/integration-guide/gateway-checkout-solutions)



## Introducing the Gateway Checkout Solutions [#introducing-the-gateway-checkout-solutions]

The Gateway provides checkout solutions for novice and advanced use. It provides merchants with a rich set of options to handle payment transactions.

* [About the Gateway Checkout Solutions](#about-the-gateway-checkout-solutions)
* [About the Gateway Transaction Flow](#about-the-gateway-transaction-flow)

### About the Gateway Checkout Solutions [#about-the-gateway-checkout-solutions]

Gateway checkout consists of the following solutions:

* Payflow Link
* Payflow Pro
* PayPal Payments Advanced
* PayPal Payments Pro

#### Summary of the Gateway Checkout Solutions [#summary-of-the-gateway-checkout-solutions]

This is a basic comparison of the Gateway checkout solutions:

* Payflow Link uses hosted checkout pages to send transactions to a supported processor. Merchants can use the Payflow SDK APIs to perform all transactions except authorization and sale transactions. By using hosted pages with a secure token, the merchant adheres to compliance rules for handling customer data in a secure way: data is stored on PayPal so that it is not exposed to compromise.
* Payflow Pro can send transactions to a number of different supported processors, requirements for which are described in this documentation. Merchants select a supported processor and obtain an acquiring bank. Typically merchants integrate with, and have full access to, the Payflow SDK or use HTTPS to send transactions to the processor. Using hosted pages is an option.
* PayPal Payments Advanced uses web pages hosted by PayPal (also known as *hosted checkout pages*) to send transactions to the PayPal processor. With PayPal Payments Advanced, PayPal is the acquiring bank. By using hosted checkout pages with a secure token, the merchant adheres to compliance rules for handling customer data in a secure way: data is stored on PayPal so that it is not exposed to compromise.
* Like PayPal Payments Advanced, PayPal Payments Pro sends transactions to the PayPal processor and PayPal is the acquiring bank. Using hosted checkout pages is an option. Typically merchants integrate with the Payflow SDK or use HTTPS to send transactions to the PayPal processor.

  > **Note:** **Note:** PayPal strongly recommends that all users of Gateway checkout solutions take advantage of the secure token and the hosted checkout pages. Doing so provides automatic compliance with processing card industry (PCI) standards for protecting card-holder data.

#### Gateway product details [#gateway-product-details]

This table compares how the different Gateway checkout solutions support payment processing features.

| Feature                                                                                                                                                                     | *PayPal Payments Advanced* Payflow Link                         | *PayPal Payments Pro* Payflow Pro |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- | --------------------------------- |
| Hosted checkout page (including an iFrame version)                                                                                                                          | Yes                                                             | Yes                               |
| PayPal payments                                                                                                                                                             | Included                                                        | Optional                          |
| [PayPal Credit®](https://financing.paypal.com/ppfinportal/helpCenter/overview) payments, formerly Bill Me Later® (Available to US merchants only on Hosted checkout pages.) | Included                                                        | Optional                          |
| PayPal branding on full page templates                                                                                                                                      | Yes                                                             | Optional                          |
| Transparent Redirect                                                                                                                                                        | No                                                              | Yes                               |
| Supports PayPal as a processor and an acquirer                                                                                                                              | Yes                                                             | Yes                               |
| Credit and debit cards                                                                                                                                                      | Yes                                                             | Yes                               |
| Level 2 and Level 3 purchase cards                                                                                                                                          | Yes                                                             | Yes                               |
| TeleCheck (guaranteed electronic checks)                                                                                                                                    | No                                                              | Yes                               |
| ACH (electronic checks)                                                                                                                                                     | No                                                              | Yes                               |
| Virtual Terminal support, including card-present data passage                                                                                                               | Yes                                                             | Yes                               |
| Virtual Terminal                                                                                                                                                            | Payflow Link only                                               | Yes                               |
| API                                                                                                                                                                         | Limited access (Authorization and Sale API calls not permitted) | Full access                       |
| Reference transactions (Tokenization)                                                                                                                                       | Yes                                                             | Yes                               |
| Secure token to preset hosted checkout page                                                                                                                                 | Yes                                                             | Yes                               |
| Reporting APIs                                                                                                                                                              | Yes                                                             | Yes                               |
| Desktop integration                                                                                                                                                         | Yes                                                             | Yes                               |
| Recurring billing                                                                                                                                                           | Yes                                                             | Yes                               |
| Basic fraud protection                                                                                                                                                      | Yes                                                             | Yes                               |
| Advanced fraud protection                                                                                                                                                   | Yes                                                             | Yes                               |
| Partner/channel distribution support (Partner Manager, registration, XML registration) resale and referral                                                                  | Yes                                                             | Yes                               |

### About the Gateway transaction flow [#about-the-gateway-transaction-flow]

The traditional transaction flow is as follows. Numbers correspond to numbers in the figure.

1. At your website, the customer clicks **Buy** to purchase merchandise.
2. You send the transaction request to the Gateway server.
3. The Gateway sends the transaction to the payment processing network.
4. Your processor sends the response back to the Gateway server and processes the transaction (obtains the payment from the customer bank and deposits it in the merchant bank).
5. The Gateway server returns the response to your website.
6. Your website displays the result to the customer.

![](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pfg/TraditionalFlow.gif)

You can use the [core transaction parameters](/api/nvp-soap/payflow/integration-guide/submit-transactions/#core-credit-card-parameters) supported by all Gateway processors described in this documentation to send transaction data to your processor. In addition:

* Each Gateway processor may support various [additional parameters](/api/nvp-soap/payflow/integration-guide/additional-parameters/) beyond the core set that you can send in transaction requests.
* Your processor may also support *purchasing cards* (credit cards employers issue for business-related charges). [Purchasing card Level 2 and Level 3 parameters](/api/nvp-soap/payflow/integration-guide/level-2-3-transactions/) provide specialized reporting so an employer can monitor card use. The parameter information may appear on the customer's statement or describe line items in greater detail. Be sure to check for your processor's Level 2 and 3 parameters in this documentation.

## Related information [#related-information]

* [Processing Platforms Supporting Card-Present Transactions](/api/nvp-soap/payflow/integration-guide/card-present-transactions/)
* [Supported Payment Types](/api/nvp-soap/payflow/integration-guide/supported-payment-types-and-languages/)
* [Recurring Billing Service](/api/nvp-soap/payflow/integration-guide/payflow-services/#recurring-billing-service)
