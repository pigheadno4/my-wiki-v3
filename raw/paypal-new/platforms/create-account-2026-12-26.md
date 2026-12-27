<!-- Source URL: https://developer.paypal.com/platforms/create-account.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Configure your sandbox and live accounts
description: Create sandbox and live accounts, get your API credentials, and
  exchange them for an access token.
---

# Configure your sandbox and live accounts (/platforms/create-account)



Test purchases in a sandbox account before you go live. When you start a purchase in a sandbox account, PayPal creates a test purchase that simulates a purchase in the live environment.

> **Info:** **Note:** Complete the [platform information form](/platforms/overview#tell-us-about-your-platform) to become an approved partner. You need approval to go live. Calls to the PayPal Complete Payments platform APIs without approval return a `401 Unauthorized` HTTP status code. You can call and test the PayPal Complete Payments platform APIs with your sandbox credentials before you are approved.

## Create your sandbox API caller account [#create-your-sandbox-api-caller-account]

Log into your [developer dashboard](/dashboard/) to create your platform REST app. PayPal generates a sandbox account after you create your app. You can use an existing PayPal account or create a PayPal account for this PayPal Complete Payments integration. Use your personal sandbox account to simulate a buyer paying and your business sandbox account to simulate a seller receiving payment.

## Create a platform REST app in your sandbox account [#create-a-platform-rest-app-in-your-sandbox-account]

1. From your developer dashboard, select **Apps & Credentials**.
2. Select **Create App**.
3. Under **Type**, select **Platform**. PayPal automatically creates a sandbox account named Platform Partner App with the recommended platform settings.

   > **Note:** **Note**: For embedded integration, select **Merchant** to choose your API caller account during setup.

After you create the app, select the features to enable for testing under Sandbox App Settings. PayPal selects some settings automatically, and you can turn on other options for your use case.

## Get your sandbox API credentials [#get-your-sandbox-api-credentials]

1. From your developer dashboard, select **Testing Tools** > **Sandbox Accounts**.
2. Under **Account Name**, find the personal or business sandbox account you want to test with.
3. Select the &#x2A;*(…)** button on the side > **View/Edit Account** > **API Credentials**.
4. Under **REST API apps**, select the name of the app you are using.
5. The client ID and client secret are at the top.

> **Note:** **Note**: After you retrieve your sandbox client ID, share it with your PayPal account manager to configure your sandbox environment so you can test.

## Log into your sandbox account [#log-into-your-sandbox-account]

Log into your sandbox to test the results of API calls. To get an email ID and password for a sandbox account:

1. From your developer dashboard, select **Testing Tools** > **Sandbox Accounts**.
2. Under **Account Name**, find the personal or business sandbox account you want to test with.
3. Select the &#x2A;*(…)** button on the side > **View/Edit Account**. Make note of your email ID and a system-generated password.
4. [Log into your sandbox](https://www.sandbox.paypal.com/signin) with this email ID and password.

## Create your live API caller account [#create-your-live-api-caller-account]

Use the live account to go live after you finish testing in the sandbox. You must be an approved partner to go live. Complete the platform information form to become an approved partner. A PayPal representative contacts you for your approval. When you are ready to go live, contact your representative to configure the live account together.

## Know before you set up your live account [#know-before-you-set-up-your-live-account]

* You need a PayPal Business account. If you have a personal account, contact a PayPal representative to upgrade it to a business account when you go live.
* Settlement changes when you configure the live account. The live account no longer contains a PayPal balance. PayPal recommends using a new account that no other transactions use.
* To take a platform fee from your sellers, link and confirm your bank account to your PayPal account on the [**Money, banks, and cards**](https://www.paypal.com/businessmanage/account/money) page.
* If you use the platform fee feature, use your live account only to receive platform fees from sellers in your linked bank account. Keep the balance of your partner account empty. If you plan to transact with this account as a seller or collect payments directly from buyers, create another account. Otherwise, PayPal automatically transfers the payment to your linked bank account.

## Create a live account [#create-a-live-account]

1. If you don't already have one, get a PayPal Business account. For more information about business accounts, see [**Open a business account online**](https://www.paypal.com/business/open-business-account).
2. After you create your account, open the confirmation email from PayPal in your inbox and confirm your email address.

> **Note:** **Note**: After you retrieve your live client ID from **Apps & Credentials**, share it with your PayPal account manager to configure your live environment so you can process live transactions.

## Exchange your API credentials for an access token [#exchange-your-api-credentials-for-an-access-token]

Your access token authorizes you to use the PayPal REST API server. To call a REST API in your integration, exchange your client ID and client secret for an access token. You can make the API call in any programming language.

The following sections explain how to get your access token using cURL or Postman.

> **Info:** **Note:** If you use the platform fee feature, pass the permissions scope in your Partner Referrals API request when your sellers onboard, so sellers don't have to onboard again. PayPal also needs to configure this feature on your account.

## cURL [#curl]

Copy the following code and modify it:

1. Change `CLIENT_ID` to your client ID.
2. Change `CLIENT_SECRET` to your client secret.

```bash lineNumbers
curl -v POST https://api-m.sandbox.paypal.com/v1/oauth2/token  -u "CLIENT_ID:CLIENT_SECRET"  -H "Content-Type: application/x-www-form-urlencoded"  -d "grant_type=client_credentials"
```

To import this cURL command into Postman:

1. Open Postman and go to **Import** > **Raw text**.
2. Paste the cURL command into the text field.
   * Change `CLIENT_ID` to your client ID.
   * Change `CLIENT_SECRET` to your client secret.
3. Select **Continue** > **Import** > **Send**.

## Access token response [#access-token-response]

PayPal returns an access token and the number of seconds that the token is valid. When you call a REST API, include the access token in the `Authorization` header with the `Bearer` designation. Reuse the access token until it expires.

When your token expires, call the `v1/oauth2/token` method again to request a new token.

### Sample response [#sample-response]

```json lineNumbers
{
    "scope": "https://uri.paypal.com/services/invoicing https://uri.paypal.com/services/disputes/read-buyer https://uri.paypal.com/services/payments/realtimepayment https://uri.paypal.com/services/disputes/update-seller https://uri.paypal.com/services/payments/payment/authcapture openid https://uri.paypal.com/services/disputes/read-seller https://uri.paypal.com/services/payments/refund https://api-m.paypal.com/v1/vault/credit-card https://api-m.paypal.com/v1/payments/.* https://uri.paypal.com/payments/payouts https://api-m.paypal.com/v1/vault/credit-card/.* https://uri.paypal.com/services/subscriptions https://uri.paypal.com/services/applications/webhooks",
    "access_token": "A21AAFEpH4PsADK7qSS7pSRsgzfENtu-Q1ysgEDVDESseMHBYXVJYE8ovjj68elIDy8nF26AwPhfXTIeWAZHSLIsQkSYz9ifg",
    "token_type": "Bearer",
    "app_id": "APP-80W284485P519543T",
    "expires_in": 31668,
    "nonce": "2020-04-03T15:35:36ZaYZlGvEkV4yVSz8g6bAKFoGSEzuy3CQcz3ljhibkOHg"
}
```

## Credential reference [#credential-reference]

Use the following credentials to integrate and test REST APIs. The steps are the same for sandbox and live. Make sure to toggle to the environment you are working in.

### Client ID (sandbox and live) [#client-id-sandbox-and-live]

Use the client ID to generate the access token that PayPal API calls require in sandbox and live.

To find your client ID:

1. From your developer dashboard, select **Apps & Credentials**.
2. Select the app you are using. Your client ID is at the top.

### BN code [#bn-code]

The build notation (BN) code identifies the caller as a PayPal partner. To receive revenue attribution, specify a unique BN code. BN codes track all transactions that originate from or are associated with a partner. PayPal reporting requires a BN code. For more information, see [`PayPal-Partner-Attribution-Id`](/api/rest/requests/#paypal-partner-attribution-id).

To find your BN code:

1. From your developer dashboard, select **Apps & Credentials**.
2. Select the app you are using.
3. Under **App Settings**, scroll down to **Reports**. Your BN code is on the last line of Reports.

### `Partner-merchant-id` [#partner-merchant-id]

The partner merchant ID, or payer ID, is the account ID assigned to every PayPal account. The account ID is a unique identifier and doesn't change over the life of the PayPal account. Partners and sellers need their own PayPal accounts, and every account has its own account ID.

To find it:

1. From your developer dashboard, select **Testing Tools** > **Sandbox Accounts**.
2. Under **Account Name**, find your account.
3. Select the account name and scroll down to **Account Info** to see the account ID.

## Next steps [#next-steps]

Add more payment methods to your integration.

### [Accept payments](/platforms/get-started)

Choose your payment method.
