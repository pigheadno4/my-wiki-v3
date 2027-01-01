<!-- Source URL: https://docs.stripe.com/sources/wechat-pay -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] WeChat Pay payments with Sources

Use Sources to accept payments using WeChat Pay, a popular payment method in China.

The content on this page is deprecated and is superseded by:

- [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md)
- [WeChat Pay payments](https://docs.stripe.com/payments/wechat-pay.md)

> #### Deprecated
> 
> We deprecated the Sources API and plan to remove support for local payment methods. If you currently integrate with WeChat Pay using the Sources API, you must [migrate to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md).
> 
> For information about integrating WeChat Pay with the current APIs, see [WeChat Pay payments](https://docs.stripe.com/payments/wechat-pay.md).

Stripe users can use [Sources](https://docs.stripe.com/sources.md)—a single integration path for creating payments using any supported method—to&nbsp;accept [WeChat Pay](https://pay.weixin.qq.com/index.php/public/wechatpay) payments from customers from China.

During the payment process, a [Source](https://docs.stripe.com/api.md#sources) object is created and you receive a WeChat Pay URL that is used to authorize the payment in the WeChat app by scanning a QR code. After completing this, your integration uses the source to make a charge request and complete the payment.

WeChat Pay is a [push](https://docs.stripe.com/sources.md#pull-or-push-of-funds)-based, [single-use](https://docs.stripe.com/sources.md#single-use-or-reusable) and [synchronous](https://docs.stripe.com/sources.md#synchronous-or-asynchronous-confirmation) method of payment. This means that when your customer takes action to authorize the charge there is immediate confirmation about the success or failure of a payment.

## Create a Source object

A `Source` object is either created client-side using [Stripe.js](https://docs.stripe.com/payments/elements.md) or server-side using the [Source creation endpoint](https://docs.stripe.com/api.md#create_source), with the following parameters:

| Parameter | Value |
| --- | --- |
| `type` | **wechat** |
| `amount` | A positive integer in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) representing the amount to charge the customer (for example, **1099** for a 10.99 USD payment). |
| `currency` | The currency of the payment. It must be the default currency for your country. It can be **aud**, **cad**, **eur**, **gbp**, **hkd**, **jpy**, **sgd**, or **usd**. |
| `statement_descriptor` (optional) | A custom statement descriptor for the payment. |

To create a source with [Stripe.js](https://docs.stripe.com/payments/elements.md), first include the library within your website and set your [publishable API key](https://dashboard.stripe.com/apikeys). Once included, use the following `createSource` method to create a source client-side:

```javascript
stripe.createSource({
  type: 'wechat',
  amount: 1099,
  currency: 'usd',
}).then(function(result) {
  // handle result.error or result.source
});
```

Using either method, Stripe returns a `Source` object containing the relevant details for the method of payment used. Information specific to WeChat is provided within the `wechat` subhash.

```json
{
  "id": "src_18eYalAHEMiOZZp1l9ZTjSU0",
  "object": "source",
  "amount": 1099,
  "client_secret": "src_client_secret_UfwvW2WHpZ0s3QEn9g5x7waU",
  "created": 1445277809,
  "currency": "usd",
  "flow": "none",
  "livemode": true,
  "metadata": {},
  "owner": {
    "address": null,
    "email": null,
    "name": "null",
    "phone": null,
    "verified_address": null,
    "verified_email": null,
    "verified_name": null,
    "verified_phone": null
  },
  "status": "pending",
  "type": "wechat",
  "usage": "single_use",
  "wechat": {
    "qr_code_url": "weixin://wxpay/bizpayurl?pr=RaXzhu4"
  }
}
```

### Optional: Provide a custom statement descriptor 

WeChat Pay can accept a [statement descriptor](https://support.stripe.com/questions/when-i-charge-a-customer-what-will-they-see-on-their-card-statements) before the customer is redirected to authorize the payment. By default, your Stripe account’s statement descriptor is used (you can review this in the [Dashboard](https://dashboard.stripe.com/settings/public)). You can provide a custom descriptor by specifying `statement_descriptor` when creating a source. WeChat statement descriptors support a maximum of 32 characters.

```javascript
stripe.createSource({
  type: 'wechat',
  amount: 1099,
  currency: 'usd',
  statement_descriptor: 'ORDER AT11990',
  owner: {
    name: 'Jenny Rosen',
  },
}).then(function(result) {
  // handle result.error or result.source
});
```

Providing a custom statement descriptor within a subsequent charge request has no effect.

### Error codes

Source creation for WeChat Pay payments might return any of the following errors:

| Error | Description |
| --- | --- |
| `payment_method_not_available` | The payment method is currently not available. You should invite your customer to fallback to another payment method to proceed. |
| `processing_error` | An unexpected error occurred preventing us from creating the source. The source creation should be retried. |

## Have the customer authorize the payment

When creating a source, its status is initially set to `pending` and can’t yet be used to make a charge request. Your customer must authorize a WeChat Pay payment to make the source chargeable.

To do so, you’ll need to show the customer a QR code created from the URL provided within `wechat[qr_code_url]`.

After the authorization process, if the customer has authorized the payment, the `Source` object’s status will transition to `chargeable`; it’s then ready to be used in a charge request. If your customer declines the payment, the status will transition to `failed`.

To receive notifications of status changes on `Source` objects, your integration must use *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination).

### Testing

For sources created while testing, the `wechat[qr_code_url]` can be scanned using any QR Code scanning application rather than WeChat. The URL leads to a Stripe page that displays information about the API request, and where you can either authorize or cancel the payment.

## Charge the Source

After the customer has authorized the payment, the source’s `status` transitions to `chargeable` and it can be used to make a charge request. This transition happens asynchronously.

Some customers using WeChat Pay will assume that the order process is complete after they have authorized the payment and received confirmation on WeChat Pay’s app. It’s essential that your integration rely on *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination) to determine when the source becomes chargeable to create a charge.

### Webhooks

The following webhook events are sent to notify you about changes to the source’s status:

| Event | Description |
| --- | --- |
| `source.chargeable` | A `Source` object becomes `chargeable` after a customer has authorized and verified a payment. |
| `source.failed` | A `Source` object failed to become chargeable as your customer declined to authorize the payment. |
| `source.canceled` | A `Source` object expired and can’t be used to create a charge. |

### Make a charge request using the source

When the source is chargeable, from your `source.chargeable` webhook handler, you can make a charge request using the source ID as the value for the `source` parameter to complete the payment.

```curl
curl https://api.stripe.com/v1/charges \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1099 \
  -d currency=usd \
  -d "source={{SOURCE_ID}}"
```

WeChat Pay Sources are [single-use](https://docs.stripe.com/sources.md) and can’t be used for recurring or additional payments.

## Confirm that the charge has succeeded

Since WeChat Pay is a [synchronous](https://docs.stripe.com/sources.md#synchronous-or-asynchronous-confirmation) payment method and the customer has already authorized the payment using the WeChat application, the [Charge](https://docs.stripe.com/api.md#charge_object) will immediately succeed unless there’s an unexpected error.

You receive the following webhook event when the charge succeeds:

| Event | Description |
| --- | --- |
| `charge.succeeded` | The charge succeeded and the payment is complete. |

Stripe recommends that you rely on the `charge.succeeded` webhook event to notify your customer that the payment process has been completed and their order is confirmed.

### Disputed payments

If a customer’s WeChat Pay account is used illicitly, WeChat Pay and Stripe handle the issue internally. In the context of WeChat Pay, payments are only disputed if the customer has a complaint about the provided goods or service. Should a dispute occur, a `charge.dispute.created` webhook event is sent, and Stripe deducts the amount of the dispute from your Stripe balance.

### Refunds

Payments made with WeChat Pay can only be submitted for refund within 180 days from the date of the original charge. After 180 days, it’s no longer possible to refund the charge.

### Sources expiration

A WeChat Pay source must be charged within six hours of becoming `chargeable`, or before 23:45 China Standard Time (GMT+8) due to Chinese government restrictions around settlement. If it isn’t, its status is automatically transitioned to `canceled` and your integration receives a `source.canceled` webhook event. After a chargeable source is canceled, the customer’s authorized WeChat Pay payment is refunded automatically—no money is moved into your account. For this reason, make sure the order is canceled on your end and the customer is notified when you receive the `source.canceled` event.

Additionally, `pending` sources are canceled after 1 hour if they aren’t used to authorize a payment to make sure that all sources transition out of their `pending` state to the `canceled` state if they aren’t used.

## See also

- [Other supported payment methods](https://docs.stripe.com/sources.md)
- [Sources API reference](https://docs.stripe.com/api.md#sources)
