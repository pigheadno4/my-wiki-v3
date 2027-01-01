<!-- Source URL: https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page?platform=android -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Build a checkout with Mobile Checkout Elements

Build a native checkout in your app with Mobile Checkout Elements and the Checkout Sessions API.

Mobile Checkout Elements are modular UI components that you can combine to build a native checkout flow in your app.

This guide shows you how to combine the [Currency Selector Element](https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing.md), [Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element.md), [Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address), and [Payment Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#payment-element) so customers can pay with express payment options or a traditional payment form.

## How Elements work together

When you create multiple Elements for the same Checkout Session, they automatically share data and coordinate their behavior.

- The Shipping Address Element updates the address used to calculate taxes and totals.
- The Currency Selector Element updates the currency and amounts shown by the other Elements and your app.
- The Express Checkout Element and Payment Element share the same Checkout Session and coordinate confirmation so that only one Element confirms the payment.

Choose the Elements that match your checkout requirements. You don’t need to include all four. Configure the Elements you use with the same controller so they share the Checkout Session. In React Native, configure them with the same `useCheckoutElements` hook.

| Element | When to use it | How to use it |
| --- | --- | --- |
| [Currency Selector Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#currency-selector) | Let eligible customers choose between your integration currency and their local currency with [Adaptive Pricing](https://docs.stripe.com/payments/mobile/checkout-sessions/adaptive-pricing.md). | Place it near the order total so customers can review the amount in their selected currency before paying. It displays only when Adaptive Pricing is available. Render amounts from the latest Session so your order summary reflects currency changes. |
| [Express Checkout Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#express-checkout) | Offer express payments with Apple Pay on iOS, Google Pay on Android, and Link when available. | Place it before the standard payment options. It displays buttons based on device and payment method eligibility and confirms the Session as part of the wallet flow. Handle its confirmation result without requiring the customer to tap your **Pay** button afterward. Pair it with the Payment Element for customers who can’t or don’t want to use an express payment method. |
| [Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address) | Collect a delivery address for orders that require shipping, or let customers edit an existing address. Omit it when you don’t need a shipping address or collect one with your own UI. | Add a control to present the address sheet when the customer adds or edits an address. Set the allowed shipping countries on the Session, and display the saved address and updated tax and totals from the latest Session before confirmation. |
| [Payment Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#payment-element) | Let customers select a payment method and enter payment details for your standard checkout flow. | Embed it inline to keep payment fields on your checkout screen, or present it as a sheet from a payment method selection control to keep the screen compact. Display the selected payment option from the Session, then use your own **Pay** button to [confirm the Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session). |

### Want access to Mobile Checkout Elements?

Mobile Checkout Elements is in private preview. Share your email address to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page" \
  -d '{"email": "EMAIL", "preview": "elements_beta_preview"}'
```

# Android


## Set up Stripe [Server-side] [Client-side]

First, you need a Stripe account. [Register now](https://dashboard.stripe.com/register).

### Server-side 

This integration requires endpoints on your server that talk to the Stripe API. The server examples in this guide use Node.js with Express. Install the official [Stripe Node.js library](https://github.com/stripe/stripe-node) and Express:

```bash
npm install stripe express
```

If your server uses another language, use the [official library](https://docs.stripe.com/sdks/server-side.md) for that language.

### Client-side 

The [Stripe Android SDK](https://github.com/stripe/stripe-android) is open source and [fully documented](https://stripe.dev/stripe-android/). To install the SDK, add `stripe-android` to the `dependencies` block of your [app/build.gradle](https://developer.android.com/studio/build/dependencies) file:

#### Kotlin

```kotlin
dependencies {
    implementation("com.stripe:stripe-android:24.2.0")
}
```

Mobile Checkout Elements renders inline Elements with Jetpack Compose. Render your checkout page and inline Elements from composable functions.

You also need to set your [publishable key](https://dashboard.stripe.com/apikeys) so that the SDK can make API calls to Stripe. To get started quickly, you can hardcode this on the client while you’re integrating, but fetch the publishable key from your server in production.

```kotlin
import com.stripe.android.PaymentConfiguration

// Set your publishable key: remember to change this to your live publishable key in production
// See your keys here: https://dashboard.stripe.com/apikeys
PaymentConfiguration.init(context, publishableKey = "<<YOUR_PUBLISHABLE_KEY>>")
```

Call `PaymentConfiguration.init` before you call `configure` on the `CheckoutElementsController`. You can build the controller, create its presenter, and get Elements from the presenter before you set the key. This lets you fetch the publishable key from your server in the same request as the Checkout Session client secret.

Import the Mobile Checkout Elements classes that you use from these packages.

```kotlin
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.elements.CurrencySelectorElement
import com.stripe.android.elements.ExpressCheckoutElement
import com.stripe.android.elements.PaymentElement
import com.stripe.android.elements.ShippingAddressElement
```

Opt in on each class or function that uses Mobile Checkout Elements:

```kotlin
import com.stripe.android.checkout.CheckoutSessionPreview

@OptIn(CheckoutSessionPreview::class)
class CheckoutViewModel : ViewModel() {
    // Configure CheckoutElementsController here.
}
```

Android doesn’t require a return URL. The SDK returns the customer to your app after authentication, such as 3D Secure, without changes to your app’s manifest.

Private-preview API names and behavior can change before public preview.

### Set up Google Pay 

The Stripe Android SDK doesn’t add the Google Pay API manifest entry automatically. Add it to your app before offering Google Pay.

To use Google Pay, first enable the Google Pay API by adding the following to the `<application>` tag of your **AndroidManifest.xml**:

```xml
<application>
  ...
  <meta-data
    android:name="com.google.android.gms.wallet.api.enabled"
    android:value="true" />
</application>
```

For more details, see Google Pay’s [Set up Google Pay API](https://developers.google.com/pay/api/android/guides/setup) for Android.

After you enable the Google Pay API in your manifest, the Express Checkout Element displays Google Pay by default when the customer’s device and wallet are eligible. See [Google Pay](https://docs.stripe.com/google-pay.md?platform=android) for additional setup and testing requirements.

## Enable payment methods

View your [payment methods settings](https://dashboard.stripe.com/settings/payment_methods) and enable the payment methods you want to support. You need at least one payment method enabled to create a *Checkout Session* (A Checkout Session represents your customer's session as they pay for one-time purchases or subscriptions through Checkout. After a successful payment, the Checkout Session contains a reference to the Customer, and either the successful PaymentIntent or an active Subscription).

By default, Stripe enables cards and other common payment methods that can help you reach more customers, but we recommend turning on additional payment methods that are relevant for your business and customers. See [Payment method support](https://docs.stripe.com/payments/payment-methods/payment-method-support.md) for product and payment method support, and our [pricing page](https://stripe.com/pricing/local-payment-methods) for fees.

## Create a Checkout Session [Server-side]

You must have access to the Mobile Checkout Elements private preview and use API version `2026-03-25.preview` or a later preview version. Set your server SDK’s API version explicitly, including the `.preview` suffix.

On your server, [create a Checkout Session](https://docs.stripe.com/api/checkout/sessions/create.md) when the customer starts checkout. Set [ui_mode](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-ui_mode) to `mobile_elements` and provide at least one item in [items](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-items) with its [type](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-items-type) set to `one_time_price`.

The following example sets [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email) for a customer whose email you already have on file. If you need to collect or edit an email, follow [Provide the customer email](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#collect-email) to configure the Session for your scenario.

This example doesn’t collect a shipping address. To collect one, also set `shipping_address_collection` as shown in [Add the Shipping Address Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#shipping-address).

```javascript
// Don't put any keys in code. See /keys-best-practices.
const express = require('express');
const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY, {
  apiVersion: '2026-12-16.preview',
});

const app = express();
app.use(express.json());

app.post('/create-checkout-session', async (req, res) => {
  try {
    const session = await stripe.checkout.sessions.create({
      ui_mode: 'mobile_elements',
      customer_email: 'jenny.rosen@example.com',
      items: [
        {
          type: 'one_time_price',
          one_time_price: {
            items: [
              {
                price_data: {
                  currency: 'usd',
                  unit_amount: 5000,
                  product_data: {
                    name: 'Painting class fee',
                    description: '1-hour painting class',
                  },
                },
                quantity: 1,
              },
            ],
          },
        },
      ],
    });

    res.json({
      clientSecret: session.client_secret,
      publishableKey: '<<YOUR_PUBLISHABLE_KEY>>',
    });
  } catch (error) {
    res.status(500).json({error: error.message});
  }
});

app.listen(4242, () => console.log('Listening on port 4242'));
```

Your app calls this endpoint when the customer starts checkout and uses the returned `clientSecret` to load the Session. The response also includes your publishable key, so your app can get both values in one request.

Before you run the server, set the `STRIPE_SECRET_KEY` environment variable to your secret key. In production, load the secret key from a secrets manager or a secure environment variable. See [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices.md).

The private preview supports the `one_time_price` type only.

## Optional: Save payment methods [Server-side]

To save payment methods, associate the Checkout Session with a *Customer* (Customer objects and some v2 Account objects represent customers of your business. They let you reuse payment methods and track multiple payments). When creating the Session, pass an existing Customer ID in the [customer](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer) parameter. Alternatively, set [customer_creation](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_creation) to `always` and save the Customer ID returned on the [completed Session](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-customer).

Next, choose whether saving payment methods is optional or required in your checkout flow. Add the following parameters when creating the Checkout Session. If you use an existing `Customer`, replace `customer_email` with `customer`.

### Let the customer choose

To let customers choose whether to save their payment method for future checkouts, enable [payment_method_save](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-saved_payment_method_options-payment_method_save):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  saved_payment_method_options: {
    payment_method_save: 'enabled',
  },
  // Include your line items and other Checkout Session configuration.
});
```

The Payment Element displays a **Save payment details for future purchases** checkbox. If the customer selects it, Stripe saves the payment method with [allow_redisplay](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-allow_redisplay) set to `always`. To display the saved payment method by default in a later Checkout Session, pass the same Customer ID.

### Save unconditionally

To save payment methods without offering customers a choice at checkout, set [payment_settings.setup_future_usage](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_settings-setup_future_usage):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  payment_settings: {
    setup_future_usage: 'off_session',
  },
  // Include your line items and other Checkout Session configuration.
});
```

This saves payment methods without offering customers a choice and limits available payment methods to those that support `setup_future_usage`. To save only specific payment method types, set [setup_future_usage](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-payment_method_options-card-setup_future_usage) for each type instead:

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  payment_method_options: {
    card: {
      setup_future_usage: 'off_session',
    },
  },
  // Include your line items and other Checkout Session configuration.
});
```

When you save a new payment method this way, Stripe sets [allow_redisplay](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-allow_redisplay) to `limited` on the saved `PaymentMethod`. By default, Checkout displays only payment methods with `allow_redisplay` set to `always`. To display a payment method saved with `limited` in a later Checkout Session, pass the same Customer ID and include both `always` and `limited` in [allow_redisplay_filters](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-saved_payment_method_options-allow_redisplay_filters):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  customer: '{{CUSTOMER_ID}}',
  saved_payment_method_options: {
    allow_redisplay_filters: ['always', 'limited'],
  },
  // Include your line items and other Checkout Session configuration.
});
```

## Handle errors 

If `configure`, a Checkout Session update, or payment confirmation fails, show the `displayMessage` to the customer. Both `OperationResult.Failed` and `Result.Failed` provide `displayMessage`, a localized message with a generic fallback, and `error`, a `Throwable` you can log for diagnostics. For express payments, show the `displayMessage` from the `Result.Failed` that the Express Checkout Element sends to your result callback.

In the examples, `showError` represents how your app shows the message, such as in an alert or as inline text.

## Configure the controller [Client-side]

Configure each Element that you use, then initialize the `CheckoutElementsController` with those configurations.

Build the controller in a `ViewModel` so its `SavedStateHandle` preserves checkout state across configuration changes and process recreation. Delegate suspending checkout operations from your UI to `ViewModel` methods that run them in `viewModelScope.launch`.

Call your server’s [Create a Checkout Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-checkout-session) endpoint when the customer starts checkout. Use the returned `publishableKey` to call `PaymentConfiguration.init` before you pass the `clientSecret` to `controller.configure`.

Use your app’s networking client or `HttpURLConnection`, as shown here. Replace `https://example.com` with your server’s URL and make sure your app declares the `android.permission.INTERNET` permission in its manifest.

