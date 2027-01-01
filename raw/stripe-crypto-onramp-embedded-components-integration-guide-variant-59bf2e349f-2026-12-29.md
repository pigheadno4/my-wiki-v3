<!-- Source URL: https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide?platform=react-native -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Integrate the Embedded Components onramp

Step-by-step integration guide for the Embedded Components onramp.

# React Native


This guide provides step-by-step instructions for you to build your integration. Use this when you need full control over the onramp flow, want to understand each API, or want to customize the flow for your app. Alternatively, see the [quickstart](https://docs.stripe.com/crypto/onramp/embedded-components-quickstart.md) for a minimal example that shows the full flow, or explore the [example app](https://github.com/stripe-samples/crypto-embedded-components-onramp?platform=react-native) for a complete React Native project that demonstrates the full crypto purchase flow.

## Before you begin

- The Embedded Components onramp is only available to users in the US (excluding New York).
- The Embedded Components API is in private preview. No API calls succeed until onboarding is complete, including in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes). To request access:
  1. [Submit your application](https://docs.stripe.com/crypto/onramp.md#submit-your-application).
  2. Work with your Stripe account executive or solutions architect to complete onboarding before you start your integration. This includes, but isn’t limited to:
     - Confirm that your account is enrolled in the required feature gates for the Embedded Components onramp APIs and Link OAuth APIs.
     - Enable Link as a payment method in your [Dashboard](https://dashboard.stripe.com/settings/payment_methods).
     - For bank account payment collection, you must currently enable [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit.md#enablement) in your account’s default payment method configuration in the [Dashboard](https://dashboard.stripe.com/settings/payment_methods).
     - Obtain your OAuth client ID and client secret. Stripe provisions these credentials, and you need them for the [authentication flow](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#authentication).

     - Confirm that your app is registered as a trusted application. We require this before you can use the SDK, including for simulator testing.
- After onboarding is complete, obtain your secret key and [publishable API key](https://docs.stripe.com/keys.md#obtain-api-keys) from the [API keys page](https://dashboard.stripe.com/apikeys).
- The server-side SDK bindings in this guide are only available in private-preview releases. Install the latest private-preview version listed in the [server-side SDKs](https://docs.stripe.com/sdks/server-side.md#stripeclient).

Configure a Stripe server-side client before using the server-side examples:

```javascript
const Stripe = require('stripe');
const stripe = Stripe(process.env.STRIPE_SECRET_KEY, {
  apiVersion: `${Stripe.API_VERSION};crypto_onramp_beta=v2`,
});
```

## Mobile SDK configuration

### Step 1: Install the Stripe React Native SDK 

Use [Stripe React Native SDK 0.82.0](https://github.com/stripe/stripe-react-native/releases#release-v0.82.0) or later for Platform Pay collection before authentication, wallet contact prefilling for KYC, and the checkout flow below. Upgrade existing integrations before using this flow.

For Expo projects, install the SDK:

```shell
npx expo install @stripe/stripe-react-native@^0.82.0
```

Use an Expo SDK compatible with this Stripe SDK version, upgrading Expo if needed. Confirm that the installed Stripe SDK is 0.82.0 or later:

```shell
npm ls @stripe/stripe-react-native
```

After upgrading the Stripe React Native package, rebuild your native app.

For bare React Native projects, follow the installation instructions in the [README](https://github.com/stripe/stripe-react-native?tab=readme-ov-file). See the [requirements section](https://github.com/stripe/stripe-react-native?tab=readme-ov-file#requirements) for the minimum compatible Expo SDK, React Native, iOS, and Android versions.

### Step 2: Add the onramp dependency (Client-side)

By default, the onramp dependency isn’t included in the Stripe React Native SDK to reduce bundle size. Include it as follows, depending on your platform.

#### Bare React Native App

```properties
# android/gradle.properties
StripeSdk_includeOnramp=true
```

```ruby
# ios/Podfile – add pod
pod 'stripe-react-native/Onramp', path: '../node_modules/@stripe/stripe-react-native'
```

#### Expo

```json
// [Expo] Add `"includeOnramp": true` (default false)
{
  "expo": {
    ...
    "plugins": [
      [
        "@stripe/stripe-react-native",
        {
          "merchantIdentifier": string | string [],
          "enableGooglePay": boolean,
          "includeOnramp": boolean
        }
      ]
    ]
  }
}
```

```shell
# Add Expo BuildProperties (https://docs.expo.dev/versions/latest/sdk/build-properties/)
npx expo install expo-build-properties
```

If you’re testing on a physical device, install [expo-dev-client](https://docs.expo.dev/versions/latest/sdk/dev-client/) to avoid Metro bundler connection issues:

```shell
npx expo install expo-dev-client
```

### Step 3: Use StripeProvider (Client-side)

Wrap your app with [StripeProvider](https://stripe.dev/stripe-react-native/api-reference/functions/StripeProvider.html) at a high level so Stripe functionality is available throughout your component tree. Key properties:

- `publishableKey`: Your Stripe publishable key.
- `merchantIdentifier`: Your Apple Merchant ID (required for Apple Pay).
- `urlScheme`: Required for return URLs in authentication flows.

You need this component to initialize the Stripe SDK in your React Native application before using payment-related features.

```jsx
import { StripeProvider } from '@stripe/stripe-react-native';

function App() {
  return (
    <StripeProvider
      publishableKey="pk_test_..."
      merchantIdentifier="merchant.identifier"
      urlScheme="your-url-scheme"
    >
      {/* Your app components */}
    </StripeProvider>
  );
}
```

### Step 4: Configure the onramp SDK (Client-side)

Before you can successfully call any onramp APIs, you need to configure the SDK using the `configure` method. It’s provided by the [useOnramp()](https://stripe.dev/stripe-react-native/api-reference/functions/useOnramp.html) hook. The `configure` method takes an instance of [Onramp.Configuration](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.Configuration.html) to customize your business display name and lightly customize elements in Stripe-provided interfaces, such as the user’s wallet, one-time passcode authorization, and identity verification UI.

```javascript
import React from 'react';
import { useOnramp } from '@stripe/stripe-react-native';

function OnrampComponent() {
  const { configure } = useOnramp();

  React.useEffect(() => {
    const setupOnramp = async () => {
      const result = await configure({
        merchantDisplayName: 'My Crypto App',
        // Optional. On Android, include this configuration to enable Google Pay.
        googlePay: {
          merchantCountryCode: 'US',
          merchantName: 'My Crypto App',
          testEnv: __DEV__,
        },
        appearance: {
          lightColors: {
            primary: '#2d22a1',
            contentOnPrimary: '#ffffff',
            borderSelected: '#07b8b8'
          },
          darkColors: {
            primary: '#800080',
            contentOnPrimary: '#ffffff',
            borderSelected: '#526f3e'
          },
          style: 'ALWAYS_DARK',
          primaryButton: { cornerRadius: 8, height: 48 }
        }
      });

      if (result.error) {
        console.error('Configuration failed:', result.error.message);
      }
    };
    setupOnramp();
  }, [configure]);

  return null;
}
```

## Collect Platform Pay before authentication 

With [Stripe React Native SDK 0.82.0](https://github.com/stripe/stripe-react-native/releases#release-v0.82.0) or later, you can call `collectPaymentMethod('PlatformPay', params)` before `authorize` or `registerLinkUser`. Use the returned `kycInfo` to prefill registration and [L0 KYC](https://docs.stripe.com/crypto/onramp/kyc-integration-best-practices.md#platform-pay-l0). Card and bank account collection still require an authenticated Link session.

Set `countryHint` in `configure` to the customer’s two-letter country code, when known. This selects the onramp merchant of record before KYC establishes the customer’s region. It doesn’t replace `merchantCountryCode` in the wallet configuration. Without a hint, pre-authentication collection defaults to the US. The customer’s established KYC region takes precedence over the hint.

For Google Pay, request contact details in `configure`, before collection:

```javascript
const configurationResult = await configure({
  merchantDisplayName: 'My Crypto App',
  countryHint: 'US', // Use the customer's country, when known.
  appearance: {},
  googlePay: {
    merchantCountryCode: 'US',
    merchantName: 'My Crypto App',
    testEnv: __DEV__,
    isEmailRequired: true,
    billingAddressConfig: {
      isRequired: true,
      format: 'Full',
      isPhoneNumberRequired: true,
    },
  },
});
if (configurationResult.error) {
  // Show the error and stop before collection.
  return;
}
```

For Apple Pay, request contact details in the collection parameters, as shown in [Collect Apple Pay](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#collect-apple-pay). Check wallet support before presenting either wallet. After successful collection, use `result.kycInfo` to fill your registration and KYC forms. Collect missing properties and let the customer correct the information before submitting it.

For a new Link account, follow the [registration terms requirements](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#link-registration-disclosure) and call `registerLinkUser` with the confirmed email, `phone`, country, and full name. The SDK returns `phone` in E.164 format, so you can pass it directly to registration. If only `rawPhone` is available, prefill your phone form and obtain a valid E.164 number first. Registration creates the crypto customer without presenting a Stripe screen, but it doesn’t return the OAuth access token required by your back end.

For an existing account, call `authorize` with a LinkAuthIntent from your back end. Also handle an account-already-exists error from registration by switching to this flow.

Before your back end retrieves the customer or creates an onramp session, complete [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize) with a LinkAuthIntent requesting `kyc.status:read` and `crypto:ramp`, then [retrieve access tokens](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#retrieve-access-tokens) after consent succeeds. This also applies to newly registered customers. Keep the tokens on your back end and use the access token in the `Stripe-OAuth-Token` header.

After obtaining backend access, retrieve the customer’s KYC status. If L0 information is needed, submit only the confirmed name and address:

```javascript
// confirmedKycInfo contains wallet details reviewed and completed in your UI.
const kycResult = await attachKycInfo({
  firstName: confirmedKycInfo.firstName,
  lastName: confirmedKycInfo.lastName,
  address: confirmedKycInfo.address,
});
if (kycResult.error) {
  // Show the error and let the customer correct their information.
  return;
}
// Poll the crypto customer from your back end for the verification result.
```

Complete required verification before creating the onramp session. Call `createCryptoPaymentToken` only after registration or authentication and submission of the required identity information. If token creation reports a [Platform Pay account change](https://docs.stripe.com/crypto/onramp/embedded-components-error-handling-guide.md?platform=react-native#platform-pay-account-change), present the wallet again and retry token creation. Collecting a payment method doesn’t charge the customer or complete checkout.

## Authentication

### Step 1: Check for a Link account (Client-side)

The customer must have a [Link](https://link.com) account to complete a purchase. Use `hasLinkAccount` to determine if the customer’s email is associated with an existing Link account. See the [HasLinkAccountResult](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.HasLinkAccountResult.html) for the return type and the [CryptoOnrampError](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CryptoOnrampError.html) for the error type.

- If they have an account, proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).
- If they don’t, use [Register a new Link user](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-register-a-new-link-user-if-needed), then proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).

```jsx
const { hasLinkAccount, registerLinkUser, authorize } = useOnramp();

const linkResult = await hasLinkAccount('user@example.com');
if (linkResult.error) return;

if (linkResult.hasLinkAccount) {
  // Proceed to authorization.
} else {
  // Register the user first (see next step).
}
```

### View example

```jsx
function AuthComponent() {
  const { hasLinkAccount, registerLinkUser } = useOnramp();

  const handleAuth = async () => {
    const linkResult = await hasLinkAccount('user@example.com');

    if (linkResult.error) {
      // Lookup failed. Show linkResult.error.message and stop.
      return;
    }

    if (linkResult.hasLinkAccount) {
      // User has Link account. Proceed to authorization.
    } else {
      const userInfo = {
        email: 'user@example.com', // Standard email format, max 800 characters.
        phone: '+12125551234', // E.164 formatted phone number.
        country: 'US',
        fullName: 'John Smith',
      };

      // Present the registration disclosure and wait for the customer's
      // registration action in your UI before making this call.
      const registerResult = await registerLinkUser(userInfo);

      if (registerResult.error) {
        // Registration failed. Show registerResult.error.message and let the user fix the data.
      } else if (registerResult.customerId) {
        // Complete authorization and retrieve OAuth tokens on your back end.
      }
    }
  };

  return <Button title="Authenticate" onPress={handleAuth} />;
}
```

### Step 2: Register a new Link user (if needed) (Client-side) 

If the customer doesn’t have a Link account, use `registerLinkUser` to create one with the customer information collected from your UI. After registration, proceed to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize). See the [RegisterLinkUserResult](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.RegisterLinkUserResult.html) for the return type and the [CryptoOnrampError](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CryptoOnrampError.html) for the error type.

#### Present the registration terms 

Before the customer confirms registration, display links to the [Link Terms](https://link.com/terms) and [Link Privacy Policy](https://link.com/privacy) in your registration UI. Obtain the approved registration disclosure and presentation requirements for your integration from your Stripe account executive or solutions architect, and use them in this UI. Call `registerLinkUser` only after the customer takes the registration action described by that disclosure. The SDK doesn’t display this disclosure or a Stripe registration screen for you.

```jsx
const userInfo = {
  email: 'user@example.com', // Standard email format, max 800 characters.
  phone: '+12125551234', // E.164 formatted phone number.
  country: 'US',
  fullName: 'John Smith',
};
const registerResult = await registerLinkUser(userInfo);
if (registerResult.error) return;
if (registerResult.customerId) {
  // Complete authorization and retrieve OAuth tokens on your back end.
}
```

### Step 3: Authorize (Client-side) (Server-side) 

The primary method of authentication is through two-factor authorization.

#### Create a LinkAuthIntent 

A `LinkAuthIntent` tracks scopes of the OAuth requests and the status of user consent. Your back end calls the [Create a LinkAuthIntent](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#create-a-linkauthintent) API with your `OAUTH_CLIENT_ID` and the onramp OAuth scopes.  LinkAuthIntent will return a `authIntentId`, which your back end can share with your client application.

#### Client-side

```jsx
// createAuthIntent is a client-side function you must implement.
// Call your back end to create a LinkAuthIntent using the API.
const authIntentResponse = await createAuthIntent(
  email,
  // This is your OAUTH_CLIENT_ID, which identifies your application in the Link OAuth flow.
  authToken,
  'kyc.status:read,crypto:ramp'
);
const authIntentId = authIntentResponse.data.authIntentId;
```

#### Server-side

```curl
curl -X POST  https://login.link.com/v1/link_auth_intent \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "oauth_client_id": "'"$OAUTH_CLIENT_ID"'", "oauth_scopes": "kyc.status:read,crypto:ramp"}'

# Response
{
  "id": "lai_xxxx",
  "expires_at": 1756238966
}
```

#### User consents

The client calls `authorize` with the `authIntentId` to complete consent. The `authorize` SDK looks up and verifies the user’s Link session, shows them what your app is requesting (the OAuth scopes) on a consent screen or inline on the OTP screen, and collects their approval.

The SDK then sends that consent to Stripe so your back end can exchange the intent for an access token and finish the flow. The result includes a `customerId` that must be used for all subsequent onramp API calls. See the [AuthorizeResult](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.AuthorizeResult.html) for the return type and the [CryptoOnrampError](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CryptoOnrampError.html) for the error type.

```jsx
const result = await authorize(authIntentId);

if (result?.error?.code === 'Canceled') {
  // User canceled. Dismiss and let them try again.
} else if (result?.error) {
  // Error occurred. Show result.error.message and stop.
} else if (result?.status === 'Consented' && result.customerId) {
  // User consented. Store the authIntentId securely for future visits.
  // Call your backend to retrieve an OAuth access token, then proceed to identity flow.
} else if (result?.status === 'Denied') {
  // User denied. Explain they need to consent to continue, or let them try again.
}
```

#### Request access tokens

If the result is `Consented`, your back end calls the [Retrieve Access Tokens](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#retrieve-access-tokens) API to request an OAuth access token and, when issued, a refresh token. Your back end can retrieve an OAuth access token when needed or securely store the returned tokens for reuse. To limit credential exposure, we recommend that you don’t send OAuth access tokens or refresh tokens to the client. Use the access token on subsequent onramp API requests (for example, in the `Stripe-OAuth-Token` header).

```shell
# Request
curl -X POST https://login.link.com/v1/link_auth_intent/{authIntentId}/tokens \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>"

# Response
{
  "access_token": "liwltoken_xxx",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh": {
    "refresh_token": "liwlrefresh_xxx",
    "expires_in": 31536000
  }
}
```

## Identity

For details on KYC tiers and their identity requirements, see the [KYC integration guide](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md). For EU-specific identity requirements, see the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md).

### Step 1: Check if KYC collection is needed (Server-side)

Your back end calls the [Retrieve a CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) API with the `customerId`. Inspect `kyc_tiers`, including each tier’s `verification_status` and `verification_errors`. If KYC hasn’t started, proceed to [Collect KYC](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-collect-kyc-if-needed).

For US customers with rejected L1 verification, check [L2 fallback eligibility](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md#l2-fallback) before collecting KYC again. An eligible customer can continue to [identity verification](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-verify-identity-if-needed) after their first failed L1 attempt if address validation passed.

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

### View example

```javascript
async function getCryptoCustomer(req, res) {
  const { id } = req.params;
  const oauthToken = req.headers['stripe-oauth-token'];

  const customer = await stripe.crypto.customers.retrieve(
    id,
    {},
    {headers: {'Stripe-OAuth-Token': oauthToken ?? ''}}
  );

  res.json({
    customerId: customer.id,
    providedFields: customer.provided_fields ?? [],
    kycRegion: customer.kyc_region,
    kycTiers: customer.kyc_tiers ?? [],
  });
}
```

### Step 2: Collect KYC (if needed) (Client-side) 

If the customer needs KYC verification, your client calls `attachKycInfo` to collect and submit user KYC data. Present your own interface to the user to collect this KYC information. See [KycInfo](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.KycInfo.html) for the full parameter type and the [CryptoOnrampError](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CryptoOnrampError.html) for the error type.

> EU customers require additional fields such as `nationalities` and `birthCountry`. See the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md) for the complete list of required fields.

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function AttachKYCComponent() {
  const { attachKycInfo } = useOnramp();

  const handleAttachKycInfo = async () => {
    const kycInfo = {
      firstName: "FirstName",
      lastName: "LastName",
      idNumber: '000000000',   // Full ID number — for US, only SSN is currently supported.
      dateOfBirth: {           // Object with numeric fields, not a date string.
        day: 1,                // Day of month (1-31).
        month: 1,              // Month of year (1-12).
        year: 1990,            // Full 4-digit year.
      },
      address: {
        line1: '123 Main St',
        line2: 'Apt 4B',
        city: 'San Francisco',
        state: 'CA', // 2-letter uppercase code; see https://en.wikipedia.org/wiki/ISO_3166-2:US
        postalCode: '94111',
        country: 'US', // 2-letter uppercase ISO code; see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2
      },
    };

    const result = await attachKycInfo(kycInfo);

    if (result?.error) {
      // KYC failed to attach. Show result.error.message and let the user fix the data or retry.
    } else {
      // KYC attached. Proceed to identity verification (if needed) or payment flow.
    }
  };

  return <Button title="Attach KYC" onPress={handleAttachKycInfo} />;
}
```

### Step 3: Verify KYC and update address (if needed) (Client-side)

When a user already has KYC information, use `presentKycInfoVerification` to let them review and update it. This method presents a Stripe-hosted screen showing the user’s existing KYC data. See the [VerifyKycResult](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.VerifyKycResult.html) for the return type and the [CryptoOnrampError](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CryptoOnrampError.html) for the error type.

> Only address updates are currently supported. Other KYC fields can’t be modified.

The typical flow is:

1. Call `presentKycInfoVerification(null)` to show existing KYC data. The SDK returns `Confirmed` if the user accepts, or `UpdateAddress` if they want to edit their address.
2. If the result status is `UpdateAddress`, show your address form to collect a new address.
3. Call `presentKycInfoVerification(updatedAddress)` with the new address to submit and verify it.
4. If the result status is `Confirmed`, the address is updated.

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function VerifyKYCComponent() {
  const { presentKycInfoVerification } = useOnramp();

  const handlePresentKycVerification = async () => {
    // Step 1: Show existing KYC data for review.
    const reviewResult = await presentKycInfoVerification(null);

    if (reviewResult?.error) {
      // Verification failed or user canceled.
      return;
    }

    if (reviewResult?.status === 'Confirmed') {
      // User confirmed existing data. Proceed to identity verification (if needed) or payment flow.
      return;
    }

    if (reviewResult?.status === 'UpdateAddress') {
      // Step 2: User wants to edit their address. Show your address form and collect input.
      const updatedAddress = await collectAddressFromUser();

      // Step 3: Submit the updated address.
      const updateResult = await presentKycInfoVerification({
        line1: updatedAddress.line1,
        line2: updatedAddress.line2,
        city: updatedAddress.city,
        state: updatedAddress.state,
        postalCode: updatedAddress.postalCode,
        country: updatedAddress.country,
      });

      if (updateResult?.error) {
        // Update failed. Show updateResult.error.message and let the user retry.
      } else if (updateResult?.status === 'Confirmed') {
        // Address updated. Proceed to identity verification (if needed) or payment flow.
      }
    }
  };

  return <Button title="Verify KYC" onPress={handlePresentKycVerification} />;
}
```

### Step 4: Verify identity (if needed) (Client-side) 

Some users must verify their identity before continuing with checkout. When required, use the `verifyIdentity` method. It presents a Stripe-hosted flow where the user uploads an identity document and a selfie.

If the user uploads the wrong documents or [retrieve a Crypto Customer](https://docs.stripe.com/api/crypto/customers/retrieve.md) returns a failed or rejected verification for the L2 tier, call `verifyIdentity` again to start a new verification session to let the user re-upload their identity documents.

Verification is asynchronous. After the user completes the flow, your back end can call the [Retrieve a CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) API and inspect the verifications array to see the results.

On Android, the Stripe Identity SDK requires the app’s theme to extend `Theme.MaterialComponents`. For example, Expo defaults to `Theme.AppCompat`, so you need a config plugin to change the theme.

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function VerifyIdentityComponent() {
  const { verifyIdentity } = useOnramp();

  const handleVerifyIdentity = async () => {
    const result = await verifyIdentity();

    if (result?.error?.code === 'Canceled') {
      // User canceled. Dismiss and let them try again.
    } else if (result?.error) {
      // Verification failed. Show result.error.message and let the user retry.
    } else {
      // Documents submitted. Poll the customer's verification status before proceeding.
    }
  };

  return <Button title="Verify Identity" onPress={handleVerifyIdentity} />;
}
```

## Payment

### Step 1: Register a crypto wallet (Client-side) (Server-side)

A [ConsumerWallet](https://docs.stripe.com/api/crypto/consumer_wallets/object.md) must be registered before you can create a [PaymentToken](https://docs.stripe.com/api/crypto/payment_tokens/list.md). This validates that the address is valid for the given network. Your back end can call the [List ConsumerWallets](https://docs.stripe.com/api/crypto/consumer_wallets/list.md) API to see whether the user already has wallets on file.

If the list is empty or the user wants to add another address, have the client call `registerWalletAddress` with the user’s chosen address and network. Replace the address and network with user-provided values. You can use a previously registered wallet in future sessions. For all valid network values, see [Network](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#supported-networks-and-currencies).

#### List ConsumerWallets

#### curl

```bash
curl "https://api.stripe.com/v1/crypto/customers/{customerId}/crypto_consumer_wallets" \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Register a wallet

```jsx
import { Button } from 'react-native';
import { Onramp, useOnramp } from '@stripe/stripe-react-native';
function RegisterWalletComponent() {
  const { registerWalletAddress } = useOnramp();

  const handleRegisterWallet = async () => {
    const result = await registerWalletAddress("0x000…", Onramp.CryptoNetwork.ethereum);

    if (result?.error) {
      // Registration failed. Show result.error.message and let the user retry with a different address.
    } else {
      // Wallet registered. Proceed to collect payment method.
    }
  };

  return <Button title="Register Wallet" onPress={handleRegisterWallet} />;
}
```

### Step 2: Collect a payment method (Client-side) (Server-side)

You must first collect a payment method before a transaction can occur. Your back end can call the [List PaymentTokens](https://docs.stripe.com/api/crypto/payment_tokens/list.md) API to see which payment methods the user already has. If the list is empty or the user wants to use a different method, have the client call `collectPaymentMethod`.

Pass `Card` (card only), `BankAccount` (bank account only), or `CardAndBankAccount` (lets the user choose either) to `collectPaymentMethod`. For Apple Pay or Google Pay, pass `PlatformPay` with platform-specific params. For Card and Bank Account, `collectPaymentMethod` presents Stripe’s wallet user interface, which lists existing stored payment methods, allows the user to add new ones, and select one. Upon successful payment method selection, it returns an instance of [CollectPaymentMethodResult](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.CollectPaymentMethodResult.html), which includes a `displayData` property (icon, label, sublabel) that you can use in your UI to show the selected payment method.

> EU sessions support card payments. Pass `'Card'` as the payment method type. Bank account payment methods aren’t supported for EU transactions.

#### List PaymentTokens

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId}/payment_tokens \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Collect a payment method

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function CollectPaymentMethodComponent() {
  const { collectPaymentMethod } = useOnramp();

  const handleCollectPaymentMethod = async () => {
    // Pass 'Card' for card only, 'BankAccount' for bank account only,
    // or 'CardAndBankAccount' to let the user choose either.
    // For EU sessions, pass 'Card' only — bank accounts aren't supported.
    const result = await collectPaymentMethod('Card');

    if (result?.error?.code === 'Canceled') {
      // User canceled. Dismiss and let them try again.
    } else if (result?.error) {
      // Collection failed. Show result.error.message and let the user retry.
    } else if (result?.displayData) {
      // Payment method selected. Use result.displayData in your UI, then call createCryptoPaymentToken.
    }
  };

  return <Button title="Collect Payment Method" onPress={handleCollectPaymentMethod} />;
}
```

#### Collect Apple Pay 

To collect Apple Pay, first check [isPlatformPaySupported](https://stripe.dev/stripe-react-native/api-reference/functions/isPlatformPaySupported.html) in [useStripe()](https://stripe.dev/stripe-react-native/api-reference/functions/useStripe.html). See [Apple Pay on React Native](https://docs.stripe.com/apple-pay.md?platform=react-native#check-if-apple-pay-supported). If the customer chooses Apple Pay, pass `PlatformPay` and [Onramp.OnrampPlatformPayParams](https://stripe.dev/stripe-react-native/api-reference/types/Onramp.OnrampPlatformPayParams.html) to `collectPaymentMethod`.

The `label` of the final `cartItems` entry identifies the purchase in the Apple Pay sheet. Use your business or product name without a leading `Pay` because Apple adds it where appropriate. Set `isPending` to `true` with a zero amount because fees aren’t determined until checkout.

```jsx
import React from 'react';
import {
  PlatformPay,
  PlatformPayButton,
  useOnramp,
  useStripe,
} from '@stripe/stripe-react-native';

function CollectApplePayComponent() {
  const { collectPaymentMethod } = useOnramp();
  const { isPlatformPaySupported } = useStripe();
  const [isSupported, setIsSupported] = React.useState(false);

  React.useEffect(() => {
    isPlatformPaySupported().then(setIsSupported);
  }, [isPlatformPaySupported]);

  const handleCollectApplePay = async () => {
    const result = await collectPaymentMethod('PlatformPay', {
      applePay: {
        merchantCountryCode: 'US',
        currencyCode: 'USD',
        requiredBillingContactFields: [
          PlatformPay.ContactField.Name,
          PlatformPay.ContactField.PostalAddress,
        ],
        requiredShippingAddressFields: [
          PlatformPay.ContactField.EmailAddress,
          PlatformPay.ContactField.PhoneNumber,
        ],
        cartItems: [
          {
            label: 'My Company (through Stripe)',
            amount: '0.00',
            paymentType: PlatformPay.PaymentType.Immediate,
            isPending: true,
          },
        ],
      },
    });
    // Handle the result.
  };

  if (!isSupported) {
    return null;
  }

  return (
    <PlatformPayButton
      onPress={handleCollectApplePay}
      style={{ width: '100%', height: 44 }}
    />
  );
}
```

#### Collect Google Pay

To collect Google Pay, include `googlePay` when you configure the onramp SDK in Step 4. Then check [isPlatformPaySupported](https://stripe.dev/stripe-react-native/api-reference/functions/isPlatformPaySupported.html) in [useStripe()](https://stripe.dev/stripe-react-native/api-reference/functions/useStripe.html). See [Google Pay on React Native](https://docs.stripe.com/google-pay.md?platform=react-native#react-native-create-enable-google-pay). If the customer chooses Google Pay, pass `PlatformPay` and `Onramp.OnrampPlatformPayParams` to `collectPaymentMethod`. Set `label` to your business or product name to identify the purchase in the Google Pay sheet when supported. The `amount` is in the currency’s smallest unit (for example, `500` is 5.00 USD).

```jsx
import React from 'react';
import {
  PlatformPayButton,
  useOnramp,
  useStripe,
} from '@stripe/stripe-react-native';

function CollectGooglePayComponent() {
  const { collectPaymentMethod } = useOnramp();
  const { isPlatformPaySupported } = useStripe();
  const [isSupported, setIsSupported] = React.useState(false);

  React.useEffect(() => {
    isPlatformPaySupported({ googlePay: { testEnv: __DEV__ } }).then(
      setIsSupported
    );
  }, [isPlatformPaySupported]);

  const handleCollectGooglePay = async () => {
    const result = await collectPaymentMethod('PlatformPay', {
      googlePay: {
        currencyCode: 'USD',
        amount: 500,
        label: 'My Company (through Stripe)',
      },
    });
    // Handle the result.
  };

  if (!isSupported) {
    return null;
  }

  return (
    <PlatformPayButton
      onPress={handleCollectGooglePay}
      style={{ width: '100%', height: 44 }}
    />
  );
}
```

#### Use wallet contact details 

Platform Pay collection can return `kycInfo` with the following optional properties. Collect any missing information in your own UI before registration or KYC submission.

| Property                           | Use                                                                                                                                                                      |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `firstName`, `lastName`, `address` | Prefill the customer’s identity information and submit it for KYC after registration or authentication.                                                                  |
| `email`                            | Check for a Link account and prefill registration.                                                                                                                       |
| `phone`                            | An E.164 phone number that you can pass directly to `registerLinkUser`. This property is absent if the SDK can’t normalize the wallet’s phone number.                    |
| `rawPhone`                         | The original phone string from the wallet, when provided. Use it to prefill your phone form if `phone` is absent. Don’t pass an unformatted value to `registerLinkUser`. |

Request the postal address whenever you request a phone number. The address country lets the SDK normalize national phone numbers. All properties remain optional, even when you request them from the wallet. Email, phone, and raw phone are for registration and prefilling your UI. They aren’t submitted as KYC properties.

For [L0 KYC](https://docs.stripe.com/crypto/onramp/kyc-integration-best-practices.md#platform-pay-l0), submit only `firstName`, `lastName`, and `address` after registration or authentication, then check the customer’s verification status. Wallet collection doesn’t bypass KYC requirements or transaction limits.

### Step 3: Create a payment token (Client-side)

Create a [PaymentToken](https://docs.stripe.com/api/crypto/payment_tokens/list.md) by calling `createCryptoPaymentToken`. Use the returned token when creating the [CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/object.md).

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function CreatePaymentTokenComponent() {
  const { createCryptoPaymentToken } = useOnramp();

  const handleCreateCryptoPaymentToken = async () => {
    const result = await createCryptoPaymentToken();
    if (result?.error) {
      // Token creation failed. Show result.error.message and let the user retry.
    } else {
      // Token created. Pass result.cryptoPaymentToken to createOnrampSession.
    }
  };

  return <Button title="Create Payment Token" onPress={handleCreateCryptoPaymentToken} />;
}
```

### Step 4: Create a crypto onramp session (Server-side)

From your UI, determine the amount, source currency (for example, `usd`), destination currency (for example, `usdc`), and network. Your back end calls the [Create a CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/create.md) API to create a [CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/object.md). The Stripe React Native SDK doesn’t provide APIs for creating a crypto onramp session. It happens on your back end. The example below shows how a client application might call your back end. Adapt it to your use case.

> For EU sessions, set `source_currency` to `eur`.

#### Client-side

```jsx
function CreateOnrampSessionComponent() {
  const handleCreateOnrampSession = async () => {
    // createOnrampSession is a client-side function you must implement.
    // Call your back end to create a CryptoOnrampSession using the API.
    const result = await createOnrampSession({
      uiMode: "headless",
      cryptoCustomerId,
      cryptoPaymentToken,
      sourceAmount: 100.0,       // Pass source_amount OR destination_amount, not both.
      sourceCurrency: "usd",
      destinationCurrency: "usdc",
      destinationNetwork: Onramp.CryptoNetwork.ethereum,  // Singular: pins the transaction to this network.
      destinationNetworks: [Onramp.CryptoNetwork.ethereum], // Array: must be set when walletAddress is set.
      walletAddress,
      customerIpAddress,
    });

    if (result.success) {
      const sessionId = result.data.id;
      // Call performCheckout with sessionId.
    } else {
      // Creation failed. Show error and let the user retry.
    }
  };

  return <Button title="Create onramp Session" onPress={handleCreateOnrampSession} />;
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

### Step 5: Perform checkout (Client-side) (Server-side)

Call `performCheckout` to run the checkout flow for a crypto onramp session. It presents a UI for any required actions such as 3DS.

You must implement a client-side callback that the SDK invokes to perform the onramp checkout. Have it call your back end, which calls the [onramp session checkout endpoint](https://docs.stripe.com/api/crypto/onramp_sessions/checkout.md) with the session ID. Your back end returns the `client_secret` from the response, which your callback then returns to the SDK. This callback might be called more than once during a single checkout (for example, after the SDK handles a required next action such as 3DS).

> Always call the onramp session checkout endpoint from within this callback—never call it directly from your back end outside of `performCheckout`. The SDK invokes the callback because it must handle any required payment next actions, such as 3DS authentication, between checkout calls. Calling the checkout endpoint directly might appear to succeed in a sandbox (where next actions are rarely required), but the transaction isn’t considered finalized until `performCheckout` returns a successful result.

For ACH, the API might indicate that `mandate_data` is missing. Collect acceptance and send it on a later checkout call if required.

#### Client-side

```jsx
import { Button } from 'react-native';
import { useOnramp } from '@stripe/stripe-react-native';

function CheckoutComponent() {
  const { performCheckout } = useOnramp();

  const handleCheckout = async () => {
    const result = await performCheckout(sessionId, async () => {
      // Call your back end, which calls POST /v1/crypto/onramp_sessions/{sessionId}/checkout
      // and return the client_secret from the response.
      // Throw an Error on failure.
      const clientSecret = await callBackendCheckout(sessionId);
      return clientSecret;
    });

    if (result.error?.code === 'Canceled') {
      // User canceled. Dismiss and let them try again.
    } else if (result.error) {
      // Checkout failed. Show result.error.message and let the user retry.
    } else {
      // Purchase complete. Show success and that crypto was sent to their wallet.
    }
  };

  return <Button title="Complete Purchase" onPress={handleCheckout} />;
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

## React Native SDK

| SDK method                                  | Presents a UI | What the user sees                                                                                                                                                                                                                             |
| ------------------------------------------- | ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `registerLinkUser`                          | No            | Creates the account using details from your UI or Platform Pay. Follow the [registration terms requirements](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#link-registration-disclosure) before registration. |
| `authorize(authIntentId)`                   | Yes           | Link consent screen (or consent inline on OTP screen).                                                                                                                                                                                         |
| `attachKycInfo`                             | Optional      | Initial KYC submission only. Collect KYC in your own UI and pass data in. Errors if the user is already verified.                                                                                                                              |
| `presentKycInfoVerification`                | Yes           | Review KYC and update addresses for verified users. Pass `null` to review existing data, or an address object to update.                                                                                                                       |
| `verifyIdentity`                            | Yes           | The Stripe-hosted flow (document + selfie). Can be called again to re-upload identity documents.                                                                                                                                               |
| `collectPaymentMethod` (Card / BankAccount) | Yes           | The Stripe wallet UI: list saved methods, add new, choose one.                                                                                                                                                                                 |
| `collectPaymentMethod` (PlatformPay)        | Yes           | The Apple Pay or Google Pay sheet. Can run before registration or authentication and return contact details for KYC.                                                                                                                           |
| `performCheckout`                           | Maybe         | Only when needed (for example, 3DS).                                                                                                                                                                                                           |
| `registerWalletAddress`                     | No            | No UI. You pass the address and network.                                                                                                                                                                                                       |

## Troubleshooting

### App attestation is missing or device can’t use native Link

The Embedded Components onramp SDKs require device attestation to verify that API requests come from a legitimate app. To troubleshoot app attestation errors, check the following:

- Confirm your app is registered as a trusted application with Stripe. Contact your Stripe account executive or solutions architect to register your app. Stripe requires registration for both *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) and live mode. Make sure the bundle identifier on iOS or package name on Android matches the value registered with Stripe.

- Confirm your app includes the App Attest entitlement on iOS. Your app must include the `com.apple.developer.devicecheck.appattest-environment` entitlement.

- Confirm you’re running on a supported device and using a supported distribution method. We support simulators in *sandboxes* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes), but not in live mode. In live mode, use a physical device. On iOS, you can run from Xcode on a physical device, distribute through [TestFlight](https://developer.apple.com/testflight/), or publish to the App Store. When running from Xcode, set `com.apple.developer.devicecheck.appattest-environment` to `production` in your entitlements file, and delete and reinstall the app if you previously used the `development` environment.

- If you’re testing on an Android emulator and see the error `Native Link is not available`, confirm that your emulator uses a system image that includes Google APIs or Google Play. Standard emulator images without Google APIs don’t support the app attestation required by the SDK.

### Unrecognized request URL

If your API calls return a `404` with an `invalid_request_error` and the message `Unrecognized request URL`, your account might not be enrolled in the private preview or might be missing one or more required feature gates.

Contact your Stripe account executive or solutions architect to confirm that your account has access to all required feature gates for the Embedded Components onramp.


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
