<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/payflow-pro/get-to-know-payflow-pro.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Get to know Payflow Pro
---

# Get to know Payflow Pro (/api/nvp-soap/payflow/payflow-pro/get-to-know-payflow-pro)



## Overview [#overview]

The traditional transaction flow is as follows. Numbers in the list correspond to numbers in the figure.

1. A customer clicks **Buy** to purchase merchandise on your website.
2. You send the transaction request to the PayPal Gateway server.
3. The PayPal Gateway sends the transaction to the payment processing network.
4. Your processor sends the response back to the PayPal Gateway server and processes the transaction (obtains the payment from the customer bank and deposits it in the merchant bank).
5. The PayPal Gateway server returns the response to your website.
6. Your website displays the result to the customer.

<img src="https://www.paypalobjects.com/devdoc/payflow-pro-flow.png" alt="Payflow,Pro,Flow" />

## Available transaction methods [#available-transaction-methods]

* Authorization transaction
* Delayed capture transaction
* Sale transaction
* Void transaction
* Credit/Refund transaction

### Authorization, delayed capture, and sale transactions [#authorization-delayed-capture-and-sale-transactions]

Payflow authorization and capture is a settlement solution that provides increased flexibility in obtaining payments from buyers.
An authorization transaction places a hold on the cardholder's open-to-buy limit, lowering the cardholder's limit by the amount of the transaction. It does not transfer funds.

Merchants can perform delayed captures transaction after an authorization to capture the original authorization amount. PayPal schedules the delayed capture for settlement during the next settlement period.

A sale transaction charges the specified amount against the accout and marks the transaction for immediate fund transfer during the next settlement period.

### Refund transaction [#refund-transaction]

You can only refund a transaction that has not been settled. You need to include the original transaction ID obtained from the transaction's response.

### Void transaction [#void-transaction]

You can void any transaction that has not yet been submitted for settlement. The original transaction ID is obtained from the transaction's response.

> **Note:** **Note:** Additional advanced features are available. Please see [Additional information](#additional-information).

## Next [#next]

Know your [API credentials and endpoint](/api/nvp-soap/payflow/payflow-pro/payflow-pro-credentials/).

## Additional information [#additional-information]

* Advanced features: - [Reporting](/api/nvp-soap/payflow/reports/) - [Recurring billing](/api/nvp-soap/payflow/recurring-billing/) - [Fraud protection](/api/nvp-soap/payflow/fraud-protection/)
