<!-- Source URL: https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide?platform=android -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Integrate the Embedded Components onramp

Step-by-step integration guide for the Embedded Components onramp.

# Android


This guide explains how to build your integration with the Android Crypto Onramp SDK. Use it when you need full control over the onramp flow, want to understand each API, or want to customize the flow for your app.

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

## Configure the mobile SDK

### Add the onramp dependency (Client-side)

The [Stripe Android SDK](https://github.com/stripe/stripe-android) is open source and [fully documented](https://stripe.dev/stripe-android/index.html). Add `crypto-onramp` to the `dependencies` block of your [app/build.gradle](https://developer.android.com/studio/build/dependencies) file:

```groovy
dependencies {
    implementation 'com.stripe:crypto-onramp:24.2.0'
}
```

### Opt in to experimental APIs (Client-side)

The SDK is in private preview. You must opt in with the `ExperimentalCryptoOnramp` annotation. Choose one of the following approaches:

#### Per type

```kotlin
@ExperimentalCryptoOnramp
class MyOnrampActivity : AppCompatActivity() {
    // ...
}
```

#### Per file

```kotlin
@file:OptIn(com.stripe.android.crypto.onramp.ExperimentalCryptoOnramp::class)
```

#### Per module

```groovy
// build.gradle
android {
    kotlin {
        compilerOptions {
            freeCompilerArgs.addAll([
                "-opt-in=com.stripe.android.crypto.onramp.ExperimentalCryptoOnramp",
            ])
        }
    }
}
```

### Create the OnrampCoordinator (Client-side)

Create an `OnrampCoordinator` instance to use for all onramp features. Don’t use more than one `OnrampCoordinator` at a time because it relies on a shared internal state.

The callback snippets in this guide are excerpts from the same `OnrampCallbacks` instance. Set `verifyIdentityCallback`, `verifyKycCallback`, `collectPaymentCallback`, `authorizeCallback`, `checkoutCallback`, and `onrampSessionClientSecretProvider` before passing that instance to the builder. Run suspending coordinator calls from a coroutine or a suspending function.

```kotlin
val onrampCoordinator: OnrampCoordinator =
    OnrampCoordinator
        .Builder()
        .build(application, savedStateHandle, callbacks)
```

### Configure the SDK (Client-side)

Before you call any onramp APIs successfully, configure the SDK with the `configure` function on `OnrampCoordinator`. This lets you customize your business display name and appearance so the minimal Stripe UI matches your app. You can also enable Google Pay as a payment option.

```kotlin
val configuration = OnrampConfiguration()
    .merchantDisplayName(merchantDisplayName = "Onramp Example")
    .publishableKey(publishableKey = "pk_test_key")
    // Optional. Include this configuration to enable Google Pay.
    .googlePayConfig(
        GooglePayPaymentMethodLauncher.Config(
            environment = GooglePayEnvironment.Test,
            merchantCountryCode = "US",
            merchantName = "Onramp Example",
            billingAddressConfig = GooglePayPaymentMethodLauncher.BillingAddressConfig(
                isRequired = true,
                format = GooglePayPaymentMethodLauncher.BillingAddressConfig.Format.Full,
                isPhoneNumberRequired = false
            ),
            existingPaymentMethodRequired = false
        )
    )
    .appearance(
        appearance = LinkAppearance()
            .lightColors(
                LinkAppearance.Colors()
                    .primary(Color(0xFF635BFF))
                    .contentOnPrimary(Color.White)
                    .borderSelected(Color.Black)
            )
            .darkColors(
                LinkAppearance.Colors()
                    .primary(Color(0xFF9886E6))
                    .contentOnPrimary(Color(0xFF222222))
                    .borderSelected(Color.White)
            )
            .style(LinkAppearance.Style.ALWAYS_DARK)
            .primaryButton(LinkAppearance.PrimaryButton())
    )

onrampCoordinator.configure(configuration = configuration)
```

### Create a presenter (Client-side)

For UI-based features such as authorization, identity verification, payment collection, and checkout, create an `OnrampCoordinator.Presenter`:

```kotlin
val onrampPresenter = onrampCoordinator.createPresenter(yourActivity)
```

Make sure that the hosting activity uses a Material theme. In your `app/src/main/AndroidManifest.xml`, set `android:theme` to a child of a Material theme such as `Theme.MaterialComponents.DayNight`. We require this for identity verification.

## Collect Google Pay before authentication 

With [Stripe Android SDK 23.22.0](https://github.com/stripe/stripe-android/releases#release-v23.22.0) or later, you can collect Google Pay before calling `authorize` or `registerLinkUser`. Use the returned `KycInfo` to prefill registration and [L0 KYC](https://docs.stripe.com/crypto/onramp/kyc-integration-best-practices.md#platform-pay-l0). Card and bank account collection still require an authenticated Link session.

Set `countryHint` on `OnrampConfiguration` to the customer’s two-letter country code, when known. Include the following options in your SDK configuration before creating the presenter:

```kotlin
val configuration = OnrampConfiguration()
    .merchantDisplayName("My Crypto App")
    .publishableKey("pk_test_...")
    .countryHint("US")
    .googlePayConfig(
        GooglePayPaymentMethodLauncher.Config(
            environment = GooglePayEnvironment.Test,
            merchantCountryCode = "US",
            merchantName = "My Crypto App",
            isEmailRequired = true,
            billingAddressConfig = GooglePayPaymentMethodLauncher.BillingAddressConfig(
                isRequired = true,
                format = GooglePayPaymentMethodLauncher.BillingAddressConfig.Format.Full,
                isPhoneNumberRequired = true
            )
        )
    )
```

The hint selects the onramp merchant of record before KYC establishes the customer’s region. Without a hint, pre-authentication collection defaults to the US. An established KYC region takes precedence over the hint. The hint doesn’t replace `merchantCountryCode` in the Google Pay configuration.

Follow the [Google Pay collection example](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#collect-google-pay) and read `kycInfo` from `OnrampCollectPaymentMethodResult.Completed`. The `kycInfo` property can be `null`. Let the customer review the details and fill any missing properties in your UI. Use the email with `hasLinkAccount` to choose registration or authentication.

For a new customer, follow the [registration terms requirements](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#link-registration-disclosure), then call `registerLinkUser` with the confirmed contact details. You can pass `KycInfo.phone` directly because it’s in E.164 format. If it’s absent, collect a valid E.164 number in your own UI, using `rawPhone` as a prefill when available. Registration creates the crypto customer without presenting a Stripe screen, but it doesn’t return the OAuth access token required by your back end.

For an existing Link account, or an account-already-exists registration error, complete `authorize`.

Before your back end retrieves the customer or creates an onramp session, complete [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize) with a LinkAuthIntent requesting `kyc.status:read` and `crypto:ramp`, then [retrieve access tokens](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#retrieve-access-tokens) after consent succeeds. This also applies to newly registered customers. Keep the tokens on your back end and use the access token in the `Stripe-OAuth-Token` header.

After obtaining backend access, check the customer’s KYC status and submit missing L0 name and address information. Follow the [L0 sequence](https://docs.stripe.com/crypto/onramp/kyc-integration-best-practices.md#platform-pay-l0) to wait for verification and complete the purchase.

For L0, pass `null` for the required constructor arguments `idNumber` and `dateOfBirth`. In a coroutine, submit the confirmed name and address:

```kotlin
val l0Info = KycInfo(
    firstName = confirmedFirstName,
    lastName = confirmedLastName,
    idNumber = null,
    dateOfBirth = null,
    address = confirmedAddress
)
when (val result = onrampCoordinator.attachKycInfo(l0Info)) {
    is OnrampAttachKycInfoResult.Completed -> {
        // Poll the customer's verification status on your back end.
    }
    is OnrampAttachKycInfoResult.Failed -> {
        // Show the error and let the customer correct their information.
    }
}
```

Call `createCryptoPaymentToken` after registration or authentication and submission of the required identity information. If it returns [PlatformPayAccountChangedException](https://docs.stripe.com/crypto/onramp/embedded-components-error-handling-guide.md?platform=android#platform-pay-account-change), present Google Pay again and retry token creation after collection succeeds.

## Authenticate the user

### Check for a Link account (Client-side)

The user must have a [Link](https://link.com) account to complete a purchase. Use `hasLinkAccount` to determine whether the user’s email is associated with an existing Link account.

- If the user has an account, go to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).
- If the user doesn’t have an account, [register a new Link user](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-register-a-new-link-user-if-needed), then go to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).

```kotlin
when (val result = onrampCoordinator.hasLinkAccount(currentEmail)) {
    is OnrampHasLinkAccountResult.Completed -> {
        if (result.hasLinkAccount) {
            // Proceed to authorization.
        } else {
            // Register the user first (see next step).
        }
    }
    is OnrampHasLinkAccountResult.Failed -> {
        // Lookup failed. Inspect result.error and stop.
    }
}
```

### Register a new Link user if needed (Client-side) 

If the user doesn’t have a Link account, use `registerLinkUser` to create one with information collected in your UI. After registration, go to [Authorize](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-authorize).

#### Present the registration terms 

Before the customer confirms registration, display links to the [Link Terms](https://link.com/terms) and [Link Privacy Policy](https://link.com/privacy) in your registration UI. Obtain the approved registration disclosure and presentation requirements for your integration from your Stripe account executive or solutions architect, and use them in this UI. Call `registerLinkUser` only after the customer takes the registration action described by that disclosure. The SDK doesn’t display this disclosure or a Stripe registration screen for you.

```kotlin
val userInfo = LinkUserInfo(
    email = "stripe@stripe.com", // Standard email format, max 800 characters.
    fullName = "Stripe",
    phone = "+17777777777", // E.164 formatted phone number.
    country = "US"
)

when (val result = onrampCoordinator.registerLinkUser(userInfo)) {
    is OnrampRegisterLinkUserResult.Completed -> {
        // Complete authorization and retrieve OAuth tokens on your back end.
    }
    is OnrampRegisterLinkUserResult.Failed -> {
        // Registration failed. Inspect result.error and let the user fix the data.
    }
}
```

### Authorize (Client-side) (Server-side) 

The primary authentication method uses two-factor authorization.

#### Create a LinkAuthIntent 

A `LinkAuthIntent` tracks the scopes of the OAuth requests and the status of user consent. Your back end calls the Create a LinkAuthIntent API with your `OAUTH_CLIENT_ID` and the onramp OAuth scopes, receives the `authIntentId`, and sends it to the client.

#### Client-side

```kotlin
// createAuthIntent is a client-side function that you implement.
// Call your backend to create a LinkAuthIntent with the API.
val result = clientBackend.createAuthIntentId(oauthScopes, authToken)
val authIntentId = result.linkAuthIntentId
```

#### Server-side

```curl
curl -X POST https://login.link.com/v1/link_auth_intent \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "oauth_client_id": "'"$OAUTH_CLIENT_ID"'", "oauth_scopes": "kyc.status:read,crypto:ramp"}'
```

#### Collect user consent

The client calls `authorize` on `OnrampCoordinator.Presenter` with the `authIntentId` to complete consent. The SDK presents any required verification and consent UI. Configure the `authorizeCallback` as part of `OnrampCallbacks` to handle the result.

```kotlin
// Present the authorization dialog.
onrampPresenter.authorize(authIntentId)
```

```kotlin
// Handle the result via callbacks.
OnrampCallbacks()
    .authorizeCallback { result ->
        when (result) {
            is OnrampAuthorizeResult.Consented -> {
                // Save result.customerId and request OAuth tokens on your back end.
            }
            is OnrampAuthorizeResult.Denied -> {
                // User denied consent. Stop the authorization flow.
            }
            is OnrampAuthorizeResult.Canceled -> {
                // User canceled. Let them try again.
            }
            is OnrampAuthorizeResult.Failed -> {
                // Authentication failed. Inspect result.error.
            }
        }
    }
```

#### Request access tokens

If the result is `Consented`, your back end calls the Retrieve Access Tokens API to request access tokens. Store the access token and use it in all subsequent onramp API requests, for example, in the `Stripe-OAuth-Token` header.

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

#### Log out

Call `logOut` when the user logs out of your app to clear all SDK state, including authorization, selected payment method, and crypto payment token.

```kotlin
when (val result = onrampCoordinator.logOut()) {
    is OnrampLogOutResult.Completed -> {
        // Successfully logged out.
    }
    is OnrampLogOutResult.Failed -> {
        // Log out failed. Inspect result.error.
    }
}
```

## Verify identity

For details on KYC tiers and identity requirements, see the [KYC integration guide](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md). For EU-specific identity requirements, see the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md).

### Check whether KYC collection is needed (Server-side)

Your back end calls the [Retrieve a CryptoCustomer](https://docs.stripe.com/api/crypto/customers/retrieve.md) API with the `customerId`. Inspect `kyc_tiers`, including each tier’s `verification_status` and `verification_errors`. If KYC hasn’t started, go to [Collect KYC](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-collect-kyc-if-needed).

For US customers with rejected L1 verification, check [L2 fallback eligibility](https://docs.stripe.com/crypto/onramp/kyc-integration-guide.md#l2-fallback) before collecting KYC again. An eligible customer can continue to [identity verification](https://docs.stripe.com/crypto/onramp/embedded-components-integration-guide.md#step-verify-identity-if-needed) after their first failed L1 attempt if address validation passed.

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId} \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

### Collect KYC if needed (Client-side) 

If the customer needs KYC verification, call `attachKycInfo` to collect and submit KYC data. Present your own interface to collect this information.

> EU customers require additional fields such as `nationalities` and `birthCountry`. See the [EU KYC integration guide](https://docs.stripe.com/crypto/onramp/eu-kyc-integration-guide.md) for the complete list of required fields.

```kotlin
val collectedKycInfo = KycInfo(
    firstName = "FirstName",
    lastName = "LastName",
    idNumber = "000000000",
    dateOfBirth = DateOfBirth(day = 1, month = 1, year = 1990),
    address = PaymentSheet.Address(
        line1 = "123 Main St",
        line2 = "Apt 4B",
        city = "San Francisco",
        state = "CA", // 2-letter uppercase code; see https://en.wikipedia.org/wiki/ISO_3166-2:US
        postalCode = "94111",
        country = "US" // 2-letter uppercase ISO code; see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2
    )
)

when (val result = onrampCoordinator.attachKycInfo(collectedKycInfo)) {
    is OnrampAttachKycInfoResult.Completed -> {
        // KYC attached. Proceed to identity verification if needed or payment flow.
    }
    is OnrampAttachKycInfoResult.Failed -> {
        // KYC failed to attach. Inspect result.error and let the user fix the data.
    }
}
```

### Verify KYC if needed (Client-side)

When a customer already has KYC information, use `verifyKycInfo` on `OnrampCoordinator.Presenter` so the SDK can present a screen with the customer’s existing KYC information for verification. Configure the `verifyKycCallback` as part of `OnrampCallbacks` to handle the result. If the customer needs to update their address, call `verifyKycInfo` again with the updated address.

```kotlin
// Present the KYC verification screen.
onrampPresenter.verifyKycInfo()
```

```kotlin
// Handle the result via callbacks.
OnrampCallbacks()
    .verifyKycCallback { result ->
        when (result) {
            is OnrampVerifyKycInfoResult.Confirmed -> {
                // Details confirmed. Check the customer's verification status on your back end.
            }
            is OnrampVerifyKycInfoResult.UpdateAddress -> {
                // User needs to update their address.
                // Show your address form, then call verifyKycInfo(updatedAddress).
            }
            is OnrampVerifyKycInfoResult.Cancelled -> {
                // User canceled. Let them try again.
            }
            is OnrampVerifyKycInfoResult.Failed -> {
                // Verification failed. Inspect result.error.
            }
        }
    }
```

### Verify identity if needed (Client-side) 

Some customers must verify their identity before they continue to checkout. When required, call `verifyIdentity` on `OnrampCoordinator.Presenter`. It presents a Stripe-hosted flow where the customer uploads an identity document and a selfie.

If the customer uploads the wrong documents or [retrieve a Crypto Customer](https://docs.stripe.com/api/crypto/customers/retrieve.md) returns a failed or rejected verification for the L2 tier, call `verifyIdentity` again to start a new verification session to let the customer re-upload their identity documents.

Verification is asynchronous. After the customer completes the flow, your back end can call the Retrieve a CryptoCustomer API and inspect the `verifications` array to see the result.

```kotlin
onrampPresenter.verifyIdentity()
```

```kotlin
// Handle the result via callbacks.
OnrampCallbacks()
    .verifyIdentityCallback { result ->
        when (result) {
            is OnrampVerifyIdentityResult.Completed -> {
                // Documents uploaded. Poll the customer's verification status on your back end.
            }
            is OnrampVerifyIdentityResult.Cancelled -> {
                // User canceled. Let them try again.
            }
            is OnrampVerifyIdentityResult.Failed -> {
                // Verification failed. Inspect result.error.
            }
        }
    }
```

## Collect payment

### Register a crypto wallet (Client-side) (Server-side)

You must register a wallet address before you can create a payment token. This validates that the address is valid for the given network. Your back end can call the List ConsumerWallets API to determine whether the customer already has wallets on file.

If the list is empty or the customer wants to add another address, have the client call `registerWalletAddress` with the customer’s chosen address and network. You can reuse a previously registered wallet in future sessions.

#### List ConsumerWallets

#### curl

```bash
curl "https://api.stripe.com/v1/crypto/customers/{customerId}/crypto_consumer_wallets" \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Register a wallet

```kotlin
when (val result = onrampCoordinator
                    .registerWalletAddress("address", CryptoNetwork.Bitcoin)) {
    is OnrampRegisterWalletAddressResult.Completed -> {
        // Wallet registered. Proceed to collect payment method.
    }
    is OnrampRegisterWalletAddressResult.Failed -> {
        // Registration failed. Inspect result.error and let the user retry.
    }
}
```

### Collect a payment method (Client-side) (Server-side)

You must collect a payment method before a transaction can occur. Your back end can call the List PaymentTokens API to determine which payment methods the user already has. If the list is empty or the customer wants to use a different method, have the client call `collectPaymentMethod` on `OnrampCoordinator.Presenter`.

We support cards (`PaymentMethodSelection.Card()`), bank accounts (`PaymentMethodSelection.BankAccount()`), or both (`PaymentMethodSelection.CardAndBankAccount()`), and Google Pay (`PaymentMethodSelection.GooglePay`). For card and bank account, `collectPaymentMethod` presents the Stripe wallet UI, which lists existing stored payment methods, lets the user add new ones, and lets the user select one.

> EU sessions support card payments. Pass `PaymentMethodSelection.Card()` as the payment method type. Bank account payment methods aren’t supported for EU transactions.

#### List PaymentTokens

#### curl

```bash
curl https://api.stripe.com/v1/crypto/customers/{customerId}/payment_tokens \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-OAuth-Token: $ACCESS_TOKEN" \
  -H "Stripe-Version: 2026-12-16.endive;crypto_onramp_beta=v2"
```

#### Collect a payment method

```kotlin
// Use Card() for card only, BankAccount() for bank account only,
// or CardAndBankAccount() to let the user choose either,
// or GooglePay(currencyCode = "USD", amount = 500L) for Google Pay.
// For EU sessions, use Card() only — bank accounts aren't supported.
onrampPresenter.collectPaymentMethod(PaymentMethodSelection.Card())
```

```kotlin
// Handle the result via callbacks.
OnrampCallbacks()
    .collectPaymentCallback { result ->
        when (result) {
            is OnrampCollectPaymentMethodResult.Completed -> {
                // Use result.displayData in your UI.
                // Use result.kycInfo, when present, to prefill customer details.
                // For pre-authentication collection, register or authenticate next.
            }
            is OnrampCollectPaymentMethodResult.Cancelled -> {
                // User canceled. Let them try again.
            }
            is OnrampCollectPaymentMethodResult.Failed -> {
                // Collection failed. Inspect result.error.
            }
        }
    }
```

After payment method selection succeeds, the callback returns a `PaymentMethodDisplayData` instance with `icon`, `label`, `type`, and `sublabel` properties that you can use in your UI to show the selected payment method.

#### Collect Google Pay 

To collect Google Pay, include `googlePayConfig` when you configure the SDK, before creating the presenter. Then use the `googlePayIsReadyCallback` on `OnrampCallbacks` to determine whether to show the Google Pay button. When the customer taps the button, pass `PaymentMethodSelection.GooglePay` to `collectPaymentMethod`. Set `label` to your business or product name to identify the purchase in the Google Pay sheet when supported. The `amount` is in the currency’s smallest unit (for example, `500` is 5.00 USD).

```kotlin
onrampPresenter.collectPaymentMethod(
    PaymentMethodSelection.GooglePay(
        currencyCode = "USD",
        amount = 500L,
        label = "My Company (through Stripe)"
    )
)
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

### Create a payment token (Client-side)

Create a payment token by calling `createCryptoPaymentToken`. Use the returned token when you create the `CryptoOnrampSession`.

```kotlin
when (val result = onrampCoordinator.createCryptoPaymentToken()) {
    is OnrampCreateCryptoPaymentTokenResult.Completed -> {
        val paymentToken = result.cryptoPaymentToken
        // Pass paymentToken to your back end to create the onramp session.
    }
    is OnrampCreateCryptoPaymentTokenResult.Failed -> {
        // Token creation failed. Inspect result.error.
    }
}
```

### Create a crypto onramp session (Server-side)

From your UI, determine the amount, source currency such as `usd`, destination currency such as `usdc`, and network. Your back end calls the [Create a CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/create.md) API to create a [CryptoOnrampSession](https://docs.stripe.com/api/crypto/onramp_sessions/object.md). The Android SDK doesn’t provide APIs for session creation. Your back end handles this step. The example shows how a client application might call your back end.

> For EU sessions, set `source_currency` to `eur`.

#### Client-side

```kotlin
val result = clientBackend.createOnrampSession(
    paymentToken = paymentToken,
    walletAddress = wallet.address,
    authToken = authToken,
    destinationNetwork = wallet.network
)

when (result) {
    is Result.Success -> {
        // Session created. Use result.sessionId for checkout.
    }
    is Result.Failure -> {
        // Creation failed. Show error and let the user retry.
    }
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

### Perform checkout (Client-side) (Server-side)

Call `performCheckout` on `OnrampCoordinator.Presenter` to run the checkout flow. It presents a UI for required actions, such as `3DS`.

You must implement the `onrampSessionClientSecretProvider` callback as part of `OnrampCallbacks`. The SDK invokes it to perform the onramp checkout. Have it call your back end, which calls the [onramp session checkout endpoint](https://docs.stripe.com/api/crypto/onramp_sessions/checkout.md) with the session ID. Your back end returns the `client_secret` from the response, which your callback then returns to the SDK. This callback might be called more than once during a single checkout (for example, after the SDK handles a required next action such as 3DS).

> Always call the onramp session checkout endpoint from within this callback—never call it directly from your back end outside of `performCheckout`. The SDK invokes the callback because it must handle any required payment next actions, such as 3DS authentication, between checkout calls. Calling the checkout endpoint directly might appear to succeed in a sandbox (where next actions are rarely required), but the transaction isn’t considered finalized until `performCheckout` returns a successful result.

For ACH, the API might indicate that `mandate_data` is missing. Collect acceptance and send it on a later checkout call if required.

#### Client-side

```kotlin
// Configure the client secret provider in your callbacks.
OnrampCallbacks()
    .onrampSessionClientSecretProvider { sessionId ->
        // Call your back end, which calls POST /v1/crypto/onramp_sessions/{sessionId}/checkout
        // with the session ID, and return the client_secret from the response.
        callBackendCheckout(sessionId)
    }
```

```kotlin
// Start checkout.
onrampPresenter.performCheckout(onrampSessionId = sessionId)
```

```kotlin
// Handle the result via callbacks.
OnrampCallbacks()
    .checkoutCallback { result ->
        when (result) {
            is OnrampCheckoutResult.Completed -> {
                // Purchase complete. Show success.
            }
            is OnrampCheckoutResult.Canceled -> {
                // User canceled. Let them try again.
            }
            is OnrampCheckoutResult.Failed -> {
                // Checkout failed. Inspect result.error.
            }
        }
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

## Troubleshoot the integration

For errors and fixes specific to the Android integration, see [Handle errors](https://docs.stripe.com/crypto/onramp/embedded-components-error-handling-guide.md?platform=android#sdk-errors).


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
