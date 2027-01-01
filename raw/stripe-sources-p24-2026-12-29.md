<!-- Source URL: https://docs.stripe.com/sources/p24 -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] Przelewy24 payments with Sources

Use Sources to accept payments using Przelewy24, a popular payment method in Poland.

The content on this page is deprecated and is superseded by:

- [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md)
- [Przelewy24 payments](https://docs.stripe.com/payments/p24.md)

> #### Deprecated
> 
> We deprecated the Sources API and plan to remove support for local payment methods. If you currently integrate with Przelewy24 using the Sources API, you must [migrate to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md).
> 
> For information about integrating Przelewy24 with the current APIs, see [Przelewy24 payments](https://docs.stripe.com/payments/p24.md).

Before you can use Przelewy24, you must activate it in the [Dashboard](https://dashboard.stripe.com/account/payments/settings).

Stripe users in Europe and the United States can accept [Przelewy24](https://www.przelewy24.pl) payments from customers in Poland using [Sources](https://docs.stripe.com/sources.md).

During the payment process, a [Source](https://docs.stripe.com/api.md#sources) object is created and your customer is redirected to their bank’s website or mobile application to authorize the payment. After completing this, your integration uses the source to make a charge request and complete the payment.

Przelewy24 is a [push](https://docs.stripe.com/sources.md#pull-or-push-of-funds)-based, [single-use](https://docs.stripe.com/sources.md#single-use-or-reusable) and [synchronous](https://docs.stripe.com/sources.md#synchronous-or-asynchronous-confirmation) method of payment. This means your customer takes action to send the amount to you through a [redirect](https://docs.stripe.com/sources.md#flow-for-customer-action) and there is immediate confirmation about the success or failure of a payment.

## Create a Source object

A `Source` object is either created client-side using [Stripe.js](https://docs.stripe.com/payments/elements.md) or server-side using the [Source creation endpoint](https://docs.stripe.com/api.md#create_source), with the following parameters:

| Parameter | Value |
| --- | --- |
| `type` | **p24** |
| `amount` | A positive integer in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) representing the amount to charge the customer (for example, **1099** for a 10.99 EUR payment). |
| `currency` | **eur** or **pln** (Przelewy24 payments must be in either Euros or Polish Zloty). |
| `owner[name]` (optional) | The name of the account holder. |
| `owner[email]` | The email address of the account holder. |
| `redirect[return_url]` | The URL the customer should be redirected to after the authorization process. |
| `statement_descriptor` (optional) | A custom statement descriptor for the payment. |

To create a source with [Stripe.js](https://docs.stripe.com/payments/elements.md), first include the library within your website and set your [publishable API key](https://dashboard.stripe.com/apikeys). Once included, use the following `createSource` method to create a source client-side:

```javascript
stripe.createSource({
  type: 'p24',
  amount: 1099,
  currency: 'eur',
  owner: {
    name: 'Jenny Rosen',
    email: 'jenny.rosen@example.com',
  },
  redirect: {
    return_url: 'https://shop.example.com/crtA6B28E1',
  },
}).then(function(result) {
  // handle result.error or result.source
});
```

Using either method, Stripe returns a `Source` object containing the relevant details for the method of payment used. Information specific to Przelewy24 is provided within the `p24` subhash.

```json
{
  "id": "src_16xhynE8WzK49JbAs9M21jaR",
  "object": "source",
  "amount": 1099,
  "client_secret": "src_client_secret_UfwvW2WHpZ0s3QEn9g5x7waU",
  "created": 1445277809,
  "currency": "eur",
  "flow": "redirect",
  "livemode": true,
  "owner": {
    "address": null,
    "email": "jenny.rosen@example.com",
    "name": "Jenny Rosen",
    "phone": null,
    "verified_address": null,
    "verified_email": "jenny.rosen@example.com",
    "verified_name": "Jenny Rosen",
    "verified_phone": null
  },
  "redirect": {
    "return_url": "https://shop.example.com/crtA6B28E1",
    "status": "pending",
    "url": "https://hooks.stripe.com/redirect/src_16xhynE8WzK49JbAs9M21jaR?client_secret=src_client_secret_UfwvW2WHpZ0s3QEn9g5x7waU"
  },
  "statement_descriptor": null,
  "status": "pending",
  "type": "p24",
  "usage": "single_use",
  "p24": {
    "reference": "P24-000-111-222"
  }
}
```

### Source creation in mobile applications

If you’re building an iOS or Android app, you can implement sources using our mobile SDKs.

### Statement descriptors with Przelewy24 

Przelewy24 lets you provide a custom [statement descriptor](https://docs.stripe.com/get-started/account/set-up.md#public-business-information) before the customer is redirected to authenticate the payment. It can be specified by providing `statement_descriptor` when creating a source.

Additionally, when the customer approves the payment, a unique reference will be stored on the Source under `p24[reference]`. You can share this reference with your customer to help locate payments.

Providing a custom statement descriptor within a subsequent charge request has no effect.

### Error codes

Source creation for Przelewy24 payments might return any of the following errors:

| Error | Description |
| --- | --- |
| `payment_method_not_available` | The payment method is currently not available. You should invite your customer to fallback to another payment method to proceed. |
| `processing_error` | An unexpected error occurred preventing us from creating the source. The source creation should be retried. |
| `invalid_owner_email` | The owner email address is invalid. It must be a valid email address. |
| `invalid_currency` | The currency isn’t supported for Przelewy24. It must either be `'eur'` or `'pln'`. |

## Have the customer authorize the payment

When creating a source, its status is initially set to `pending` and can’t yet be used to make a charge request. Your customer must authorize a Przelewy24 payment to make the source chargeable. To allow your customer to authorize the payment, redirect them to the URL provided within the`redirect[url]` attribute of the `Source` object.

After the authorization process, your customer is redirected back to the URL provided as a value of `redirect[return_url]`. This happens regardless of whether authorization was successful or not. If the customer has authorized the payment, the `Source` object’s status is updated to `chargeable` and it’s ready to use in a charge request. If your customer declines the payment, the status transitions to `failed`.

Stripe populates the `redirect[return_url]` with the following GET parameters when returning your customer to your website:

- `source`: a string representing the original ID of the `Source` object
- `livemode`: indicates if this is a live payment, either `true` or `false`
- `client_secret`: used to *confirm* (Confirming an intent indicates that the customer intends to use the current or provided payment method. Upon confirmation, the intent attempts to initiate the portions of the flow that have real-world side effects) that the returning customer is the same one who triggered the creation of the source (source IDs aren’t considered secret)

You can include any other GET parameters you might need when specifying `redirect[return_url]`. Don’t use the above as parameter names yourself as these would be overridden with the values we populate.

### Mobile applications

To integrate Przelewy24 within a mobile application, provide your application URI scheme as the `redirect[return_url]` value. By doing so, your customers are returned to your app after completing authorization.

If you’re integrating without using our mobile SDKs, the redirect URL must be opened using the device’s native browser. The use of in-app web views and containers can prevent your customer from completing authentication—resulting in a lower conversion rate.

### Testing the redirect process

When creating a `Source` object using your test API keys, you can follow the URL returned in the `redirect[url]` field. This leads to a Stripe page that displays information about the API request, and where you can either authorize or cancel the payment. Authorizing the payment redirects you to the URL specified in `redirect[return_url]`.

Alternatively, to accelerate testing, use the following value for `owner[email]`, where `xxx_` is any prefix of your choice (these patterns are significant only in testmode):

| Email Address | Effect |
| --- | --- |
| `xxx_chargeable@example.com` | The source will be created as `pending`, but automatically transition to `chargeable` within seconds of its creation. |

## Charge the Source

Your integration must use [webhooks](https://docs.stripe.com/webhooks.md) in order for you to receive notifications of status changes on `Source` and `Charge` objects.

After the customer has authenticated the payment, the source’s `status` transitions to `chargeable` and it can be used to make a charge request. This transition happens asynchronously and might occur after the customer was redirected back to your website.

Some customers using Przelewy24 assume that the order process is complete after they have authenticated the payment and received confirmation from their bank. This results in customers who close their browser instead of following the redirect and returning to your app or website.

For these reasons it’s essential that your integration rely on *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination) to determine when the source becomes chargeable to create a charge.

### Webhooks

The following webhook events are sent to notify you about changes to the source’s status:

| Event | Description |
| --- | --- |
| `source.chargeable` | A `Source` object becomes `chargeable` after a customer has authenticated and verified a payment. |
| `source.failed` | A `Source` object failed to become chargeable as your customer declined to authenticate the payment. |
| `source.canceled` | A `Source` object expired and can’t be used to create a charge. |

### Make a charge request using the source

When the source is chargeable, from your `source.chargeable` webhook handler, you can make a charge request using the source ID as the value for the `source` parameter to complete the payment.

```curl
curl https://api.stripe.com/v1/charges \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1099 \
  -d currency=eur \
  -d "source={{SOURCE_ID}}"
```

Przelewy24 Sources are [single-use](https://docs.stripe.com/sources.md#single-use-or-reusable) and can’t be used for recurring or additional payments.

## Confirm that the charge has succeeded

Since Przelewy24 is a [synchronous](https://docs.stripe.com/sources.md#synchronous-or-asynchronous-confirmation) payment method and the customer has already authenticated the payment as part of the redirect, unless there is an unexpected error, the [Charge](https://docs.stripe.com/api.md#charge_object) will immediately succeed.

| Event | Description |
| --- | --- |
| `charge.succeeded` | The charge succeeded and the payment is complete. |

We recommend that you rely on the `charge.succeeded` webhook event to notify your customer that the payment process has been completed and their order is confirmed.

### Disputed payments

The risk of fraud or unrecognized payments is extremely low with Przelewy24 as the customer must authenticate the payment with their bank. As such, there is no dispute process that can result in a chargeback and funds withdrawn from your Stripe account.

### Refunds

Payments made with Przelewy24 can only be submitted for refund within 180 days from the date of the original charge. After 180 days, it’s no longer possible to refund the charge.

### Sources expiration

A `chargeable` Przelewy24 source must be charged within six hours of becoming `chargeable`. If it isn’t, its status is automatically transitioned to `canceled` and your integration receives a `source.canceled` webhook event. After a chargeable source is canceled, the customer’s authenticated Przelewy24 payment is refunded automatically—no money is moved into your account. For this reason, make sure the order is canceled on your end and the customer is notified when you receive the `source.canceled` event.

Additionally, `pending` sources are canceled after 1 hour if they aren’t used to authenticate a payment to make sure that all sources transition out of their `pending` state to the `canceled` state if they aren’t used.

## See also

- [Other supported payment methods](https://docs.stripe.com/sources.md)
- [Sources API reference](https://docs.stripe.com/api.md#sources)
