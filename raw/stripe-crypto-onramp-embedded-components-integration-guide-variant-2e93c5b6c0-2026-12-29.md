<!-- Source URL: https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide?platform=web -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Integrate the Embedded Components onramp

Step-by-step integration guide for the Embedded Components onramp.

# Web


This guide provides step-by-step instructions for you to build your integration. Use this when you need full control over the onramp flow, want to understand each API, or want to customize the flow for your website. Alternatively, see the [quickstart](https://docs.stripe.com/crypto/onramp/embedded-components-quickstart.md) for a minimal example that shows the full flow.

## Before you begin

- The Embedded Components onramp is only available to users in the US (excluding New York).
- The Embedded Components API is in private preview. No API calls succeed until onboarding is complete, including in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes). To request access:
  1. [Submit your application](https://docs.stripe.com/crypto/onramp.md#submit-your-application).
  2. Work with your Stripe account executive or solutions architect to complete onboarding before you start your integration. This includes, but isn’t limited to:
     - Confirm that your account is enrolled in the required feature gates for the Embedded Components onramp APIs and Link OAuth APIs.
     - Enable Link as a payment method in your [Dashboard](https://dashboard.stripe.com/settings/payment_methods).
     - For bank account payment collection, you must currently enable [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit.md#enablement) in your account’s default payment method configuration in the [Dashboard](https://dashboard.stripe.com/settings/payment_methods).
     - Obtain your OAuth client ID and client secret. Stripe provisions these credentials, and you need them for the [authentication flow](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#authentication).
- After onboarding is complete, obtain your secret key and [publishable API key](https://docs.stripe.com/keys.md#obtain-api-keys) from the [API keys page](https://dashboard.stripe.com/apikeys).
- The server-side SDK bindings in this guide are only available in private-preview releases. Install the latest private-preview version listed in the [server-side SDKs](https://docs.stripe.com/sdks/server-side.md#stripeclient).

Configure a Stripe server-side client before using the server-side examples:

```javascript
const Stripe = require('stripe');
const stripe = Stripe(process.env.STRIPE_SECRET_KEY, {
  apiVersion: `${Stripe.API_VERSION};crypto_onramp_beta=v2`,
});
```

## SDK configuration

### Step 1: Install the Stripe Crypto SDK

```shell
npm install @stripe/crypto
```

Or with yarn:

```shell
yarn add @stripe/crypto
```

### Step 2: Load and initialize the SDK (Client-side)

Call `loadCryptoOnrampAndInitialize` with your publishable key and optional configuration to initialize the SDK. You can customize the appearance (for example, colors) so the minimal Stripe UI matches your website.

```javascript
import { loadCryptoOnrampAndInitialize } from '@stripe/crypto';

const onramp = await loadCryptoOnrampAndInitialize('pk_test_...', {
  theme: 'stripe',
});
```

## Authentication

### Step 1: Check for a Link account (Server-side)

The customer must have a [Link](https://link.com) account to use the onramp APIs. Create a `LinkAuthIntent` to determine if the customer’s email is associated with an existing Link account.

- If they have an account, proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).
- If they don’t, use [Register a new Link user](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-register-a-new-link-user-if-needed), then proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).

A `LinkAuthIntent` tracks scopes of the OAuth requests and the status of user consent. Your back end calls the [Create a LinkAuthIntent](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#create-a-linkauthintent) API with your `OAUTH_CLIENT_ID` and the onramp OAuth scopes. LinkAuthIntent returns an `authIntentId`, which your back end can share with your client application.

#### Client-side

```javascript
const response = await fetch("/create-link-auth-intent", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ email: email }),
});

if (response.ok) {
  // Successfully created a LinkAuthIntent, proceed to Authorize
}

if (response.status === 404) {
  // Request to POST https://login.link.com/v1/link_auth_intent returned a 404 response
  // There isn't an existing Link account associated with the email
  // Handle registering a new Link User
}
```

#### Server-side

```javascript
app.post('/create-link-auth-intent', async (req, res) => {
  const { email } = req.body;
  const linkRes = await fetch('https://login.link.com/v1/link_auth_intent', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${process.env.STRIPE_SECRET_KEY}`,
    },
    body: JSON.stringify({
      email,
      oauth_scopes: process.env.LINK_OAUTH_SCOPES,
      oauth_client_id: process.env.LINK_CLIENT_ID,
    }),
  });
  const data = await linkRes.json();
  if (data.id) {
    res.json({ authIntentId: data.id });
  } else {
    res.status(linkRes.status).json(data);
  }
});
```

### Step 2: Register a new Link user (if needed) (Client-side) 

If the customer doesn’t have a Link account, use `registerLinkUser` to create one with the customer information collected from your UI. Upon successful account creation, proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).

> The `country` field determines which KYC requirements apply. Set it to the customer’s country of residence.

```javascript
const userInfo = {
  email: 'user@example.com', // Standard email format, max 800 characters.
  phone: '+12125551234', // E.164 formatted phone number.
  country: 'US', // ISO 3166-1 alpha-2 code that's used to determine regional eligibility and KYC requirements.
  fullName: 'John Smith',
};
const registerResult = await onramp.registerLinkUser(
  userInfo.email,
  userInfo.phone,
  userInfo.country,
  userInfo.fullName, // Optional.
);
if (registerResult.created) {
  // Proceed to authorization.
}
```

### Step 3: Authorize (Client-side) 

Call the `authenticate` SDK method, passing the LinkAuthIntent ID and a callback to start the authentication flow. Your callback is called when the user completes authentication. If the user successfully authenticates, the callback parameter contains `crypto_customer_id`. The `crypto_customer_id` is a unique identifier for the user that you need to [Create Onramp Session](https://docs.stripe.com/api/crypto/onramp_sessions/create.md) later.

`authenticate` returns an HTMLElement. Present this to the user to have them authenticate. We recommend presenting this to them as a modal.

If authentication isn’t required, your callback is called immediately. Don’t present the HTMLElement to the user in this case.

```javascript
const authenticationElement = await onramp.authenticate(linkAuthIntentId, async (result) => {
  if (result.result === 'success') {
    if (result.crypto_customer_id) {
      // The user successfully authenticated
      // persist their crypto_customer_id in your backend, you will need it later to onramp
    }
  } else if (result.result === 'abandoned') {
    // The user cancelled. Dismiss and let them try again
  } else if(result.result === 'declined') {
    // The user declined the OAuth Consent Screen. Explain they need to consent to continue, or let them try again
  }

});
// `authenticate` returns a Promise<HTMLElement>
// Render this in your UI, we recommend presenting this in a modal
document.getElementById('auth-container').replaceChildren(authenticationElement);
```

#### Request access tokens

After the user authenticates, your back end calls the [Retrieve Access Tokens](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#retrieve-access-tokens) API to request access tokens. Store the access token and use it on all subsequent onramp API requests (for example, in the `Stripe-OAuth-Token` header).

```javascript
async function exchangeTokens(authIntentId) {
  const res = await fetch(`https://login.link.com/v1/link_auth_intent/${authIntentId}/tokens`, {
    method: 'POST',
    headers: { 'Authorization': `Bearer ${process.env.STRIPE_SECRET_KEY}` },
  });
  const data = await res.json();
  if (!data.access_token) throw new Error('Token exchange failed');
  const oauthToken = data.access_token;
  return oauthToken;
}
```

## Identity

For details on KYC tiers and their identity requirements, see the [KYC integration guide](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md). For EU-specific identity requirements, see the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md).

### Step 1: Check if KYC collection is needed (Server-side)

Your back end calls the [Retrieve a CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) API with the `customerId`. Inspect `kyc_tiers`, including each tier’s `verification_status` and `verification_errors`. If KYC hasn’t started, proceed to [Collect KYC](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-collect-kyc-if-needed).

For US customers with rejected L1 verification, check [L2 fallback eligibility](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md#l2-fallback) before collecting KYC again. An eligible customer can continue to [document verification](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-verify-identity-if-needed) after their first failed L1 attempt if address validation passed.

### View example

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

### Step 2: Collect KYC (if needed) (Client-side) 

If the customer needs KYC verification, your client calls `submitKycInfo` to collect and submit user KYC data. Present your own interface to the user to collect this KYC information.

> EU customers require additional fields such as `nationalities` and `birth_country`. See the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md) for the complete list of required fields.

```javascript
const kycInfo = {
  given_name: 'John',
  surname: 'Smith',
  id_number: {
    value: "000000000", // Full ID number — for US, only SSN is currently supported.
    type: 'us_ssn',
  },
  date_of_birth: {         // Object with numeric fields, not a date string.
    day: 1,                // Day of month (1-31).
    month: 1,              // Month of year (1-12).
    year: 1990,            // Full 4-digit year.
  },
  address: {
    line1: '123 Main St',
    line2: 'Apt 4B',
    city: 'San Francisco',
    state: 'CA', // 2-letter uppercase code; see https://en.wikipedia.org/wiki/ISO_3166-2:US
    postal_code: '94111',
    country: 'US', // 2-letter uppercase ISO code; see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2
  },
};

try {
  await onramp.submitKycInfo(kycInfo);
} catch (e) {
  // Handle KYC Submission Errors
}
```

### Step 3: Verify identity (if needed) (Client-side) 

Some users must verify their identity before continuing with checkout. When required, use the `verifyDocuments` method. It presents a Stripe-hosted flow where the user uploads an identity document and a selfie.

If the user uploads the wrong documents or [retrieve a Crypto Customer](https://docs.stripe.com/api/crypto/customers/retrieve.md) returns a failed or rejected verification for the L2 tier, call `verifyDocuments` again to start a new verification session to let the user re-upload their identity documents.

Verification is asynchronous. After the user completes the flow, your back end can call the [Retrieve a CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) API and inspect the verifications array to see the results.

```javascript
const result = await onramp.verifyDocuments();

if (result === 'abandoned') {
  // User canceled. Dismiss and let them try again.
} else {
  // Identity verified. Proceed to payment flow (register wallet, collect payment method).
}
```

## Payment

### Step 1: Register a crypto wallet (Client-side) (Server-side)

All wallet addresses must be registered to the user’s account before you can onramp to it. Your back end can call the [List ConsumerWallets](https://docs.stripe.com/api/crypto/consumer_wallets/list.md) API to see whether the user already has wallets on file.

If the list is empty or the user wants to add another address, have the client call `registerWalletAddress` with the user’s chosen address and network. You can reuse a previously registered wallet in future sessions. For all valid network values, see [Network](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#supported-networks-and-currencies).

#### List ConsumerWallets

#### curl

```bash
curl "https://api.stripe.com/v1/crypto/customers/{customerId}/crypto_consumer_wallets" \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Register a wallet

```javascript
try {
  const result = await onramp.registerWalletAddress('3CgQg…', 'solana');
} catch {
  // Registration failed
}
```

### Step 2: Collect a payment method (Client-side) (Server-side)

You must first collect a payment method before a transaction can occur. Your back end can call the [List PaymentTokens](https://docs.stripe.com/api/crypto/payment_tokens/list.md) API to see which payment methods the user already has. If the list is empty or the user wants to use a different method, have the client call `collectPaymentMethod`.

`payment_method_types` accepts `'card'` (credit/debit card) and `'us_bank_account'` (US bank account via ACH). Pass one or both values depending on the payment methods you want to offer. `collectPaymentMethod` presents the Stripe Payment Element for users to enter their payment details. After collecting their payment method, retrieve the Crypto Payment Token from your callback and use its ID to create the Onramp Session.

> EU sessions support card payments. Set `payment_method_types` to `['card']`. Bank account payment methods aren’t supported for EU transactions.

#### List PaymentTokens

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId}/payment_tokens \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Collect a payment method

```javascript
try {
  // payment_method_types accepts 'card', 'us_bank_account', or both.
  // For EU sessions, pass ['card'] only — bank accounts aren't supported.
  const result = await onramp.collectPaymentMethod({payment_method_types: ['card', 'us_bank_account'], wallets: {applePay: 'auto', googlePay: 'auto'}}, (result) => {
    const cryptoPaymentToken = result.cryptoPaymentToken; // Use this token when creating an Onramp Session

    // Access payment method details for display in your UI
    const { paymentMethodDetails } = result;
    if (paymentMethodDetails) {
      if (paymentMethodDetails.type === 'card') {
        console.log(paymentMethodDetails.card.brand); // "visa"
        console.log(paymentMethodDetails.card.exp_month); // 12
        console.log(paymentMethodDetails.card.exp_year); // 2027
        console.log(paymentMethodDetails.card.funding); // "credit"
        console.log(paymentMethodDetails.card.last4); // "4242"
        console.log(paymentMethodDetails.card.wallet); // { type: "apple_pay" } or { type: "google_pay" } or null
      } else if (paymentMethodDetails.type === 'us_bank_account') {
        console.log(paymentMethodDetails.us_bank_account.bank_name);
        console.log(paymentMethodDetails.us_bank_account.last4);
        console.log(paymentMethodDetails.us_bank_account.account_type); // "checking", "savings", or null
      }
    }
  });
} catch {
  // Payment collection failed
}
```

### Step 3: Create a crypto onramp session (Server-side)

From your UI, determine the amount, source currency (for example, `usd`), destination currency (for example, `usdc`), and network. Your back end calls the [Create a CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/create.md) API to create a [CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/object.md). The example below shows how a client application might call your back end. Adapt it to your use case.

> For EU sessions, set `source_currency` to `eur`.

#### Client-side

```javascript
// createOnrampSession is a client-side function you must implement.
// Call your back end to create a CryptoOnrampSession using the API.
const result = await createOnrampSession({
  uiMode: 'headless',
  cryptoCustomerId,
  cryptoPaymentToken,
  sourceAmount: 100.0,        // Pass source_amount OR destination_amount, not both.
  sourceCurrency: 'usd',
  destinationCurrency: 'usdc',
  destinationNetwork: 'solana',    // Singular: pins the transaction to this network.
  destinationNetworks: ['solana'], // Array: must be set when walletAddress is set.
  walletAddress,
  customerIpAddress,
});

if (result.success) {
  const sessionId = result.data.id;
  // Call performCheckout with sessionId.
} else {
  // Creation failed. Show error and let the user retry.
}
```

#### Server-side

#### curl

```bash
curl -X POST https://api.stripe.com/v1/crypto/onramp_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2" \
  -d "ui_mode=headless" \
  -d "crypto_customer_id=crc_xxx" \
  -d "payment_token=cpt_xxx" \
  -d "source_amount=100" \
  -d "source_currency=usd" \
  -d "destination_currency=usdc" \
  -d "destination_currencies[]=usdc" \
  -d "destination_network=base" \
  -d "destination_networks[]=base" \
  -d "wallet_address=0x1234567890abcdef1234567890abcdef12345678" \
  -d "customer_ip_address=203.0.113.1"
```

> If the API returns an HTTP `400` error with the `crypto_onramp_missing_document_verification` code even though the transaction amount is within the customer’s current tier limit, the customer will need to complete an [identity challenge](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#handle-identity-challenges).

### Step 4: Perform checkout (Client-side) (Server-side)

Call `performCheckout` to run the checkout flow for a crypto onramp session. It handles any required actions such as 3DS in the browser.

You must implement a client-side callback that the SDK invokes to perform the onramp checkout. Have it call your back end, which calls the [onramp session checkout endpoint](https://docs.stripe.com/api/crypto/onramp_sessions/checkout.md) with the session ID. Your back end returns the `client_secret` from the response, which your callback then returns to the SDK. This callback might be called more than once during a single checkout, for example after the SDK handles a required next action such as 3DS.

> Always call the onramp session checkout endpoint from within this callback—never call it directly from your back end outside of `performCheckout`. The SDK invokes the callback because it must handle any required payment next actions, such as 3DS authentication, between checkout calls. Calling the checkout endpoint directly might appear to succeed in a sandbox (where next actions are rarely required), but the transaction isn’t considered finalized until `performCheckout` returns a successful result.

For users paying with ACH, you also need to pass `mandate_data` and collect the user’s ip address and user agent.

#### Client-side

```javascript
const result = await onramp.performCheckout(sessionId, async (onrampSessionId) => {
  // Call your back end, which calls POST /v1/crypto/onramp_sessions/{sessionId}/checkout
  // with the session ID, and return the client_secret from the response.
  const { client_secret } = await fetch(`/checkout/${onrampSessionId}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
  }).then(r => r.json());
  return client_secret;
});

