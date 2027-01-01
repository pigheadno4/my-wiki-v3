<!-- Source URL: https://developer.paypal.com/braintree/graphql/integration_guides/paypal/test-go-live -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: Braintree related link (official Markdown) -->

---
title: PayPal
slug: /graphql/integration_guides/paypal/test-go-live/
createTime: '2025-04-02T02:43:20.287Z'
updateTime: '2025-04-10T21:11:52.518Z'
---



# Testing and go live


## Test integration in Braintree sandbox

Before deploying to production, test the integration in sandbox to ensure it works as expected. You can test using one of the following:


- Mocked PayPal responses: Recommended testing mechanism
- Linked PayPal account: Used for end-to-end testing


### Mocked PayPal testing

Use the Braintree sandbox [API credentials](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials#api-credentials) and the test values mentionedin the [Testing](https://developer.paypal.com/braintree/docs/reference/general/testing/ruby) page to simulate PayPal responses within your Braintree sandbox. You can use the mock responses to verify if your client and server-side code work appropriately.


#### Limitation

Mocked PayPal testing does not send data to your PayPal sandbox account and is not compatible with the PayPal Checkout component of the JavaScript v3 SDK. As a result, end-to-endtesting is not possible. For information on complete end-to-end testing, see Linked PayPal testing.


### Linked PayPal testing

[Link PayPal sandbox to Braintree sandbox](https://developer.paypal.com/braintree/graphql/integration_guides/paypal/overview#link-sandbox) and use the Braintree sandbox API credentials to run comprehensive end-to-end tests that include testing transaction reporting and email receipts.


## Test integration in Braintree production


### Set up production environment

The Braintree production and sandbox accounts are not linked. You should manually reconfigure all your sandbox configurations, such as processing options and recurring billing settings in the production account. Also, ensure to use the production credentials, such as production merchant ID and API keys, when moving your app to production – these credentials are environment and user-specific.
#### Create a user

To ensure business continuity, create a user specifically for your integration. Assign this user a generic email address and the Account Admin role. See [Creating users](https://developer.paypal.com/braintree/articles/control-panel/users-roles/managing-users-roles#creating-users) for instructions.


#### Retrieve production credentials


- Log in to the[Braintree Production account](https://www.braintreegateway.com/login)with the user credentials created for the integration.
- Retrieve your production credentials - specifically production merchant ID, public, and private keys. Read[Important Gateway Credentials](https://developer.paypal.com/braintree/articles/control-panel/important-gateway-credentials)for more information.


#### Synchronize production settings with sandbox

Your production account is not linked to the sandbox account. Manually configure your production account to ensure that the settings in your production account match those in the sandbox account.


### Update server-side code with live-server configuration

Update your server-side code with the production credentials to use the production Braintree APIs.

gateway = Braintree::Gateway.new(
:environment =&gt; :production,
:merchant_id =&gt; "&lt;Enter your merchant_id&gt;",
:public_key =&gt; "&lt;Enter your public_key&gt;",
:private_key =&gt; "&lt;Enter your private_key&gt;",
)After you update these values and configure your preferred processing settings, your production environment functions similarly to your sandbox environment. For more information, read [Sandbox versus production](https://developer.paypal.com/braintree/articles/get-started/try-it-out#sandbox-versus-production).

**NOTE**
When moving your app to production, additional client-side configuration is not required. The client token from your server is sufficient for the client-side code to function.


## Test transactions in production environment


- Create a limited number of low-value sale transactions to test the integration in production. Read[Transaction: Sale](https://developer.paypal.com/braintree/docs/reference/request/transaction/sale/ruby)for more information.
- Submit the transactions for settlement and verify that the funds are deposited into your bank account. Deposits are reflected within a few days of settlement.

**NOTE**
• Sandbox test values do not work in production. Use real payment methods in production.   • Test with reasonable values and limit the number of transactions, as each test transaction that you settle in the production account debits money from the associated payment method along with applicable fees.

