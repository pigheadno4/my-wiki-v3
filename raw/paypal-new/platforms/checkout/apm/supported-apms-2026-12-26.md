<!-- Source URL: https://developer.paypal.com/platforms/checkout/apm/supported-apms.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Supported alternative payment methods
description: Look up APM availability by buyer country and the transaction
  limits for each method.
---

# Supported alternative payment methods (/platforms/checkout/apm/supported-apms)



Use the following table to check which alternative payment methods (APMs) are supported in each buyer country.

## Availability [#availability]

The cart currency needs to be in the supported currency for the APM to render. Unless otherwise noted, the buyer countries use [PayPal-supported currency codes](/sdk/js/configuration/#currency).

| APM                                                                     | Buyer country                                                                                                                                                                                                                                                                                                                                                 | Customer transaction limit                                          |
| ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- |
| [Apple Pay](/platforms/checkout/apm/apple-pay/)                         | Australia, Austria, Belgium, Bulgaria, Canada, China, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hong Kong, Hungary, Ireland, Italy, Japan, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, United States, United Kingdom | NA                                                                  |
| [Bancontact](/platforms/checkout/apm/bancontact/)                       | Belgium                                                                                                                                                                                                                                                                                                                                                       | Minimum: 1 `EUR`                                                    |
| [BLIK](/platforms/checkout/apm/blik/)                                   | Poland                                                                                                                                                                                                                                                                                                                                                        | Minimum: 1 `PLN`                                                    |
| [EPS](/platforms/checkout/apm/eps/)                                     | Austria                                                                                                                                                                                                                                                                                                                                                       | Minimum: 1 `EUR`                                                    |
| [Google Pay](/platforms/checkout/apm/google-pay/)                       | Australia, Austria, Belgium, Bulgaria, Canada, China, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hong Kong, Hungary, Ireland, Italy, Japan, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, United States, United Kingdom | NA                                                                  |
| [iDEAL](/platforms/checkout/apm/ideal/) 1                               | The Netherlands                                                                                                                                                                                                                                                                                                                                               | NA                                                                  |
| [Multibanco](/platforms/checkout/apm/multibanco/)                       | Portugal                                                                                                                                                                                                                                                                                                                                                      | Maximum: 99,999.99 `EUR`<br />                                      |
| [MyBank](/platforms/checkout/apm/mybank/)                               | Italy                                                                                                                                                                                                                                                                                                                                                         | NA                                                                  |
| [Pay Upon Invoice (Ratepay)](/platforms/checkout/apm/pay-upon-invoice/) | Germany                                                                                                                                                                                                                                                                                                                                                       | Minimum: 5 `EUR`<br />                  Maximum: 2500 `EUR`<br />   |
| [Przelewy24](/platforms/checkout/apm/przelewy24/)                       | Poland                                                                                                                                                                                                                                                                                                                                                        | Minimum: 1 `PLN`<br />                  Maximum: 55,000 `PLN`<br /> |
| [Trustly](/platforms/checkout/apm/trustly/)                             | Austria, Denmark, Estonia, Finland, Germany, Latvia, Lithuania, Netherlands, Norway, Spain, Sweden, United Kingdom                                                                                                                                                                                                                                            | Minimum: 0.01 `EUR`<br />                                           |

> **Info:** **1** For iDEAL payments, you can't use a business identification number (BIC) to identify the bank when you create an order. Remove `bic` from your request parameters, unless it is for a returning buyer, and remove any hosted pages used for bank selection.

## Supported countries [#supported-countries]

APMs are not available to merchants in Brazil, Japan, and Russia. Not all APMs are available for merchants who sell specific prohibited goods and services.

## Cross-border shipping [#cross-border-shipping]

Cross-border shipping isn't currently supported. When a buyer attempts to ship to a country where the APM isn't relevant, the buyer receives a message that the shipping address is invalid.