```kotlin
import java.io.IOException
import java.net.HttpURLConnection
import java.net.URL
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject

data class CheckoutSessionResponse(
    val clientSecret: String,
    val publishableKey: String,
)

object CheckoutBackend {
    suspend fun createSession(): CheckoutSessionResponse = withContext(Dispatchers.IO) {
        val connection = URL("https://example.com/create-checkout-session")
            .openConnection() as HttpURLConnection
        try {
            connection.requestMethod = "POST"
            connection.connectTimeout = 15000
            connection.readTimeout = 15000
            if (connection.responseCode !in 200..299) {
                throw IOException("Unable to create Checkout Session.")
            }
            val response = connection.inputStream.bufferedReader().use {
                JSONObject(it.readText())
            }
            CheckoutSessionResponse(
                clientSecret = response.getString("clientSecret"),
                publishableKey = response.getString("publishableKey"),
            )
        } finally {
            connection.disconnect()
        }
    }
}
```

Expose UI state as a `StateFlow` that your composables collect to display loading, errors, and the order confirmation. Store it in the `SavedStateHandle` so it survives process recreation along with the controller’s state. Add each Element’s configuration as shown in its section.

Implement `Parcelable` with `@Parcelize` for any UI state you store in `SavedStateHandle`. Enable the [Parcelize plugin](https://developer.android.com/kotlin/parcelize) in your app module’s Gradle file.

#### Kotlin

```kotlin
plugins {
    id("kotlin-parcelize")
}
```

```kotlin
import android.app.Application
import android.os.Parcelable
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.SavedStateHandle
import androidx.lifecycle.viewModelScope
import com.stripe.android.PaymentConfiguration
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.checkout.CheckoutSessionPreview
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import kotlinx.parcelize.Parcelize

@Parcelize
data class CheckoutUiState(
    // The ID of the Session that this checkout displays.
    val sessionId: String? = null,
    val errorMessage: String? = null,
    val isCreatingSession: Boolean = false,
    val isComplete: Boolean = false,
) : Parcelable

@OptIn(CheckoutSessionPreview::class)
class CheckoutViewModel(
    application: Application,
    private val savedStateHandle: SavedStateHandle,
) : AndroidViewModel(application) {
    val uiState: StateFlow<CheckoutUiState> =
        savedStateHandle.getStateFlow(UI_STATE_KEY, CheckoutUiState())

    val controller = CheckoutElementsController.Builder(
        application = application,
        savedStateHandle = savedStateHandle,
    )
        .resultCallback(::handleCheckoutResult)
        .build()

    init {
        if (!uiState.value.isComplete &&
            (controller.session.value == null || uiState.value.isCreatingSession)
        ) {
            startCheckout()
        }
    }

    fun startCheckout() {
        // controller.session keeps the previous Session until configure succeeds,
        // so reset the UI state to stop displaying it.
        updateUiState { CheckoutUiState(isCreatingSession = true) }

        viewModelScope.launch {
            try {
                val response = CheckoutBackend.createSession()
                PaymentConfiguration.init(
                    getApplication(),
                    publishableKey = response.publishableKey,
                )

                val configuration = CheckoutElementsController.Configuration()
                // Add the configuration for each Element as shown in its section.

                val result = controller.configure(
                    clientSecret = response.clientSecret,
                    configuration = configuration,
                )
                when (result) {
                    is CheckoutElementsController.OperationResult.Succeeded -> updateUiState {
                        it.copy(sessionId = controller.session.value?.id)
                    }
                    is CheckoutElementsController.OperationResult.Failed -> updateUiState {
                        it.copy(errorMessage = result.displayMessage)
                    }
                }
            } catch (error: CancellationException) {
                throw error
            } catch (error: Exception) {
                showError("Unable to load checkout. Try again later.")
            } finally {
                updateUiState { it.copy(isCreatingSession = false) }
            }
        }
    }

    fun showError(message: String) {
        updateUiState { it.copy(errorMessage = message) }
    }

    fun clearError() {
        updateUiState { it.copy(errorMessage = null) }
    }

    private fun handleCheckoutResult(result: CheckoutElementsController.Result) {
        when (result) {
            is CheckoutElementsController.Result.Completed ->
                updateUiState { it.copy(isComplete = true) }
            is CheckoutElementsController.Result.Canceled -> Unit
            is CheckoutElementsController.Result.Failed -> showError(result.displayMessage)
        }
    }

    private fun updateUiState(transform: (CheckoutUiState) -> CheckoutUiState) {
        savedStateHandle[UI_STATE_KEY] = transform(uiState.value)
    }

    override fun onCleared() {
        controller.destroy()
        super.onCleared()
    }

    private companion object {
        const val UI_STATE_KEY = "checkout_ui_state"
    }
}
```

Each `CheckoutElementsController.Configuration` setter updates the configuration and returns the same instance. You can chain the setters or call them as separate statements on the same `configuration` value.

To start another checkout, call `startCheckout` again to create a new Checkout Session on your server and configure the same controller with the new client secret. `controller.session` keeps the previous Session until `configure` succeeds, and keeps it if `configure` fails. To avoid displaying or confirming the previous Session, compare `session.id`, the Checkout Session ID (for example, `cs_test_123`), with the ID that your app expects. The example `ViewModel` stores the ID after `configure` succeeds, and the Activity displays the checkout only when the IDs match.

### Create the presenter 

Create one presenter for the Activity in `onCreate`, and retain the presenter and the Element instances that it returns. You can create the presenter and get its Elements before you call `configure`. Display or present an Element after the configuration succeeds, which is when `controller.session` becomes non-null.

The presenter is a `CheckoutElementsPresenter`. Its Elements are `PaymentElement`, `ShippingAddressElement`, `CurrencySelectorElement`, and `ExpressCheckoutElement`, from `com.stripe.android.elements`. To pass them to a composable, use these types as parameters, or pass lambdas such as `{ paymentElement.Content() }` or `{ presenter.confirm() }`.

```kotlin
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.viewModels
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import com.stripe.android.checkout.CheckoutElementsPresenter
import com.stripe.android.checkout.CheckoutSessionPreview
import com.stripe.android.elements.PaymentElement

@OptIn(CheckoutSessionPreview::class)
class CheckoutActivity : ComponentActivity() {
    private val viewModel: CheckoutViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        val presenter: CheckoutElementsPresenter = viewModel.controller.createPresenter(this)
        val paymentElement: PaymentElement = presenter.paymentElement()
        // Get any other Elements that you use from the presenter as shown in their sections.

        setContent {
            val uiState by viewModel.uiState.collectAsState()
            val isUpdating by viewModel.controller.isUpdating.collectAsState()
            // Copy the delegated value to a local val so that Kotlin can smart-cast it.
            val session = viewModel.controller.session.collectAsState().value

            when {
                uiState.isComplete -> OrderConfirmationScreen()
                session != null && session.id == uiState.sessionId -> CheckoutScreen(
                    session = session,
                    isUpdating = isUpdating,
                    paymentElement = paymentElement,
                    errorMessage = uiState.errorMessage,
                    onPay = {
                        viewModel.clearError()
                        presenter.confirm()
                    },
                )
                uiState.isCreatingSession || isUpdating -> CircularProgressIndicator()
                else -> Text(uiState.errorMessage.orEmpty())
            }
        }
    }
}

// Your app's order confirmation, which isn't part of the SDK.
@Composable
fun OrderConfirmationScreen() {
    Text("Thanks for your order!")
}
```

`controller.isUpdating` covers controller operations, but not the server request that creates the Session. Keep `isCreatingSession` true until configuration finishes so the Activity displays a progress indicator throughout loading. The Activity passes the loaded Session and `isUpdating` to `CheckoutScreen`, so its composables don’t collect them again. Build `CheckoutScreen` from these composables:

- `OrderSummary`, defined in [Render the order summary](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#render-order-summary), displays line items and totals.
- `paymentElement.Content()`, described in [Add the Payment Element](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#payment-element), displays the Payment Element.
- `PayButton`, defined in [Confirm the Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session), displays errors and confirms the Session.

[Assemble the checkout screen](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#complete-checkout-screen) shows the complete `CheckoutScreen` for a checkout that uses only the Payment Element.

### Process recreation 

After Android recreates your process, the controller automatically restores any configured Session from the `SavedStateHandle`. In that case, `controller.session.value` is already non-null in the new `ViewModel`. Don’t call `configure` again for the restored Session. You don’t need to call `PaymentConfiguration.init` again to confirm it.

Start `CheckoutActivity` when the customer starts a checkout. The example `ViewModel` creates the Session and configures the controller during initialization, unless it restores a configured Session or a completed checkout. If the process ends while the initial load is in progress, it starts the request again. Don’t call `configure` from a `LaunchedEffect` or unconditionally in `onCreate`, because both run again after process recreation.

> Configuring the Currency Selector Element doesn’t guarantee that Adaptive Pricing is available for a Session.

## Provide the customer email [Server-side] [Client-side]

A Checkout Session requires a valid customer email before confirmation. Stripe uses this email for fraud prevention, to recognize returning Link customers, and to send receipts if you enable them. This checkout email is separate from a payment method’s billing email.

Choose the approach that matches your app:

### If you already have an email

If you always have an email on file and don’t need customers to edit it during checkout, set [customer_email](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer_email) when you create the Checkout Session, or pass [customer](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-customer) with a `Customer` that has an email. You don’t need an email field in your checkout UI.

An email provided through `customer_email` or `Customer.email` is immutable in the client SDK. Don’t set `defaults.email` or call `updateEmail` for that Session. Attempting to override a server-provided email returns an error.

### If you need to collect or edit an email

If you don’t always have an email, collect it with your own UI. Use this approach if you already have an email but want customers to be able to edit it during checkout.

Don’t set `customer_email` or pass a `Customer` that already has an email. If you have an initial email, set it in the Checkout configuration defaults before initialization:

```kotlin
val configuration = CheckoutElementsController.Configuration()
    .defaults(
        CheckoutElementsController.Configuration.Defaults()
            .email(customerEmail)
    )
    .paymentElement(PaymentElement.Configuration())
```

Prefill the email field with that value. Call `updateEmail` when the customer enters or changes their email address. If the update fails, show the error to the customer as described in [Handle errors](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#handle-errors). Provide a valid email address before confirming the Checkout Session. If you omit it, confirmation fails.

Delegate email updates to the `ViewModel` so the asynchronous call runs in `viewModelScope`:

```kotlin
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

fun updateEmail(email: String) {
    viewModelScope.launch {
        val result = controller.updateEmail(email)
        if (result is CheckoutElementsController.OperationResult.Failed) {
            showError(result.displayMessage)
        }
    }
}
```

When the customer submits their email address, call `viewModel.updateEmail(email)`.

## Render the order summary [Client-side]

Treat the `CheckoutElementsController`’s session as the source of truth for your checkout UI. Render line items, discounts, tax, shipping, and totals using it. Observe session changes so your UI updates after a customer applies a promotion code, changes an address, selects a currency, or makes other changes, as well as after your app makes changes.

On Android, the [CheckoutActivity](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) collects the `CheckoutElementsController.session` and `CheckoutElementsController.isUpdating` `StateFlow` values and passes them to your composables. Disable controls that mutate or confirm the checkout while `isUpdating` is true.

Read line items from `session.orderSummaryItems` and totals from `session.totals`. Each amount provides `amount`, a localized string that you can display without formatting, and `minorUnitsAmount` for calculations.

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.checkout.CheckoutSessionPreview

@OptIn(CheckoutSessionPreview::class)
@Composable
fun OrderSummary(session: CheckoutElementsController.Session) {
    Column {
        session.orderSummaryItems
            .filterIsInstance<CheckoutElementsController.Session.OrderSummaryItem.OneTimePrice>()
            .flatMap { it.items }
            .forEach { item ->
                Text("${item.displayName} × ${item.quantity}: ${item.amountDetails.total.amount}")
            }

        Text("Total ${session.totals.total.amount}")
    }
}
```

## Optional: Add the Currency Selector Element [Client-side]

Add the Currency Selector Element near your order total. It updates the Checkout Session when the customer selects a currency.

The Currency Selector Element displays only when Adaptive Pricing is available. Enable Adaptive Pricing in your [Payments settings](https://dashboard.stripe.com/settings/adaptive-pricing) in the Dashboard, or set [adaptive_pricing.enabled](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-adaptive_pricing-enabled) to `true` on your server when you create the Checkout Session.

Before calling `controller.configure`, add the Currency Selector Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```kotlin
configuration.currencySelectorElement(CurrencySelectorElement.Configuration())
```

Get the Element from the [presenter](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) in `onCreate`. Display it after the configuration succeeds.

```kotlin
val currencySelector = presenter.currencySelectorElement()
```

```kotlin
if (session.isCurrencySelectorAvailable) {
    currencySelector.Content()
}
```

## Optional: Add the Express Checkout Element [Client-side]

The Express Checkout Element displays express payment buttons for Google Pay and Link.

Add it before the standard payment options. It confirms the [Session](https://docs.stripe.com/api/checkout/sessions/object.md) after the customer completes a wallet payment.

After the Checkout Session loads, the Element determines which buttons to display based on the customer’s device, wallet setup, your payment method settings, and the Element configuration.

### Configure the Element

Before calling `controller.configure`, add the Express Checkout Element to the same configuration as your Payment Element and other checkout settings, as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout). The Element is only available if `configuration.expressCheckoutElement` has been set:

```kotlin
configuration.expressCheckoutElement(ExpressCheckoutElement.Configuration())
```

Google Pay and Link display by default when available. Google Pay also requires [manifest setup](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-google-pay). Set either method’s `display` option to `Never` to hide it. Use `googlePayConfiguration` to customize the Google Pay button type.

### Display the Element

Get the Element from the [presenter](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) in `onCreate`. Display it after the configuration succeeds.

```kotlin
val expressCheckoutElement = presenter.expressCheckoutElement()
```

Render its content before the Payment Element in your checkout:

```kotlin
expressCheckoutElement.Content()
```

The Express Checkout Element renders no content when no express payment methods are eligible. Keep the Payment Element available as another way to pay. For custom labels or separators, [observe availability](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=android#observe-availability).

For eligibility rules and Stripe-controlled payment method order, see [Enable payment methods](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=android#enable-payment-methods). For customization options, see [Customize the buttons](https://docs.stripe.com/payments/mobile/checkout-sessions/express-checkout-element/accept-a-payment.md?platform=android#customize-buttons).

### Handle confirmation results

The Element sends confirmation results to the callback supplied to `CheckoutElementsController.Builder`. Handle `CheckoutElementsController.Result.Completed`, `CheckoutElementsController.Result.Canceled`, and `CheckoutElementsController.Result.Failed`, as shown when you [confirm the Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session).

The same callback receives results from the Express Checkout Element and from `presenter.confirm()`. If you need to attribute a result to an Element, record when your app calls `presenter.confirm()` and use that record in the callback.

## Optional: Add the Shipping Address Element [Client-side]

If you ship physical goods, use the Shipping Address Element to collect a delivery address. If you don’t need a shipping address, skip this section.

Present the Shipping Address Element when the customer adds or edits a delivery address. After the customer saves an address, the Element updates the Checkout Session and dismisses.

Read the updated shipping address, tax, and totals from the `CheckoutElementsController.session`.

On your server, set [shipping_address_collection.allowed_countries](https://docs.stripe.com/api/checkout/sessions/create.md#create_checkout_session-shipping_address_collection-allowed_countries) to the countries that you ship to when you [create the Checkout Session](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-checkout-session):

```javascript
const session = await stripe.checkout.sessions.create({
  ui_mode: 'mobile_elements',
  shipping_address_collection: {
    allowed_countries: ['US', 'CA'],
  },
  // Other parameters from Create a Checkout Session.
});
```

When you set `shipping_address_collection`, the customer must provide a shipping address before they can pay. Also set `COLLECTS_SHIPPING_ADDRESS` to `true` in the [Pay button example](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#confirm-session) so that **Pay** stays disabled until the customer adds a shipping address.

Before calling `controller.configure`, add the Shipping Address Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```kotlin
configuration.shippingAddressElement(ShippingAddressElement.Configuration())
```

Get the Element from the [presenter](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) in `onCreate`. Let the customer add or edit a shipping address after the configuration succeeds.

```kotlin
val shippingAddressElement = presenter.shippingAddressElement()
```

Call `present()` when the customer taps your shipping address button:

```kotlin
import androidx.compose.material3.Button
import androidx.compose.material3.Text

Button(
    onClick = shippingAddressElement::present,
    enabled = !isUpdating,
) {
    Text(session.shippingAddress?.address?.line1 ?: "Add shipping address")
}
```

## Add the Payment Element [Client-side]

Use the Payment Element to collect a payment method in either of these styles:

- **In a sheet**: Display the selected payment method or a prompt to add one in your checkout. When the customer taps it, open a sheet to collect payment details.
- **In a view**: Display the Payment Element inline in your checkout, alongside your order summary and other Elements.

Both styles use the same Payment Element configuration and update the Session’s selected payment method.

Before calling `controller.configure`, add the Payment Element configuration as described in [Configure the controller](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout):

```kotlin
configuration.paymentElement(PaymentElement.Configuration())
```

Get the Element from the [presenter](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) in `onCreate`. Display or present it after the configuration succeeds.

```kotlin
import com.stripe.android.elements.PaymentElement

val paymentElement: PaymentElement = presenter.paymentElement()
```

### Collect a payment method in a sheet 

Display a button showing the customer’s selected payment method or a prompt to add one. When the customer taps the button, present the Payment Element in a sheet.

Read the selected payment method from the Session, and observe Session changes to keep the button current. Display its `label` and optional `sublabel` so customers can identify the payment method.

Call `present()` when the customer taps the payment method button. Read `session.paymentOption` to display the selection after the sheet closes.

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.material3.Button
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text

Button(
    onClick = paymentElement::present,
    enabled = !isUpdating,
) {
    val paymentOption = session.paymentOption
    if (paymentOption == null) {
        Text("Select payment method")
    } else {
        Column {
            Text(paymentOption.label)
            paymentOption.sublabel?.let {
                Text(
                    text = it,
                    style = MaterialTheme.typography.bodyMedium,
                )
            }
        }
    }
}
```

### Collect a payment method in a view 

Add the Payment Element to a scrollable view in your checkout. It manages payment method selection, updates the Checkout Session, and resizes as its content changes.

Render `Content()` inside a scrollable checkout. The scrolling `Column` can contain your other checkout content, as shown in the [complete checkout screen](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#complete-checkout-screen).

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.ui.Modifier

Column(Modifier.verticalScroll(rememberScrollState())) {
    paymentElement.Content()
}
```

## Optional: Hide wallets in the Payment Element [Client-side]

Apply these display settings in the [configuration step](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout), preserving any appearance settings and other options you’ve already configured.

Set the display options before calling `controller.configure`.

Google Pay and Link display in the Payment Element when available. Set a wallet’s `display` to `Never` to hide it from the Payment Element without changing its display in the Express Checkout Element:

```kotlin
val paymentElement = PaymentElement.Configuration()
    .googlePayConfiguration(
        PaymentElement.Configuration.GooglePayConfiguration()
            .display(PaymentElement.Configuration.GooglePayConfiguration.Display.Never)
    )
    .linkConfiguration(
        PaymentElement.Configuration.LinkConfiguration()
            .display(PaymentElement.Configuration.LinkConfiguration.Display.Never)
    )
configuration.paymentElement(paymentElement)
```

To hide the Link button or row only when an existing Link user isn’t detected, use `PaymentElement.Configuration.LinkConfiguration.Display.WalletButtonHidden` instead of `Never`.

## Confirm the Session [Client-side]

Add a **Pay** button to your UI. When the customer taps **Pay**, call `confirm` to confirm the Checkout Session, then handle the result. Keep it disabled while the controller is updating, no payment option is selected, or there is other incomplete data (such as shipping address).

Call `presenter.confirm()` directly from your UI. It isn’t a suspending function.

While a confirmation is in progress, `controller.isUpdating` is `true` until the SDK delivers the result to your callback. During confirmation, the SDK can run steps that take several seconds, such as fraud prevention checks or 3D Secure authentication, and some of these steps don’t display any UI. Show a progress indicator while `isUpdating` is `true` so that the customer knows the payment is processing. `isUpdating` is also `true` while `configure` runs and during other Session updates, such as applying a promotion code.

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Button
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.checkout.CheckoutSessionPreview

// Set to true if you set shipping_address_collection on the Checkout Session.
private const val COLLECTS_SHIPPING_ADDRESS = false

@OptIn(CheckoutSessionPreview::class)
@Composable
fun PayButton(
    session: CheckoutElementsController.Session,
    isUpdating: Boolean,
    errorMessage: String?,
    onPay: () -> Unit,
) {
    Column {
        errorMessage?.let { Text(it) }

        Button(
            onClick = onPay,
            enabled = !isUpdating
                && session.paymentOption != null
                && (!COLLECTS_SHIPPING_ADDRESS || session.shippingAddress != null),
        ) {
            if (isUpdating) {
                CircularProgressIndicator(Modifier.size(16.dp))
            } else {
                Text("Pay")
            }
        }
    }
}
```

The `onPay` lambda in [CheckoutActivity](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#create-presenter) clears any previous error and calls `presenter.confirm()`.

### Assemble the checkout screen 

For a checkout that uses only the Payment Element, combine the order summary, the Payment Element, and **Pay** in one scrolling `Column`. Add any other Elements that you use to the same `Column`.

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.checkout.CheckoutSessionPreview
import com.stripe.android.elements.PaymentElement

@OptIn(CheckoutSessionPreview::class)
@Composable
fun CheckoutScreen(
    session: CheckoutElementsController.Session,
    isUpdating: Boolean,
    paymentElement: PaymentElement,
    errorMessage: String?,
    onPay: () -> Unit,
) {
    Column(Modifier.verticalScroll(rememberScrollState())) {
        OrderSummary(session)

        paymentElement.Content()

        PayButton(
            session = session,
            isUpdating = isUpdating,
            errorMessage = errorMessage,
            onPay = onPay,
        )
    }
}
```

### Handle the result 

The [CheckoutViewModel](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#configure-checkout) passes `handleCheckoutResult` to `CheckoutElementsController.Builder` as the result callback. The function updates the UI state, and the Activity renders the result.

`Result.Completed` means that the customer completed checkout. Its `paymentStatus` is `Paid`, `Unpaid` if the funds aren’t available yet (for example, with a delayed payment method), or `NoPaymentRequired`. Your app doesn’t need to read the Session or call the controller again. When `uiState.isComplete` is `true`, the Activity displays `OrderConfirmationScreen`, a placeholder for your app’s own confirmation UI. [Fulfill the order](https://docs.stripe.com/payments/mobile/checkout-sessions/build-a-checkout-page.md#fulfill-order) on your server.

`Result.Canceled` fires when the customer dismisses a confirmation flow, such as a 3D Secure challenge, without completing it. The customer returns to your unchanged checkout screen, so you don’t need to restore anything.

`CheckoutElementsController.Result.Failed` provides `displayMessage`, a localized message that you can display to the customer, and `error`, a `Throwable` with diagnostic details. The error stays visible until the customer taps **Pay** again, which clears it.

## Fulfill the order [Server-side]

Follow the [mobile Checkout fulfillment guide](https://docs.stripe.com/payments/mobile/checkout-sessions/fulfillment.md) to fulfill orders on your server. Check the Session’s payment status before fulfillment and make fulfillment safe to run multiple times. For delayed payment methods, wait for payment success before fulfilling.

Verify webhook signatures to confirm that events came from Stripe. See [verify webhook signatures](https://docs.stripe.com/events/manage-webhook-endpoints.md#signature-errors).

## Test the integration

#### Cards

| Card number         | Scenario                                                                                                                                                                                                                                                                                      | How to test                                                                                           |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 4242424242424242    | The card payment succeeds and doesn’t require authentication.                                                                                                                                                                                                                                 | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 4000002500003155    | The card payment requires *authentication* (Strong Customer Authentication (SCA) is a regulatory requirement in effect as of September 14, 2019, that impacts many European online payments. It requires customers to use two-factor authentication like 3D Secure to verify their purchase). | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 4000000000009995    | The card is declined with a decline code like `insufficient_funds`.                                                                                                                                                                                                                           | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |
| 6205500000000000004 | The UnionPay card has a variable length of 13-19 digits.                                                                                                                                                                                                                                      | Fill out the credit card form using the credit card number with any expiration, CVC, and postal code. |

#### Bank redirects

| Payment method    | Scenario                                                                                                                                                                                        | How to test                                                                                                                                              |
| ----------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Bancontact, iDEAL | Your customer fails to authenticate on the redirect page for a redirect-based and immediate notification payment method.                                                                        | Choose any redirect-based payment method, fill out the required details, and confirm the payment. Then click **Fail test payment** on the redirect page. |
| Pay by Bank       | Your customer successfully pays with a redirect-based and [delayed notification](https://docs.stripe.com/payments/payment-methods.md#payment-notification) payment method.                      | Choose the payment method, fill out the required details, and confirm the payment. Then click **Complete test payment** on the redirect page.            |
| Pay by Bank       | Your customer fails to authenticate on the redirect page for a redirect-based and delayed notification payment method.                                                                          | Choose the payment method, fill out the required details, and confirm the payment. Then click **Fail test payment** on the redirect page.                |
| BLIK              | BLIK payments fail in a variety of ways—immediate failures (for example, the code is expired or invalid), delayed errors (the bank declines) or timeouts (the customer didn’t respond in time). | Use email patterns to [simulate the different failures.](https://docs.stripe.com/payments/blik/accept-a-payment.md#simulate-failures)                    |

#### Bank debits

| Payment method    | Scenario                                                                                          | How to test                                                                                                                                                                                       |
| ----------------- | ------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| SEPA Direct Debit | Your customer successfully pays with SEPA Direct Debit.                                           | Fill out the form using the account number `AT321904300235473204`. The confirmed PaymentIntent initially transitions to processing, then transitions to the succeeded status three minutes later. |
| SEPA Direct Debit | Your customer’s payment intent status transitions from `processing` to `requires_payment_method`. | Fill out the form using the account number `AT861904300235473202`.                                                                                                                                |

See [Testing](https://docs.stripe.com/testing.md) for additional information to test your integration.

## Optional: Handle user logout [Client-side]

Mobile Checkout Elements store information locally to remember whether a customer has used Link in your app. If your app supports customer accounts, clear this stored authentication state when the customer logs out.

Call `CheckoutElementsController.clearLocalCustomerData(context)` with your application context as part of your app’s logout logic.

```kotlin
import android.content.Context
import com.stripe.android.checkout.CheckoutElementsController
import com.stripe.android.checkout.CheckoutSessionPreview

@OptIn(CheckoutSessionPreview::class)
fun handleLogout(context: Context) {
    CheckoutElementsController.clearLocalCustomerData(context.applicationContext)
    // Other logout logic required by your app.
}
```