if (result.successful) {
  // Purchase complete. Show success and that crypto was sent to their wallet.
}
```

#### Server-side

#### curl

```bash
curl -X POST https://api.stripe.com/v1/crypto/onramp_sessions/{sessionId}/checkout \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

## Optional: Display a price estimate

> Quotes provide a price estimate that you can present to customers before they authenticate. Fetching a quote requires only your secret (no customer, access token, or session) so you can show pricing at the start of your flow. Quotes are informational, and Stripe sets the final amount when you create the session.

Call the [Onramp Quotes](https://docs.stripe.com/api/crypto/onramp_quotes.md) API from your back end. Set `ui_mode` to `headless` so the price estimate is the same as an embedded components session. Every parameter is optional. If you omit the amount, Stripe returns a quote for a default source amount of 100 USD.

By default, transaction and network fees are added on top of `source_amount`, so `source_total_amount` is the total fiat amount the customer pays, including fees.

#### curl

```bash
curl --get https://api.stripe.com/v1/crypto/onramp_quotes \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2" \
  -d "ui_mode=headless" \
  -d "source_amount=100" \
  -d "source_currency=usd" \
  -d "destination_currencies[]=usdc" \
  -d "destination_networks[]=solana"
```

You receive a response similar to the following:

```json
{
  "id": "cd35838481497f403988360cc0ff5ce5c5ce7451ce8938f86d379dff7157d33d",
  "rate_fetched_at": 1721433600.688338,
  "destination_network_quotes": {
    "solana": [
      {
        "id": "7eb9ccb7c1bffadf3773ca1f56ba3a352fe4a226328e72142925a80e7242b70c",
        "destination_currency": "usdc",
        "destination_amount": "100.00",
        "destination_network": "solana",
        "fees": {
          "network_fee_monetary": "0.00",
          "transaction_fee_monetary": "3.00"
        },
        "source_total_amount": "103.00"
      }
    ]
  },
  "livemode": true,
  "source_currency": "usd",
  "source_amount": "100.00"
}
```

For the full list of parameters and response fields, see the [Onramp Quotes API reference](https://docs.stripe.com/api/crypto/onramp_quotes.md).

## SDK reference

### loadCryptoOnrampAndInitialize(publishableKey, options)

Loads and initializes the SDK. Returns a configured `OnrampCoordinator` instance.

| Parameter        | Type                      | Required | Description                  |
| ---------------- | ------------------------- | -------- | ---------------------------- |
| `publishableKey` | string                    | Yes      | Your Stripe publishable key. |
| `options`        | `CryptoOnrampInitOptions` | No       | SDK configuration options.   |

**`CryptoOnrampInitOptions`**

| Property | Type                              | Required | Description                                   |
| -------- | --------------------------------- | -------- | --------------------------------------------- |
| `theme`  | `'stripe'` | `'night'` | `'flat'` | Yes      | Visual theme for Stripe-provided UI elements. |

Returns: `Promise<OnrampCoordinator>`

### OnrampCoordinator

#### registerLinkUser(email, phone, country, fullName?)

Creates a new Link account for the user.

| Parameter  | Type   | Required | Description                                                           |
| ---------- | ------ | -------- | --------------------------------------------------------------------- |
| `email`    | string | Yes      | The user’s email address.                                             |
| `phone`    | string | Yes      | The user’s phone number in E.164 format, for example, `+12125551234`. |
| `country`  | string | Yes      | Two-letter ISO country code, for example, `US`.                       |
| `fullName` | string | No       | The user’s full name.                                                 |

Returns: `Promise<RegisterLinkUserResult>`

| Property  | Type    | Description                               |
| --------- | ------- | ----------------------------------------- |
| `created` | boolean | `true` if a new Link account was created. |

#### authenticate(linkAuthIntentId, onCompletion)

Presents the OTP consent screen. Calls `onCompletion` when the user completes, abandons, or declines the flow.

| Parameter          | Type                                     | Required | Description                                                                                                                                               |
| ------------------ | ---------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `linkAuthIntentId` | string                                   | Yes      | The `id` returned from [Create a LinkAuthIntent](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#create-a-linkauthintent). |
| `onCompletion`     | `(result: AuthenticationResult) => void` | Yes      | Callback invoked when the flow completes.                                                                                                                 |

**`AuthenticationResult`**

| Property             | Type                                       | Description                                                                    |
| -------------------- | ------------------------------------------ | ------------------------------------------------------------------------------ |
| `result`             | `'success'` | `'abandoned'` | `'declined'` | Outcome of the authentication flow.                                            |
| `crypto_customer_id` | string                                     | Present when `result` is `'success'`. Use for all subsequent onramp API calls. |

Returns: `Promise<HTMLElement | null>`

#### submitKycInfo(params)

Submits KYC information for the user.

| Parameter | Type      | Required | Description                                                                                                                 |
| --------- | --------- | -------- | --------------------------------------------------------------------------------------------------------------------------- |
| `params`  | `KycInfo` | Yes      | KYC data to submit. See [KycInfo](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#kyc-info). |

Returns: `Promise<void>`

#### registerWalletAddress(walletAddress, network)

Registers a wallet address for the user on the given network.

| Parameter       | Type            | Required | Description                                                                                                                                                 |
| --------------- | --------------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `walletAddress` | string          | Yes      | The user’s crypto wallet address.                                                                                                                           |
| `network`       | `CryptoNetwork` | Yes      | The blockchain network for this wallet. See [CryptoNetwork](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#crypto-network). |

Returns: `Promise<CryptoConsumerWallet>`

| Property         | Type                       | Description                                   |
| ---------------- | -------------------------- | --------------------------------------------- |
| `id`             | string                     | Unique identifier for the wallet.             |
| `object`         | `'crypto.consumer_wallet'` | Object type. Always `crypto.consumer_wallet`. |
| `wallet_address` | string                     | The registered wallet address.                |
| `network`        | string                     | The blockchain network.                       |

#### deleteWalletAddress(walletId)

Removes a previously registered wallet address.

| Parameter  | Type   | Required | Description                                    |
| ---------- | ------ | -------- | ---------------------------------------------- |
| `walletId` | string | Yes      | The `id` from a `CryptoConsumerWallet` object. |

Returns: `Promise<void>`

#### collectPaymentMethod(options, onCompletion)

Presents the Stripe wallet UI for selecting a payment method.

| Parameter      | Type                                                         | Required | Description                                              |
| -------------- | ------------------------------------------------------------ | -------- | -------------------------------------------------------- |
| `options`      | `CollectPaymentMethodOptions`                                | Yes      | Payment method configuration.                            |
| `onCompletion` | `(request: CollectPaymentMethodOnCompletionRequest) => void` | Yes      | Callback invoked when the user selects a payment method. |

**`CollectPaymentMethodOptions`**

| Property               | Type                 | Required | Description                                                                |
| ---------------------- | -------------------- | -------- | -------------------------------------------------------------------------- |
| `payment_method_types` | string[]             | Yes      | Allowed payment method types, for example, `['card']`.                     |
| `wallets.applePay`     | `'auto'` | `'never'` | Yes      | Whether to show Apple Pay. `'auto'` shows it when the device supports it.  |
| `wallets.googlePay`    | `'auto'` | `'never'` | Yes      | Whether to show Google Pay. `'auto'` shows it when the device supports it. |

**`CollectPaymentMethodOnCompletionRequest`**

| Property               | Type                            | Description                                                                                                                                                                                              |
| ---------------------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cryptoPaymentToken`   | string                          | The payment token to pass when creating the onramp session.                                                                                                                                              |
| `paymentMethodDetails` | `PaymentMethodDetails` | `null` | Details about the collected payment method, or `null` if unavailable. See [PaymentMethodDetails](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#payment-method-details). |

Returns: `Promise<HTMLElement>`

#### verifyDocuments()

Presents the Stripe-hosted identity document verification flow. You can call this method again to let the user re-upload their identity documents (for example, after a failed or rejected verification). Each call starts a new verification session.

Returns: `Promise<DocumentVerificationResult>`

| Property | Type                        | Description                                |
| -------- | --------------------------- | ------------------------------------------ |
| `result` | `'success'` | `'abandoned'` | Outcome of the document verification flow. |

#### performCheckout(onrampSessionId, checkout)

Runs the checkout flow for an onramp session, handling any required payment actions such as 3DS in the browser.

| Parameter         | Type                                           | Required | Description                                                                                                                                         |
| ----------------- | ---------------------------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `onrampSessionId` | string                                         | Yes      | The `id` of the `CryptoOnrampSession` to check out.                                                                                                 |
| `checkout`        | `(onrampSessionId: string) => Promise<string>` | Yes      | Callback that calls your back end, which calls the onramp session checkout endpoint with the session ID, and returns the resulting `client_secret`. |

Returns: `Promise<CheckoutResult>`

| Property     | Type    | Description                                      |
| ------------ | ------- | ------------------------------------------------ |
| `successful` | boolean | `true` when the purchase completed successfully. |

#### destroy()

Destroys the `OnrampCoordinator` instance and cleans up all associated resources.

Returns: `void`

### Types

#### KycInfo 

| Property        | Type          | Required | Description                                                                                                                                |
| --------------- | ------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `given_name`    | string        | No       | The user’s given name.                                                                                                                     |
| `surname`       | string        | No       | The user’s surname.                                                                                                                        |
| `address`       | `Address`     | No       | The user’s address. See [Address](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#address).                 |
| `id_number`     | `IdNumber`    | No       | Government-issued ID number. See [IdNumber](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#id-number).     |
| `date_of_birth` | `DateOfBirth` | No       | The user’s date of birth. See [DateOfBirth](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#date-of-birth). |
| `nationalities` | string[]      | No       | ISO country codes for the user’s nationalities, for example, `['US']`.                                                                     |
| `birth_country` | string        | No       | ISO country code of the user’s birth country.                                                                                              |
| `birth_city`    | string        | No       | The user’s city of birth.                                                                                                                  |

#### Address 

| Property      | Type   | Required | Description                                           |
| ------------- | ------ | -------- | ----------------------------------------------------- |
| `country`     | string | Yes      | Two-letter ISO country code, for example, `US`.       |
| `city`        | string | No       | City, district, suburb, town, or village.             |
| `line1`       | string | No       | Address line 1 (street address or PO box).            |
| `line2`       | string | No       | Address line 2 (apartment, suite, unit, or building). |
| `postal_code` | string | No       | ZIP or postal code.                                   |
| `state`       | string | No       | State, county, province, or region.                   |
| `town`        | string | No       | Town.                                                 |

#### IdNumber 

| Property | Type       | Required | Description                                             |
| -------- | ---------- | -------- | ------------------------------------------------------- |
| `type`   | `'us_ssn'` | Yes      | ID number type. Currently only `'us_ssn'` is supported. |
| `value`  | string     | Yes      | The ID number value.                                    |

#### DateOfBirth 

| Property | Type   | Required | Description                                |
| -------- | ------ | -------- | ------------------------------------------ |
| `day`    | number | Yes      | Day of the month (1–31).                   |
| `month`  | number | Yes      | Month of the year (1–12).                  |
| `year`   | number | Yes      | Full four-digit year, for example, `1990`. |

#### PaymentMethodDetails 

A discriminated union describing the collected payment method. The `type` field determines which detail object is present.

| Property          | Type                                | Description                                                                                                                                                                                                 |
| ----------------- | ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type`            | `'card'` | `'us_bank_account'`      | The type of payment method collected.                                                                                                                                                                       |
| `card`            | `CardPaymentMethodDetails`          | Present when `type` is `'card'`. See [CardPaymentMethodDetails](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#card-payment-method-details).                                |
| `us_bank_account` | `UsBankAccountPaymentMethodDetails` | Present when `type` is `'us_bank_account'`. See [UsBankAccountPaymentMethodDetails](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#us-bank-account-payment-method-details). |

#### CardPaymentMethodDetails 

| Property    | Type                                             | Description                                                                                                   |
| ----------- | ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------- |
| `brand`     | string                                           | Card brand, for example, `visa`, `mastercard`, `amex`.                                                        |
| `exp_month` | number                                           | Expiration month (1-12).                                                                                      |
| `exp_year`  | number                                           | Four-digit expiration year.                                                                                   |
| `funding`   | string                                           | Card funding type, for example, `credit`, `debit`, `prepaid`.                                                 |
| `last4`     | string                                           | Last four digits of the card number.                                                                          |
| `wallet`    | `{ type: 'apple_pay' \| 'google_pay' }` | `null` | Contains the wallet type, if the card was collected through a digital wallet. Otherwise, the value is `null`. |

#### UsBankAccountPaymentMethodDetails 

| Property       | Type                                | Description                                  |
| -------------- | ----------------------------------- | -------------------------------------------- |
| `account_type` | `'checking'` | `'savings'` | `null` | The type of bank account.                    |
| `bank_name`    | string                              | Name of the bank.                            |
| `last4`        | string                              | Last four digits of the bank account number. |

#### CryptoNetwork 



| Value          | Network     |
| -------------- | ----------- |
| `'solana'`     | Solana      |
| `'base'`       | Base        |
| `'ethereum'`   | Ethereum    |
| `'tempo'`      | Tempo       |
| `'sui'`        | Sui         |
| `'arbitrum'`   | Arbitrum    |
| `'worldchain'` | World Chain |
| `'polygon'`    | Polygon     |
| `'celo'`       | Celo        |


## Supported networks and currencies

### Livemode



| Currency | Network | Address |
| --- | --- | --- |
| USDC (`usdc`) | Solana (`solana`) | EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v |
| USDC (`usdc`) | Base (`base`) | 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 |
| OUSD (`ousd`) | Base (`base`) | 0xB2000000000000000000002fEb517dFeC7415344 |
| OUSD (`ousd`) | Solana (`solana`) | ousd2mJsPEckLHcSCDxyKD7NDGARZcfLbDZkKiatYHB |
| OUSD (`ousd`) | Ethereum (`ethereum`) | 0x9f6F3991D525015a6F8CaF062C83b62fD3AC4436 |
| OUSD (`ousd`) | Tempo (`tempo`) | 0x20c0000000000000000000006a37DA5C996874BE |
| USDC (`usdc`) | Sui (`sui`) | 0xdba34672e30cb065b1f93e3ab55318768fd6fef66c15942c9f7cb846e2f900e7::usdc::USDC |
| USDC.e (`usdc`) | Tempo (`tempo`) | 0x20c000000000000000000000b9537d11c60e8b50 |
| USDC (`usdc`) | Ethereum (`ethereum`) | 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48 |
| USDB (`usdb`) | Solana (`solana`) | ENL66PGy8d8j5KNqLtCcg4uidDUac5ibt45wbjH9REzB |
| USDsui (`usdsui`) | Sui (`sui`) | 0x44f838219cf67b058f3b37907b655f226153c18e33dfcd0da559a844fea9b1c1::usdsui::USDSUI |
| USDC (`usdc`) | Arbitrum (`arbitrum`) | 0xaf88d065e77c8cC2239327C5EDb3A432268e5831 |
| USDC (`usdc`) | World Chain (`worldchain`) | 0x79A02482A880bCE3F13e09Da970dC34db4CD24d1 |
| USDC (`usdc`) | Polygon (`polygon`) | 0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359 |
| USDT (`usdt`) | Ethereum (`ethereum`) | 0xdac17f958d2ee523a2206206994597c13d831ec7 |
| USDC (`usdc`) | Celo (`celo`) | 0xcebA9300f2b948710d2653dD7B07f33A8B32118C |
| RipUSD (`ripusd`) | Solana (`solana`) | ripNyDf7Vi6g4qoBp9F9ZfVSTNd1jvmFHQbRVRSXpaj |
| Phantom Cash (`phantom_cash`) | Solana (`solana`) | CASHx9KJUStyftLFWGvEVf59SGeG9sh5FfcnZMVPCASH |

### Sandbox 

| Currency | Network | Supported regions |
| --- | --- | --- |
| USDC (`usdc`) | Solana (`solana`) | US |
| USDC (`usdc`) | Ethereum (`ethereum`) | US, EU |
| USDC (`usdc`) | Base (`base`) | US |

## Testing

> You can test your integration in two ways, in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) using test API keys, or in *live mode* (Use this mode when you're ready to launch your app in production. Live mode processes real payments) using live API keys. Both require your app to be registered as a trusted application with Stripe before any SDK calls succeed, including on a simulator.

### Sandbox testing

Use a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) to build and verify your integration without real charges or real KYC. Use your `sk_test_...` secret key and `pk_test_...` publishable key. We recommend using a sandbox account rather than legacy test mode — legacy test mode is on a deprecation path, and sandboxes are the current, supported way to test.

If you’re testing on an Android emulator, use a system image that includes Google APIs or Google Play to prevent SDK calls from failing because of app attestation errors.

#### Test values

Use the following values when testing each step of the flow in *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes):

| Step | Field | Test value |
| --- | --- | --- |
| Authentication | SMS / OTP code | `000000` |
| KYC | Name | `John Verified` |
| KYC | ID Number (SSN) | `000000000` |
| KYC | Address line 1 | `address_full_match` |
| KYC | State | Two-letter code (for example, `WA`, not `Washington`) |
| Payment | Credit card number | `4242 4242 4242 4242` |

When testing, use a purchase amount of 100 USD or less. The liquidity partner enforces a 100 USD limit in the sandbox.

In a sandbox, the source amount used to execute the trade is hardcoded. As a result, the `destination_crypto_amount` returned in the API response reflects the original quote and might not match the amount that was actually executed. This is expected sandbox behavior. In production, the settled amount reflects what was actually executed.

#### Verification

To test verification behavior in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes):

- For phone verification, use `Verified` as the last name. This returns a verified result. Phone verification is asynchronous, so your integration should poll the verification status until the status is verified or rejected.

- For ID document verification, the `verifyIdentity` SDK presents a test UI in a sandbox that lets you select the verification outcome directly, without uploading a real document or selfie. This lets you test all verification outcomes (success, failure, and so on) without manual review delays.

### Live mode testing

Live mode testing validates production mode and has stricter requirements than sandbox testing.

#### Requirements

- **Live API keys**: Use your `sk_live_...` secret key and `pk_live_...` publishable key. Test keys don’t work in live mode.
- **Real card charges**: Live mode transactions charge a real payment method. Test card numbers don’t work.
- **Real KYC**: Users must complete real identity verification. Sandbox test values don’t apply in live mode.

- **Physical device**: The SDK requires a physical iOS or Android device. Live mode doesn’t support simulators or emulators. On iOS, you can run your app from Xcode on a physical device or distribute it through [TestFlight](https://developer.apple.com/testflight/). When running from Xcode, set the `com.apple.developer.devicecheck.appattest-environment` entitlement to `production`. If you previously ran with the `development` environment, delete and reinstall the app to clear any cached states.

## Fee subsidization

You can cover onramp transaction fees instead of passing them on. Users see no fees, and Stripe bills you for them instead. This requires embedded components and is mutually exclusive with revenue share. See [Fee subsidization](https://docs.stripe.com/crypto/onramp/fee-subsidization.md) for prerequisites, how to enable it on session creation, and how to reconcile billed fees.

You can also [apply conditional subsidies](https://docs.stripe.com/crypto/onramp/fee-subsidization.md#apply-conditional-subsidies) based on a user’s past transactions or conditions in your app, and [review fee history](https://docs.stripe.com/crypto/onramp/fee-subsidization.md#review-fee-history) in the Dashboard or through the API.

## LinkAuthIntent APIs

### Create a LinkAuthIntent 

Creates a `LinkAuthIntent` to start a [Log in with Link](https://link.com/) flow. Send the OAuth client id and scopes you need. The API returns an intent id and expiration.

To obtain your `OAUTH_CLIENT_ID`, contact your Stripe account executive or solutions architect. Stripe provisions the credential as part of your onboarding.

OAuth scopes used when creating a `LinkAuthIntent`:

| Scope (string) | Description |
| --- | --- |
| `kyc.status:read` | Read the customer’s KYC verification status. |
| `crypto:ramp` | Add crypto wallets to deposit from the customer’s account on their behalf. |

```shell
curl -X POST https://login.link.com/v1/link_auth_intent \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "oauth_client_id": "'"$OAUTH_CLIENT_ID"'", "oauth_scopes": "kyc.status:read,crypto:ramp"}'
```

```json
// Response
{
  "id": "lai_xxxx",
  "expires_at": 1756238966
}
```

**Parameters**

| Parameter | Type | Description |
| --- | --- | --- |
| `email` | string (required) | The user’s email for looking up an existing Link customer. Provide either `email` or `hashed_email`, not both. |
| `hashed_email` | string (required*) | A SHA256 hash of the plain text email for privacy-sensitive flows. Provide either `email` or `hashed_email`, not both. |
| `oauth_client_id` | string (required) | Your OAuth client ID (for example, from Link). Identifies your application in the OAuth flow. |
| `oauth_scopes` | string (required) | Comma-separated list of OAuth scopes (for example, `kyc.status:read,crypto:ramp`). Defines the permissions you’re requesting. |
| `data_sharing_merchant` | string (optional) | When set, the recipient business ID for data-sharing (for example, crypto onramp). Must be a valid business ID enabled to receive OAuth tokens. |

**Returns**

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Unique identifier for the `LinkAuthIntent` (for example, `lai_xxx`). |
| `expires_at` | integer | Unix timestamp when the intent expires. |

**Errors**

| HTTP status | Cause |
| --- | --- |
| 400 | Missing or invalid request body. |
| 403 | The CreateLinkAuthIntent isn’t enabled for the business or the API key is invalid or missing. |
| 404 | Can’t find the OAuth client for authIntentId, or the provided email has no active Link customer. |
| 409 | The Link customer previously revoked the connection with this partner. |

### Retrieve access tokens 

The Retrieve Access Tokens API returns the OAuth tokens associated with a consented `LinkAuthIntent`: an access token and, when issued, a refresh token. After the user completes authorization, your back end can call this endpoint when it needs the tokens or securely store them for reuse. To limit credential exposure, we recommend that you don’t send OAuth access tokens or refresh tokens to the client. Use the access token (for example, in the `Stripe-OAuth-Token` header) in subsequent onramp API requests for that user.

```shell
curl -X POST https://login.link.com/v1/link_auth_intent/{authIntentId}/tokens \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>"
```

```json
// Response
{
  "access_token": "liwltoken_xxx",
  "expires_in": 3600,
  "token_type": "Bearer",
  "scope": "kyc.status:read crypto:ramp",
  "refresh": {
    "refresh_token": "liwlrefresh_xxx",
    "expires_in": 31536000
  }
}
```

**Parameters**

| Parameter | Type | Description |
| --- | --- | --- |
| `id` | string (required) | The Link Auth Intent id (for example, `lai_xxx`). |

**Returns**

| Field | Type | Description |
| --- | --- | --- |
| `access_token` | string | OAuth access token. Send it on subsequent API requests for this user (for example, in the `Stripe-OAuth-Token` header). |
| `token_type` | string | Token type. Always `Bearer`. |
| `expires_in` | integer | Seconds until the access token expires. |
| `scope` | string | The OAuth scopes granted, separated by spaces. |
| `refresh` | object (optional) | Present when a refresh token was issued. Use it to obtain a new access token when the current one expires. See [Refresh an Access Token](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#refresh-an-access-token). |
| `refresh.refresh_token` | string | OAuth refresh token. Store it securely and use it to obtain new access tokens. See [Refresh an Access Token](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#refresh-an-access-token). |
| `refresh.expires_in` | integer | Seconds until the refresh token expires. |

**Errors**

| HTTP status | Cause |
| --- | --- |
| 403 | Feature not available. |
| 403 | `LinkAuthIntent` hasn’t been consented by the user. |
| 403 | Invalid or missing API key. |
| 404 | `LinkAuthIntent` not found (an invalid id, or the intent belongs to another business). |

### Refresh an access token 

Exchanges a refresh token for a new access token. When your access token expires, use the refresh token you received from [Retrieve Access Tokens](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#retrieve-access-tokens) API to obtain a new access token without requiring the user to re-authorize.

To obtain your `OAUTH_CLIENT_SECRET`, contact your Stripe account executive or solutions architect. Stripe provisions the credential as part of your onboarding.

```shell
curl -X POST https://login.link.com/auth/token \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -d "grant_type=refresh_token" \
  -d "refresh_token=$REFRESH_TOKEN" \
  -d "client_id=$OAUTH_CLIENT_ID" \
  -d "client_secret=$OAUTH_CLIENT_SECRET"
```

```json
// Response
{
  "access_token": "liwltoken_xxx",
  "refresh_token": "liwlrefresh_xxx",
  "token_type": "Bearer",
  "expires_in": 3600,
  "scope": "kyc.status:read,crypto:ramp"
}
```

**Parameters**

| Parameter | Type | Description |
| --- | --- | --- |
| `grant_type` | string (required) | Must be `refresh_token`. |
| `refresh_token` | string (required) | The refresh token previously obtained from the Retrieve Access Tokens API. |
| `client_id` | string (required) | Your OAuth client ID provided by Link. |
| `client_secret` | string (required) | Your OAuth client secret provided by Link. |

**Returns**

| Field | Type | Description |
| --- | --- | --- |
| `access_token` | string | OAuth access token. Expires in 1 hour. Send it on subsequent API requests (for example, in the `Stripe-OAuth-Token` header). |
| `refresh_token` | string | A new OAuth refresh token. Store it securely for obtaining new access tokens when the current one expires. |
| `token_type` | string | Token type. Always `Bearer`. |
| `expires_in` | integer | TTL in seconds (3600, that is, 1 hour). |
| `scope` | string | The OAuth scopes granted, separated by commas. |

## Listen to webhook events

Stripe sends a `crypto.onramp_session.updated` webhook every time the status of an onramp session changes after creation. Stripe doesn’t send an event when a new session is created. [Configure webhooks](https://docs.stripe.com/webhooks.md) in the Dashboard.

The SDK’s `performCheckout` callback covers the payment step synchronously on the client. Use the webhook on your server to track asynchronous fulfillment. In particular, the transition from `fulfillment_processing` to `fulfillment_complete`, which occurs after checkout resolves as the crypto delivery is confirmed on-chain.

The session `status` field progresses through these states: `initialized` > `requires_payment` > `fulfillment_processing` > `fulfillment_complete`. The session moves to `rejected` if the session is blocked.

The webhook payload uses the `CryptoOnrampSession` resource:

```json
{
  "id": "evt_123",
  "object": "event",
  "data": {
    "object": {
      "id": "cos_0MYvv9589O8KAxCGPm84FhVR",
      "object": "crypto.onramp_session",
      "client_secret": "cos_0MYvv9589O8KAxCGPm84FhVR_secret_IGBYKVlTlnJL8UGxji48pKxBO00deNcBuVc",
      "created": 1675794575,
      "livemode": false,
      "status": "fulfillment_complete",
      "transaction_details": {
        "destination_currency": "eth",
        "destination_amount": "0.05",
        "destination_network": "ethereum",
        "fees": {
          "network_fee_monetary": "1.50",
          "transaction_fee_monetary": "3.00"
        },
        "lock_wallet_address": false,
        "source_currency": "usd",
        "source_amount": "100.00",
        "destination_currencies": ["eth"],
        "destination_networks": ["ethereum"],
        "transaction_id": "0xc257f1bdcb142c5b2f49a6928450975a05cd508d79f6e734ce8983170d4a1a95",
        "wallet_address": "0xB00F0759DbeeF5E543Cc3E3B07A6442F5f3928a2",
        "wallet_addresses": {
          "bitcoin": null,
          "ethereum": "0xB00F0759DbeeF5E543Cc3E3B07A6442F5f3928a2",
          "polygon": null,
          "solana": null,
          "stellar": null,
          "destination_tags": null
        }
      }
    }
  }
}
```

## Handle identity challenges 

Risk rules can require a customer to complete an identity challenge even when their transaction amount is within the limit for their current verification tier. In this case, the [Create a CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/create.md) API returns an HTTP `400` error with the `crypto_onramp_missing_document_verification` code.

Retrieve the [CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) and check their current verification tier. If the customer is only verified at L0, first prompt them to complete the [KYC collection step](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-collect-kyc-if-needed) by submitting their date of birth and Social Security number.

After L1 is verified, or the customer meets the [L2 fallback prerequisites](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md#l2-fallback), prompt them to complete the [identity verification step](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-verify-identity-if-needed), where they provide a photo ID and selfie. After they complete the flow, retrieve the CryptoCustomer again and check the L2 verification status. When the status is `verified`, retry creating the CryptoOnrampSession.

Completing the identity challenge also verifies the customer at L2, so their future transactions use the L2 transaction limits.
