<!-- Source URL: https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate a card payments integration from the legacy Cards or Sources APIs

Learn how to migrate from using the Charges, Tokens, and Cards or Sources APIs to using the Payment Methods and Payment Intents APIs.

Use this guide to migrate your integration from creating and using the Cards or Sources APIs to the Payment Methods and Payment Intents APIs. For an overview of the main differences, see [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md).

> #### Checkout Sessions API
> 
> Depending on your integration, you might be able to use the Checkout Sessions API, which requires less code than working directly with the Payment Intents API. [Compare Checkout Sessions and Payment Intents](https://docs.stripe.com/payments/checkout-sessions-and-payment-intents-comparison.md). If you migrate to the Payment Intents API, you can [migrate to Checkout Sessions later](https://docs.stripe.com/payments/payment-element/migration-ewcs.md).

## What’s changing

Stripe is ending support for creating `Card` or `Source` objects, including with the Tokens API, and for using them to make payments. If your card payments integration uses them, you must migrate to use the following APIs instead:

- Payment Methods for creating and managing card payment instruments
- Payment Intents for creating and confirming payments
- Setup Intents for saving cards without an immediate charge

### Common actions

The following table describes how some common actions differ between the legacy and current APIs:

| Action | Legacy APIs | Payment Methods/Payment Intents |
| --- | --- | --- |
| Create a card | - `POST /v1/tokens` with `card` - `POST /v1/sources` with `type: "card"` and `usage` set to `single_use` or `reusable` | - `POST /v1/payment_methods` with `type: "card"` - `POST /v1/payment_intents` with `setup_future_usage` (also creates a payment) - `POST /v1/setup_intents` (doesn’t create a payment) |
| Create a one-off or recurring payment with an existing card | `POST /v1/charges` with `source` | `POST /v1/payment_intents` with `payment_method` |
| Attach a card to a customer | `POST /v1/customers/{id}/sources` | - `POST /v1/payment_intents` with `setup_future_usage` (also creates a payment) - `POST /v1/setup_intents` (doesn’t create a payment) |
| Use 3D Secure | Not natively supported | Built into `PaymentIntents` and `SetupIntents` |
| Access a customer’s default payment method | `default_source` property of `Customer` | N/A (default payment methods only apply to invoices and subscriptions) |

### Migration process

The migration process includes the following steps:

1. Update your integration to create `PaymentIntents` instead of `Charges`.
2. Update your integration to create `PaymentMethods` instead of `Cards`.
3. Use the migration tool to migrate your existing `Cards` to `PaymentMethods`.  (Private preview)
4. Update your code to reference the corresponding `PaymentMethod` objects instead of the original `Card` objects.

> #### Workbench migration guide
> 
> The migration steps in Workbench might differ slightly from those in this guide, depending on your integration. Both guides follow the same process.

## Update your integration to use Payment Intents

First, update your integration to use the new card payment process with `Cards` and `Sources`.

> #### Passing the Card or Source ID in the payment_method parameter
> 
> If your integration creates `PaymentIntents` or `SetupIntents` by passing the `Card` or `Source` ID in the `payment_method` parameter, you must still perform this update. You can no longer pass a `Card` or `Source` ID in `payment_method`.

### Create a payment using a new card

When you create a `PaymentIntent`, setting `confirm` to true attempts to create and confirm the `PaymentIntent` in a single request. If you don’t set it to true, then you need to confirm the `PaymentIntent` in a subsequent request.

Stripe recommends using [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md) instead of directly collecting customer payment methods. Configure the payment method types you want to support in the Dashboard. Stripe then uses factors such as currency, region, and likelihood of conversion to decide which payment methods to show each customer.

To create a `PaymentIntent` using dynamic payment methods, set `automatic_payment_methods` to true. Stripe automatically shows valid payment methods to your customer, so your integration doesn’t need to explicitly interact with the payment method.

The examples on this page don’t include the complete payment flow, such as using the Payment Element to collect customer data. For more information, see the documentation for [your desired flow](https://docs.stripe.com/payments/checkout.md).

Payment methods that require the customer to authenticate on another site require you to set the `return_url` parameter on the `PaymentIntent`. It tells Stripe where to return the customer after they authenticate on the external site. If you set `confirm` to true to create and confirm the `PaymentIntent` in one request, set `return_url` when you create it. Otherwise, set `return_url` when you confirm the `PaymentIntent`.

Alternatively, you can set `automatic_payment_methods.allow_redirects` to `never` to exclude all payment methods that require external authentication. In that case, you don’t need to specify a `return_url`.

The following example shows how to create a one-off payment:

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "automatic_payment_methods[allow_redirects]=never" \
  -d "automatic_payment_methods[enabled]=true" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=false
```

If you want to save the payment method, set [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) to `off_session` or `on_session`. For information about working with saved `PaymentMethods`, see [Create and use PaymentMethods](https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources.md#update-to-paymentmethods).

### Create a payment using an existing Card or Source object 

To charge a specific `Card` or `Source`, create a `PaymentIntent` as described above, and pass the `Card` or `Source` ID in the undocumented `source` parameter.

#### Card

Pass the `Card` ID in the undocumented `source` parameter. If the `Card` is attached to a `Customer`, you must also pass the `Customer` ID in the `customer` parameter:

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "source={{CARD_ID}}" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://www.example.com/payment_return"
```

#### Source

Pass the `Source` ID in the undocumented `source` parameter. If the `Source` is attached to a `Customer`, you must also pass the `Customer` ID in the `customer` parameter.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "source={{SOURCE_ID}}" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://www.example.com/payment_return"
```

A `PaymentIntent` doesn’t automatically use the customer’s default source. Pass the `Card` or `Source` ID in the `source` parameter, even if it’s the default.  If you need the default source ID, retrieve the `Customer`.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}} \
  -u "<<YOUR_SECRET_KEY>>:"
```

The response includes the `Card` or `Source` ID in the `default_source` property.

```json
{
  "id": "{{CUSTOMER_ID}}",
  "object": "customer",
  "address": null,
  "balance": 0,
  "created": 1680893993,
  "currency": null,
  "default_source": "{{SOURCE_ID}}",
  "delinquent": false,
  "description": null,
...
}
```

### Create a one-time payment without saving the card

If your existing integration creates a `Token` or `Source`, then uses it to create a `Charge` without saving the card, you only need to work with a `PaymentIntent` now.

Configure the payment method types that you want to support in your Dashboard. Then, when you create a `PaymentIntent`, set `automatic_payment_methods.enabled` to true. Stripe automatically presents valid payment method options to your customer using [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md). Your integration doesn’t need to explicitly interact with the payment method.

Payment methods that require the customer to authenticate on another site require you to set the `return_url` parameter on the `PaymentIntent`. It tells Stripe where to return the customer after they authenticate the payment method on the external site. Alternatively, you can set `automatic_payment_methods.allow_redirects` to `never` to exclude all payment methods that require external authentication.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "automatic_payment_methods[allow_redirects]=never" \
  -d "automatic_payment_methods[enabled]=true" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true
```

To control which payment methods are available for a specific payment, [you can specify them](https://docs.stripe.com/payments/payment-methods/integration-options.md#listing-payment-methods-manually).

### Create and authorize a payment, then capture it later (Optional)

If you separate authorization and capture by setting `capture=false` when creating a `Charge`, then capturing the `Charge` later, the process for a `PaymentIntent` is similar. When you create or confirm the `PaymentIntent`, set [capture_method](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-capture_method) to `manual`:

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "source={{SOURCE_ID}}" \
  -d amount=2000 \
  -d capture_method=manual \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://www.example.com/payment_return"
```

When you’re ready to capture an amount, [capture the PaymentIntent](https://docs.stripe.com/api/payment_intents/capture.md):

```curl
curl -X POST https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/capture \
  -u "<<YOUR_SECRET_KEY>>:"
```

When migrating from `Charge` to `PaymentIntent`, use [amount_to_capture](https://docs.stripe.com/api/payment_intents/capture.md#capture_payment_intent-amount_to_capture) instead of [amount](https://docs.stripe.com/api/charges/capture.md#capture_charge-amount) to specify how much to capture. `PaymentIntent` capture also supports [amount_details](https://docs.stripe.com/api/payment_intents/capture.md#capture_payment_intent-amount_details). For the full list of parameters, see [Capture a PaymentIntent](https://docs.stripe.com/api/payment_intents/capture.md).

For more information about separating authorization and capture, see [Place a hold on a payment method](https://docs.stripe.com/payments/place-a-hold-on-a-payment-method.md).

### Handle 3D Secure authentication

When a payment requires *3D Secure authentication* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments), the Charges API fails the payment. With the Payment Intents API, the `PaymentIntent` status transitions to `requires_action`. For more information about managing 3D Secure with the Payment Intents API, see [Authenticate with 3D Secure](https://docs.stripe.com/payments/3d-secure/authentication-flow.md).

If your integration doesn’t interact directly with cardholders, such as for off-session payments or background billing, a payment that requires cardholder authentication remains in `requires_action`. To handle such payments, configure a webhook to listen for [payment_intent.requires_action](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.requires_action) events.

Alternatively, you can configure `PaymentIntents` to return an error instead of changing to `requires_action` by setting [error_on_requires_action](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-error_on_requires_action) to true when creating or confirming them. However, you can’t use `error_on_requires_action` with dynamic payment methods. Providing `payment_method` doesn’t disable dynamic payment methods. To disable it, specify `allowed_payment_method_types`, as in the following example.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "allowed_payment_method_types[]=card" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true \
  -d error_on_requires_action=true \
  --data-urlencode "return_url=https://www.example.com/payment_return"
```

### Handle PaymentIntent events

With the Payment Intents API, Stripe creates the underlying `Charge` object when it confirms and processes the payment, not when you create the `PaymentIntent`. You can continue listening for `Charge` events, but Stripe recommends listening for `PaymentIntent` and `Refund` events when available. For most actions, your integration works with the `PaymentIntent` instead of the underlying `Charge`.

The following common `PaymentIntent` events don’t have direct `Charge` equivalents:

- `payment_intent.amount_capturable_updated`: The payment was authorized, but the uncaptured amount has changed.
- `payment_intent.canceled`: The `PaymentIntent` is canceled.
- `payment_intent.partially_funded`: The funds applied to a customer balance `PaymentIntent` and `amount_remaining` changed.
- `payment_intent.processing`: Payment processing has started.
- `payment_intent.requires_action`: 3D Secure authentication is needed.
- `payment_intent.requires_capture`: The authorized amount must still be captured.

The following table shows the `PaymentIntent` and `Refund` events that replace each `Charge` event:

| Charge event | New event |
| --- | --- |
| `charge.captured` | No change (`payment_intent.amount_capturable_updated` triggers on authorization, not capture) |
| `charge.dispute.*` | No change |
| `charge.expired` | No change |
| `charge.failed` | `payment_intent.payment_failed` |
| `charge.pending` | `payment_intent.processing` (`payment_intent.created` occurs before the payment attempt) |
| `charge.reauthorization_failed` | No change |
| `charge.reauthorization_succeeded` | `payment_intent.amount_capturable_updated, payment_intent.requires_capture` |
| `charge.refund.updated` | `refund.failed, refund.updated` |
| `charge.refunded` | `refund.created` |
| `charge.succeeded` (automatic capture) | `payment_intent.succeeded` (for manual capture, use `payment_intent.amount_capturable_updated`) |
| `charge.succeeded` (manual capture; occurs at authorization) | `payment_intent.amount_capturable_updated` |

## Create and use PaymentMethods

Update your payment integration to create `PaymentMethods` instead of [card Tokens](https://docs.stripe.com/api/tokens/create_card.md) or [Sources](https://docs.stripe.com/api/sources/create.md). While you can create `PaymentMethods` directly, Stripe recommends using a process that automatically collects payment data, such as [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md).

Confirming a `PaymentIntent` (with `setup_future_usage`) or `SetupIntent` automatically attaches the specified `PaymentMethod` and `Customer`. You don’t have to explicitly attach them. If you want to save a `PaymentMethod`, you must specify a `Customer`.

### Create a payment using a new card and save the card

To save a `PaymentMethod` for future use, you need to have a `Customer` to attach it to. When you create the `PaymentIntent`, specify the ID of the associated `Customer` and set [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) to `on_session` or `off_session`:

- `on_session`: Future payments can only use the card when the customer is present in the checkout flow.
- `off_session`: Future payments can use the card regardless of whether the customer is present in the checkout flow. Use `off_session` to set up recurring payments, such as for a subscription.

Confirming the `PaymentIntent` attaches the `PaymentMethod` to the `Customer`. Don’t call the Payment Methods API directly.

With the legacy APIs, you can add a card by passing a `Token`, `Source`, or card data when creating or updating a `Customer`. You can’t do that with `PaymentMethods`. Also, don’t use the Sources API to attach or detach a `PaymentMethod`. To attach a `PaymentMethod` to a `Customer` without creating a payment, use a `SetupIntent` as described in the following section.

Stripe recommends using [dynamic payment methods](https://docs.stripe.com/payments/payment-methods/dynamic-payment-methods.md) when collecting a new payment method. To save it for future use, specify a `Customer` and set `setup_future_usage` when you create the `PaymentIntent`. Stripe creates a `PaymentMethod` from the customer’s selection and attaches it to the `Customer` after confirmation. Your integration never explicitly handles the payment method. For example:

1. Create the `Customer` if they don’t already exist:
   ```curl
   curl https://api.stripe.com/v1/customers \
     -u "<<YOUR_SECRET_KEY>>:" \
     --data-urlencode "email=jennyrosen@example.com" \
     -d "name=Jenny Rosen"
   ```
2. Create the `PaymentIntent` and let Stripe manage the payment method:
   ```curl
   curl https://api.stripe.com/v1/payment_intents \
     -u "<<YOUR_SECRET_KEY>>:" \
     -d amount=2000 \
     -d "automatic_payment_methods[allow_redirects]=never" \
     -d "automatic_payment_methods[enabled]=true" \
     -d currency=usd \
     -d "customer={{CUSTOMER_ID}}" \
     -d confirm=false \
     -d setup_future_usage=off_session
   ```
3. Use a method such as [Stripe Elements](https://docs.stripe.com/payments/advanced.md) to collect the customer and payment information.
4. Because we set `confirm` to false, we need to explicitly confirm the `PaymentIntent` to initiate the payment and attach the new `PaymentMethod` to the `Customer`:
   ```curl
   curl -X POST https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/confirm \
     -u "<<YOUR_SECRET_KEY>>:"
   ```

### Save or validate a new card without creating a payment

To collect or validate a customer’s payment credentials without charging them immediately, [create a SetupIntent](https://docs.stripe.com/payments/setup-intents.md) instead of a `PaymentIntent`. As with the Payment Intents API, Stripe recommends using dynamic payment methods instead of handling card data directly or specifying allowed payment methods for each payment. For example:

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "automatic_payment_methods[allow_redirects]=never" \
  -d "automatic_payment_methods[enabled]=true" \
  -d confirm=false
```

As with a `PaymentIntent`, confirming the `SetupIntent` attaches the created `PaymentMethod` to the specified `Customer`.

```curl
curl -X POST https://api.stripe.com/v1/setup_intents/{{SETUP_INTENT_ID}}/confirm \
  -u "<<YOUR_SECRET_KEY>>:"
```

> #### 3D Secure authentication with SetupIntents
> 
> Unlike `PaymentIntents`, `SetupIntents` don’t include an `error_on_requires_action` property that causes *3D Secure authentication* (3D Secure (3DS) provides an additional layer of authentication for credit card transactions that protects businesses from liability for fraudulent card payments) to return an error instead of changing the `status` to `requires_action`. Your integration needs to handle the `requires_action` status, even if it cancels the `SetupIntent`.

### Create a payment using a saved card

To let customers choose from their saved payment methods, see the instructions in [Payments for existing customers](https://docs.stripe.com/payments/existing-customers.md?platform=web&ui=elements).

To use a specific saved payment method, pass both the `PaymentMethod` ID and `Customer` ID when you create the `PaymentIntent`:

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://www.example.com/payment_return"
```

If the payment method is set as the `Customer`’s [invoice_settings.default_payment_method](https://docs.stripe.com/api/customers/object.md#customer_object-invoice_settings-default_payment_method), you still need to include it in the `payment_method` parameter. The `PaymentIntent` doesn’t automatically use the default invoice payment method.

To list the `PaymentMethods` attached to a `Customer`, you need to use the following Payment Methods API endpoint. The `Customer` object’s `sources` property doesn’t contain the attached `PaymentMethods`.

```curl
curl -G https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/payment_methods \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d type=card
```

To use a saved `Card` or `Source` that hasn’t migrated to a `PaymentMethod`, pass its ID in the undocumented [source parameter](https://docs.stripe.com/payments/payment-methods/migrate-from-legacy-cards-sources.md#payment-existing-card-source), not in `payment_method`. If the `Card` or `Source` is already attached to a `Customer`, also pass that customer’s ID. If it isn’t attached, pass the ID of the `Customer` you want to attach it to and set [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) so Stripe attaches it automatically.

### Handle PaymentMethod and SetupIntent events

You can listen for `PaymentMethod` and `SetupIntent` events such as the following:

- `payment_method.attached`: The `PaymentMethod` is successfully attached to the `Customer`.
- `payment_method.detached`: The `PaymentMethod` is successfully detached from the `Customer`.
- `payment_method.automatically_updated`: The card network automatically updated the payment method details; this can be due to card expiration.
- `payment_method.contact_owner`: The update suggests contacting the cardholder for updated credentials.
- `setup_intent.succeeded`: The `SetupIntent` successfully created and attached the `PaymentMethod`.
- `setup_intent.setup_failed`: The `SetupIntent` failed to create and attach the `PaymentMethod`.
- `setup_intent.requires_action`: The `SetupIntent` requires 3D Secure authentication to create the `PaymentMethod`.

### Detach a card from a customer

To detach a `PaymentMethod` from a `Customer`, you don’t DELETE the `PaymentMethod` like you would with a `Source`. Instead, POST a detach request to the Payment Methods API:

```curl
curl -X POST https://api.stripe.com/v1/payment_methods/{{PAYMENT_METHOD_ID}}/detach \
  -u "<<YOUR_SECRET_KEY>>:"
```

Although you don’t delete the `PaymentMethod`, detaching it is permanent and irreversible. You can’t use a detached `PaymentMethod` for payments or attach it to any `Customer`.

### Use PaymentMethods with Subscriptions and Invoices

When you create or update a `Subscription` or `Invoice`, set `default_payment_method` instead of `default_source`. The `PaymentMethod` must be attached to the `Customer`. If you set both parameters, `default_payment_method` takes precedence.

To set a customer’s default payment method for subscriptions and invoices, attach the `PaymentMethod` to the `Customer`, then set their [invoice_settings.default_payment_method](https://docs.stripe.com/api/customers/update.md#update_customer-invoice_settings-default_payment_method) to the `PaymentMethod` ID.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "invoice_settings[default_payment_method]={{PAYMENT_METHOD_ID}}"
```

The object hierarchy overrides `PaymentMethod` precedence. When migrated objects that have both a default `Source` and a default `PaymentMethod` are involved, Stripe uses the following order of precedence:

1. `payment_method` on the `Invoice`
2. `default_payment_method` on the `Invoice`
3. `default_source` on the `Invoice`
4. `default_payment_method` on the `Subscription`
5. `default_source` on the `Subscription`
6. `invoice_settings.default_payment_method` on the `Customer`
7. `default_source` on the `Customer`

To set the [default_payment_method](https://docs.stripe.com/api/subscriptions/create.md#create_subscription-default_payment_method) on a `Subscription`:

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "default_payment_method={{PAYMENT_METHOD_ID}}" \
  -d "items[0][price]={{PRICE_ID}}"
```

To set the [default_payment_method](https://docs.stripe.com/api/invoices/create.md#create-default_payment_method) on an `Invoice`:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "default_payment_method={{PAYMENT_METHOD_ID}}"
```

You can also specify a `PaymentMethod` when paying an `Invoice`:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/pay \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "payment_method={{PAYMENT_METHOD_ID}}"
```

### Share payment methods with connected accounts (Connect platforms)

If your *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) platform shares `Sources` or `Cards` with connected accounts for direct charges, update your integration to instead [clone payment methods](https://docs.stripe.com/connect/direct-charges-multiple-accounts.md?accounts-namespace=v1) to connected accounts.

The main difference is that instead of creating a `Token` directly on the connected account, you call the Payment Methods API using your platform key and specifying the connected account’s ID in the `Stripe-Account` header:

```curl
curl https://api.stripe.com/v1/payment_methods \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d "customer={{PLATFORM_CUSTOMER_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}"
```

Doing so creates a clone of the `PaymentMethod` on the connected account, but not a clone of the `Customer`. The cloned `PaymentMethod` data matches the platform `PaymentMethod` data (other than its ID), but the objects aren’t connected in any way. Changes to either of them don’t affect the other.

To save and reuse the `PaymentMethod` on the connected account, create a `Customer` directly on the connected account and use a `PaymentIntent` or `SetupIntent` to attach them. The `Customer` object on the connected account has no connection to the `Customer` object on the platform, even if they contain the same information.

## Block new Sources and Cards

Confirm that you’ve stopped creating `Sources` and `Cards`. Then, use [the Workbench migration tool](https://dashboard.stripe.com/workbench/health/migrations) to block creation of new `Card` and `Source` objects. Monitor your integration for errors, and update any code that still attempts to create them.

## Prepare to convert saved Cards and Sources (Private preview)

The migration tool isn’t yet generally available, but you can follow the other steps so your integration no longer creates legacy `Cards`, `Sources`, or `Charge`-only payments. Stripe will notify you when the migration tool becomes available.

## Update remaining legacy object references

When the object migration is complete, review your code for any references to `Source`-specific or `Card`-specific properties, and update them to instead reference the `PaymentMethod` equivalents. This includes changing any references to `default_source` on `Customers`, `Subscriptions`, or `Invoices` to instead reference `default_payment_method` (or `invoice_settings.default_payment_method`). Also make sure that your integration doesn’t set the `default_source` on any new `Customer`, `Subscription`, or `Invoice`.

For any references to specific `Card` or `Source` objects, you can use the `metadata.migrated_to` property to identify the corresponding `PaymentMethod` object.

## API parameter map

The following tables show how methods and properties used in an existing legacy Cards or Sources API integration correspond to methods and properties of an integration that uses the Payment Intents, Setup Intents, and Payment Methods APIs.

### Create-side parameters

| Method | Legacy APIs | PaymentMethods |
| --- | --- | --- |
| - PaymentIntent create or confirm - SetupIntent create or confirm | - `source: "card_xxx"` - `source: "src_xxx"` - `payment_method: "card_xxx"` - `payment_method: "src_xxx"` | `payment_method: "pm_xxx"` |
| Charge create | - `source: "tok_xxx"` - `source: "card_xxx"` - `source: "src_xxx"` | Use `PaymentIntent` instead |
| Customer create | - `source: "tok_xxx"` - `source: "src_xxx"` | `payment_method: "pm_xxx"` |
| Customer update | - `source: "tok_xxx"` - `source: "src_xxx"` | Create `PaymentMethod` and attach separately |
| Customer update | - `default_source: "tok_xxx"` - `default_source: "card_xxx"` - `default_source: "src_xxx"` | `invoice_settings.default_payment_method: "pm_xxx"` (only for subscription and invoice payments) |
| PaymentMethod/Customer attach | `POST /v1/customers/{id}/sources` | - `POST /v1/payment_intents` with `setup_future_usage` (also creates a payment) - `POST /v1/setup_intents` (doesn’t create a payment) |
| PaymentMethod/Customer detach | `DELETE /v1/customers/{id}/sources/{id}` | `POST /v1/payment_methods/{id}/detach` |
| Subscription create or update | - `default_source: "tok_xxx"` - `default_source: "card_xxx"` - `default_source: "src_xxx"` | `default_payment_method: "pm_xxx"` |
| Invoice update | - `default_source: "tok_xxx"` - `default_source: "card_xxx"` - `default_source: "src_xxx"` | `default_payment_method: "pm_xxx"` |
| Invoice pay | - `default_source: "tok_xxx"` - `default_source: "card_xxx"` - `default_source: "src_xxx"` | `payment_method: "pm_xxx"` |

### Read-side parameters

| Object | Legacy APIs | PaymentMethods |
| --- | --- | --- |
| Retrieve customer default card | `default_source` | `invoice_settings.default_payment_method` (used only for subscription and invoice payments) |
| Retrieve subscription default card | `default_source` | `default_payment_method` |
| Retrieve invoice default card | `default_source` | `default_payment_method` |
| List customer cards | - `GET /v1/customers/{id}/sources` - `GET /v1/customers/{id}/cards` | `GET /v1/customers/{id}/payment_methods?type=card` |
| Retrieve card | `GET /v1/customers/{id}/sources/:card_xxx` | `GET /v1/payment_methods/{id}` |
