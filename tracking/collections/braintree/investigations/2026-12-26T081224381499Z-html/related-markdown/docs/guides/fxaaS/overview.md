---
title: Overview
slug: /docs/guides/fxaaS/overview/
createTime: '2026-08-13T09:24:58.744Z'
updateTime: '2026-09-10T11:50:05.502Z'
---



# Foreign Exchange as a Service


## Overview

Braintree's Foreign Exchange as a Service (FXaaS) is a currency-conversion service that enables businesses to display prices and accept payments in a buyer's local currency.


## Key features

FXaaS equips Braintree merchants to:

✓ **Enhance customer conversion rates** by displaying prices in over [100 local currencies](https://developer.paypal.com/braintree/docs/guides/fxaas/reference/).

✓ **Drive revenue growth** through seamless acceptance of local currency payments.

✓ **Mitigate foreign exchange (FX) risks** with protection against FX volatility.


## How it works

![Braintree,FXaaS,overview](https://www.paypalobjects.com/ppdevdocs/btfxaas.png)


- **Merchant**: Makes an SDK or GraphQL call to request an exchange rate for a currency pair (for example, GBP to EUR).
- **Braintree (FXaaS)**: Returns anexchangeRateQuoteIdwith the exchange rate, including the Braintree FX fee and any markup you've added. The rate holds until it expires.
- **Merchant**: Caches theexchangeRateQuoteIdand uses it to display prices in the buyer's local currency (auto-detected or buyer-selected).
- **Buyer**: Checks out and submits payment in their local currency.
- **Merchant**: Sends the transaction, along with theexchangeRateQuoteId, to the Braintree SDK for processing.
- **Braintree**: Charges the buyer's card at the quoted rate, converts the funds to the merchant's business currency, deducts transaction and FX fees, and disburses the converted amount to the merchant account.


**NOTE**
 The exchange rates returned include the Braintree FX fee agreed to during your Braintree contract setup, as well as any FX markup that your site adds during the quote API call.

 


## Eligibility

Foreign Exchange as a Service is currently available for eligible merchants in the UK and EU.

To use this integration, you must be an approved Braintree merchant with an FXaaS contract. The contract includes pricing details along with other parameters, such as when the FXaaS rate expires and the rate refresh time.


## Supported payment methods

FXaaS supports the following payment methods:


- Visa
- Mastercard
- Discover
- American Express

This includes cards presented directly or through supported digital wallets such as**Apple Pay**and**Google Pay**.


## Ready to integrate?

FXaaS is currently available by request.[Contact your Braintree Account Manager](https://www.paypal.com/us/business/contact-sales?utm_campaign=Braintree_Migration&utm_medium=Website&utm_source=Braintree)to confirm eligibility and get started.

[Next Page: Integration](/braintree/docs/guides/fxaas/integration/node/)