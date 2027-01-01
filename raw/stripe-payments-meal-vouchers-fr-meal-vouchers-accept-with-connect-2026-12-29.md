<!-- Source URL: https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept titres-restaurant payments with Connect

Learn how to accept French meal vouchers payments with your Connect platform.

> #### Want to accept France titres-restaurant payments?
> 
> France titres-restaurant is in private preview. Enter your email address to [join the waitlist](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect.md#fr_meal_voucher_preview). Stripe will contact you when we can onboard additional users.

### Want to accept France titres-restaurant payments?

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect" \
  -d '{"email": "EMAIL", "preview": "fr_meal_voucher_preview"}'
```

French meal vouchers payments work with *Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients). However, [destination charges](https://docs.stripe.com/connect/destination-charges.md) and [separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md) aren’t supported because funds settle outside Stripe, so there’s no balance to transfer to connected accounts. See [settlement](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers.md#settlement) for details.

## Supported charge types 

French meal vouchers payments support the following charge types:

| Charge type | French meal vouchers payments support |  |
| --- | --- | --- |
| Platform charges | ✓ Supported | Recommended if you’re using destination or separate charges and transfers for your other card payments. |
| [Direct charges](https://docs.stripe.com/connect/direct-charges.md) | ✓ Supported | Recommended if you’re using direct charges for your other card payments. |
| [Destination charges](https://docs.stripe.com/connect/destination-charges.md) | ❌ Unsupported | Not supported |
| [Separate charges and transfers](https://docs.stripe.com/connect/separate-charges-and-transfers.md) | ❌ Unsupported | Not supported |

> This feature requires preview [Stripe version](https://docs.stripe.com/sdks/set-version.md) `2026-05-27.preview` or later. See [Update the Stripe SDK](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/set-up-restaurant-api.md#update-sdk) for setup instructions.

## Before you begin

[Set up your restaurant](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/set-up-restaurant-api.md#connect) for French meal vouchers acceptance using the Payment Locations API. Create the payment location and request the capability on behalf of the [merchant of record](https://docs.stripe.com/connect/merchant-of-record.md).

## Integration

#### Your integration path - Integrate direct charges

Follow [Accept titres-restaurant payments](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-a-payment.md) and use the Stripe-Account header in your API request.

Learn more about [making API calls for connected accounts](https://docs.stripe.com/connect/authentication.md).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=1211 \
  -d currency=eur \
  -d "payment_details[location]=loc_xxx" \
  -d "payment_details[benefit][fr_meal_voucher][enabled]=if_payment_method_is_eligible"
```

#### Your integration path - Integrate platform charges

With this integration:

- If the customer pays with a French meal voucher, create a `PaymentIntent` on your platform’s account without setting `transfer_data`, `application_fee_amount` or `transfer_group` parameters.
- Collect fees from the connected account by [debiting its Stripe balance](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect.md#collect-fees-location).
- Your account balance is debited for the cost of the Stripe fees.

## Check if the payment method is a French meal voucher

#### Set up a payment method

We recommend creating a *SetupIntent* (The Setup Intents API lets you build dynamic flows for collecting payment method details for future payments. It tracks the lifecycle of a payment setup flow and can trigger additional authentication steps if required by law or by the payment method) to save a payment method for future payments without charging your customer. [Save the payment method](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/saving-payment-details.md) and look for the [benefits](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-card-benefits) hash in the [PaymentMethod](https://docs.stripe.com/api/payment_methods.md) object to determine whether the payment method is a French meal voucher:

```json
{
  "id": "pm_1Q0PsIJvEtkwdCNYMSaVuRz6",
  "object": "payment_method",
  "card": {
    "benefits": {
      "issuer": "pluxee",
      "programs": ["fr_meal_voucher"]
    },
    ...
  },
  ...
}
```

#### Accept a payment

[Finalize payments on the server](https://docs.stripe.com/payments/finalize-payments-on-the-server.md) to render the Payment Element, then insert custom business logic before creating the `PaymentIntent` to inspect the *confirmation token* (ConfirmationTokens help capture data from your client, such as your customer's payment instruments and shipping address, and are used to confirm a PaymentIntent or SetupIntent). To determine whether the payment method is a French meal voucher, check the [benefits](https://docs.stripe.com/api/confirmation_tokens/object.md#confirmation_token_object-payment_method_preview-card-benefits) hash in the [ConfirmationToken](https://docs.stripe.com/api/confirmation_tokens.md) object:

```json
{
  "id": "ctoken_1NnQUf2eZvKYlo2CIObdtbnb",
  "object": "confirmation_token",
  "payment_method_preview": {
    "card": {
      "benefits": {
        "issuer": "pluxee",
        "programs": ["fr_meal_voucher"]
      },
      ...
    },
  },
  ...
}
```

## Create a PaymentIntent

If the payment method is a French meal voucher, create a PaymentIntent on your platform account. Omit the `transfer_data`, `application_fee_amount` and `transfer_group` parameters.

#### Destination charges

### Before

Pass the connected account ID using `transfer_data[destination]`.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=eur \
  -d "on_behalf_of={{CONNECTED_ACCOUNT_ID}}" \
  -d "transfer_data[destination]={{CONNECTED_ACCOUNT_ID}}" \
  -d application_fee_amount=30
```

### After

Omit `transfer_data` and `application_fee_amount` and add [payment_details[location]](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-05-27.preview#create_payment_intent-payment_details-location) with [payment_details[benefit][fr_meal_voucher][enabled]](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-05-27.preview#create_payment_intent-payment_details-benefit-fr_meal_voucher-enabled).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=eur \
  -d "on_behalf_of={{CONNECTED_ACCOUNT_ID}}" \
  -d "payment_details[location]=loc_xxx" \
  -d "payment_details[benefit][fr_meal_voucher][enabled]=if_payment_method_is_eligible"
```

#### Separate charges and transfers

### Before

Create charges on the platform, then transfer funds to the connected account.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=eur \
  -d "on_behalf_of={{CONNECTED_ACCOUNT_ID}}" \
  -d transfer_group=ORDER1
```

```curl
curl https://api.stripe.com/v1/transfers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=7000 \
  -d currency=eur \
  -d transfer_group=ORDER1 \
  -d "destination={{CONNECTED_ACCOUNT_ID}}"
```

### After

Omit `transfer_group` and don’t make the transfer to the connected account. Add [payment_details[location]](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-05-27.preview#create_payment_intent-payment_details-location) with [payment_details[benefit][fr_meal_voucher][enabled]](https://docs.stripe.com/api/payment_intents/create.md?api-version=2026-05-27.preview#create_payment_intent-payment_details-benefit-fr_meal_voucher-enabled).

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=1000 \
  -d currency=eur \
  -d "on_behalf_of={{CONNECTED_ACCOUNT_ID}}" \
  -d "payment_details[location]=loc_xxx" \
  -d "payment_details[benefit][fr_meal_voucher][enabled]=if_payment_method_is_eligible"
```

For details on how Stripe resolves the SIRET from the payment location at confirmation, see [Check the SIRET used for payment](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-a-payment.md#check-siret-location).

## Collect fees

Collect fees from the connected account by debiting its Stripe balance. For more information, see [Debit connected accounts](https://docs.stripe.com/connect/account-debits.md).

> #### Requirements
> 
> Learn about the [requirements](https://docs.stripe.com/connect/account-debits.md#requirements) for debiting connected accounts.

### Transfer from the connected account

After you capture the PaymentIntent, create a transfer from the connected account to your platform account to collect an application fee. This `transfer` object lives on the connected account. Use the `Stripe-Account` header to authenticate as the connected account and provide your platform’s Stripe account ID as the destination:

```curl
curl https://api.stripe.com/v1/transfers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}" \
  -d amount=30 \
  -d currency=eur \
  -d "destination={{ACCOUNT_ID}}"
```

We recommend using the [metadata](https://docs.stripe.com/api/transfers/create.md#create_transfer-metadata) field to link the transfer to the original PaymentIntent.

### Refund application fees

French meal vouchers [don’t support refunds](https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers.md#no-refunds-disputes). To refund the application fee to the connected account, create a transfer reversal on the connected account:

```curl
curl -X POST https://api.stripe.com/v1/transfers/{{TRANSFER_ID}}/reversals \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Account: {{CONNECTED_ACCOUNT_ID}}"
```

### Flow of funds 

(See full diagram at https://docs.stripe.com/payments/meal-vouchers/fr-meal-vouchers/accept-with-connect)

```text
[bank] -- 4. 10 EUR --> [account]
[customer] -- 1. Platform charge --> [10 EUR charge]
[platform] -- 2. 0.02 EUR (Stripe fees) --> [stripe]
[0.10 EUR transfer (platform fee)] --> [platform]
[account] -- 3. /v1/transfers --> [0.10 EUR transfer (platform fee)]
```

1. The customer pays a 10.00 EUR charge. The charge lives on the platform. The platform’s balance doesn’t increase.
2. Stripe collects payment processing fees from the platform.
3. The platform application fee is transferred from the connected account to the platform through `v1/transfers`.
4. Outside of Stripe, French meal vouchers issuers settle directly with the connected account.
