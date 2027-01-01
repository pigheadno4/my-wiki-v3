---
title: PayPal
slug: /graphql/integration_guides/paypal/overview/
createTime: '2025-04-01T22:21:17.496Z'
updateTime: '2026-02-04T14:21:22.428Z'
---



# Overview

You can use the Braintree-GraphQL APIs alone and integrate PayPal as a payment method to accept payments from your customer's PayPal account. The integration uses APIs to gather payment information and process the payments.




## Gather payment information

Render a checkout page that helps buyers to complete either of the following:


- Log into their PayPal account and complete the transaction
- Continue the checkout from your website

On payment approval, Braintree generates and sends a single-use payment token to the merchant server. The token represents the payment information, and the server can use the payment token to process payments.


## Process payments

Using the APIs-only integration pattern in this guide, you can implement the following payment flows:


- [One-time Payments](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/one-time-payments/):To process an immediate payment without saving the payment method for future use.
- [Checkout with Vault](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/checkout-with-vault/): To process an immediate payment and save the payment method securely for future transactions.
- [Vaulted Payments](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/vaulted-payments/): To save the payment method securely without processing an immediate payment.
- [Recurring Payments:](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/recurring-payments/)To set up automatic billing with saved customer payment details.


## Set up sandbox environments

You can configure sandbox environments to test integrations securely. For information on Mocked and Linked PayPal tests, see [Testing and Go Live](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/test-go-live/).


### Create Braintree sandbox account

Use the instructions in [Create a sandbox account](https://developer.paypal.com/braintree/docs/start/hello-client/javascript/v3/#create-a-sandbox-account) to set up your Braintree sandbox environment.


### Create PayPal sandbox account

Set up a PayPal sandbox account that enables linking Braintree and PayPal for thorough end-to-end testing.

To create a PayPal sandbox account,


- Log in to your[PayPal Developer Dashboard](https://developer.paypal.com/home/).
- Navigate to**Testing Tools**&gt;**Sandbox Accounts**.
- Select**Create account**.
- Select**Business**as the account type.
- Use the dropdown menu to select the same country as your Braintree sandbox account.
- Select**Create Account**.


#### Retrieve PayPal sandbox API credentials


- From the API Credentials page, select**Create app**.
- Enter a name for the application in the**App Name**field.
- Select a type.
- Select the sandbox developer account you created earlier from the dropdown menu.
- Select**Create****App**.
- After successful app creation, go to**API credentials**and retrieve the 
- Client ID
- Secret key 1


- Go to**Sandbox account info**and retrieve the email address.


### Link PayPal sandbox to Braintree sandbox


- Log in to the[Braintree Sandbox account](https://sandbox.braintreegateway.com/login).
- Select the gear icon &gt;**Account Settings**&gt;**Payment Methods**&gt;**PayPal**.
- Select**Link Sandbox**.
- On the PayPal Sandbox Credentials page, enter the PayPal sandbox API credentials.
- Select**Link PayPal Sandbox**.


## Test and go live

For information on how to test your integration and move your app to production, see [Testing and Go Live](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/test-go-live/).

