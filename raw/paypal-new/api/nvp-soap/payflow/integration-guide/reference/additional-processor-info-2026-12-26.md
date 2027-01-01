<!-- Source URL: https://developer.paypal.com/api/nvp-soap/payflow/integration-guide/reference/additional-processor-info.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Payflow Gateway - additional processor information
---

# Payflow Gateway - additional processor information (/api/nvp-soap/payflow/integration-guide/reference/additional-processor-info)



This topic provides additional processor information.

## Moneris solutions [#moneris-solutions]

The Moneris Solutions processor has the following characteristics:

* It supports ecommerce and mail order or telephone order (MOTO) transactions.
* It supports the four basic credit card types: American Express, Discover, Mastercard, and Visa.
* To process live transactions, it requires undergoing a certification process. For details, see the [Moneris Receipts Specification](https://www.paypalobjects.com/webstatic/en_US/developer/docs/pdf/monerisreceipts_guide.pdf) available on the PayPal developer website.
* It does not support voice authorization transactions.

## FISERV North [#fiserv-north]

The FISERV North processor supports Quasi-cash type transactions, but their merchant category code (MCC/SIC) needs to be one of the following: 4829, 6012, 6050, 6051, 6529, 6530, 6534, 7511.

What is Quasi-cash?

Quasi-cash is a kind of product or item that is representative of actual cash such as money orders, traveler's checks, foreign currency, lottery tickets or casino gaming chips.
