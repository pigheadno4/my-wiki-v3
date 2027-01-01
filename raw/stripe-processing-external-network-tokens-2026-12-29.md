<!-- Source URL: https://docs.stripe.com/processing-external-network-tokens -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Processing external network tokens

Learn how to process transactions using network tokens managed with an external vault.

> You can process external network tokens for Visa and Mastercard. To use American Express or Discover network tokens, contact [Stripe Support](https://support.stripe.com) to request access.

A network token is a non-sensitive, 16-digit numeric substitute for a “front-of-card” number (a primary account number, or PAN). You can send a token paired with a cryptogram to the card network in the authorization message instead of a PAN. If you have an externally managed network token vault, you can send network tokens to process transactions with Visa and Mastercard.

## Prerequisites 

To process external network tokens from your server, your Stripe account must have [access to the raw card data APIs](https://support.stripe.com/questions/enabling-access-to-raw-card-data-apis). This applies even if you send only the network token and the last four digits of the card. Without access, Stripe rejects the request with a 402 status code.

## Using a network token as a non-reusable PaymentIntent

When using a network token to process a transaction, Stripe requires that you pass the network token data when you create the PaymentIntent with the [confirm](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-confirm) parameter set to true. While processing this request, Stripe creates a PaymentMethod for you and returns it in the response.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount=1000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][exp_month]=4" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][last4]=1234" \
  -d "payment_method_data[card][network_token][number]=4242424242424242" \
  -d "payment_method_data[card][network_token][exp_month]=1" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_data[card][network_token][payment_account_reference]=5001a9f027e5629d11e3949a0800a" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

## Request fields

The `payment_method_data.card` hash describes the underlying card, and Stripe uses its values for display only. Set `exp_month` and `exp_year` to the underlying card’s expiration date. If you don’t have the underlying card’s expiration date, use the network token’s expiration date instead.

If you don’t provide the underlying card `number`, provide `last4`: the last four digits of the underlying card, not the network token. Stripe returns this value as `card.last4` on the PaymentMethod and charge, so it’s what your customers and your team see when they identify the card. Stripe doesn’t validate `last4` against the network token.

Don’t provide `last4` if you provide `number`. Stripe derives `last4` from the card number, and a request that includes both fails with an `invalid_request_error`.

The `payment_method_data.card.network_token` hash requires the `exp_month` and `exp_year` fields—fill them in with the expiration data from the network token. Pass the full network token number in `network_token.number`. The `payment_account_reference` is optional and holds the Payment Account Reference (PAR) associated with the card.

For Visa and Mastercard, the [payment_method_options.card.network_token](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-payment_method_options-card-network_token) hash contains transaction-specific cryptogram information. Each cryptogram is single use, and Stripe rejects previously submitted cryptograms. For valid `electronic_commerce_indicator` values, see [Electronic commerce indicator (ECI)](https://docs.stripe.com/processing-external-network-tokens.md#eci).

For a PaymentIntent, you can provide `payment_method_options.card.network_token` only when confirming it. You can create a SetupIntent with `confirm` set to `false`. Stripe validates the network token details when you confirm the SetupIntent.

## Response fields

The PaymentIntent confirmation response is mostly unchanged, but it has a few notable differences when you use a network token-only PaymentMethod. Most of the differences are in the new hash [payment_method_details.card.network_token](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details-card-network_token), where there are additional fields related to the network token. The only other difference is that the values in [payment_method_details.card](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details-card) all refer to the card values provided in the request. This notably means that the [fingerprint](https://docs.stripe.com/api/charges/object.md#charge_object-payment_method_details-card-fingerprint) field is null.

SetupIntents return the same `card` hash in the [SetupAttempt](https://docs.stripe.com/api/setup_attempts/object.md#setup_attempt_object-payment_method_details) `payment_method_details`.

## Electronic commerce indicator (ECI) 

The electronic commerce indicator (ECI) is a field in Visa cryptograms. For Visa network tokens, set `payment_method_options.card.network_token.electronic_commerce_indicator` to `05`, `06`, or `07`.

Don’t provide an `electronic_commerce_indicator` for Mastercard network tokens, including Mastercard Secure Card on File tokens.

## When to provide a cryptogram 

Visa and Mastercard require that you include a cryptogram for all on-session transactions. The cryptogram is also required on recurring transactions that use the network token for the first time. Subsequent transactions with a network transaction ID provided don’t use a cryptogram. When you attach a Customer to the PaymentMethod and set `setup_future_usage` to `off_session` on the PaymentIntent, Stripe manages subsequent transaction IDs for future transactions.

Contact your account manager for more information on processes to manage stored card credential types on a per-transaction basis.

> These guidelines come from Visa and Mastercard. In practice, Stripe has seen inconsistent enforcement, but that could change at any point. Stripe recommends that you always include a cryptogram in the cases outlined above so your integration doesn’t fail in the future. This might add complexity and latency to your system as you fetch additional cryptograms. Stripe doesn’t validate cryptogram usage in any scenario, in case you decide to make a different trade-off.

## Test your integration 

Use these test network tokens in a sandbox to verify your external network token integration. Pass the test number in `payment_method_data.card.network_token.number` with any future expiration date. Because test network tokens don’t have an underlying card, provide any four digits for `last4`. For Visa and Mastercard, Stripe accepts any valid string for `cryptogram` in a sandbox, including previously submitted cryptograms.

The Visa and Mastercard test tokens simulate a simplified version of the rules described in [When to provide a cryptogram](https://docs.stripe.com/processing-external-network-tokens.md#when-to-provide-a-cryptogram). The payment succeeds when the request meets the sandbox cryptogram requirement. Otherwise, it fails with the `do_not_honor` decline code.

For these Visa and Mastercard test tokens, a cryptogram isn’t required when you set [off_session](https://docs.stripe.com/api/payment_intents/confirm.md#confirm_payment_intent-off_session) to `true`. All other requests require a cryptogram. Sandboxes can’t fully simulate subsequent transactions.

| Number | Brand | Description |
| --- | --- | --- |
| 4000098400001638 | Visa | In a sandbox, the payment requires a cryptogram unless you set `off_session` to `true`. Without the required cryptogram, the payment is declined with the `do_not_honor` code. |
| 5200098400030103 | Mastercard | Uses the same sandbox cryptogram requirement as the Visa test network token. If the request doesn’t meet this requirement, the payment is declined with the `do_not_honor` code. |

### Test soft declines and 3DS 

Use the Visa test network token 4000098400030108 to test [soft decline handling](https://docs.stripe.com/processing-external-network-tokens.md#handle-soft-declines). When you provide a cryptogram, the first confirmation always returns a soft decline.

1. Create and confirm a `PaymentIntent` with the test network token and a cryptogram. The request fails with the `authentication_required` error code and the `authentication_not_handled` decline code, and the `PaymentIntent` moves to `requires_payment_method`.
2. Confirm the `PaymentIntent` again with a new cryptogram and [payment_method_options.card.request_three_d_secure](https://docs.stripe.com/api/payment_intents/confirm.md#confirm_payment_intent-payment_method_options-card-request_three_d_secure) set to `any`. The `PaymentIntent` moves to `requires_action`.
3. Handle the [3D Secure](https://docs.stripe.com/payments/3d-secure.md) (3DS) authentication. In a sandbox, this test network token always requires a 3DS challenge. Complete the challenge on the test authentication page.
4. Retrieve the `PaymentIntent` and confirm that its status is `succeeded`. On the resulting charge, `payment_method_details.card.three_d_secure.result` is `authenticated`, and `payment_method_details.card.network_token.used` is `true`.

If you don’t provide a cryptogram, Stripe runs 3DS on the first confirmation instead of returning a soft decline.

## Save a network token with a SetupIntent 

Use a SetupIntent to save a network token for future payments without charging the customer. As with PaymentIntents, pass the network token data when you create the SetupIntent with the [confirm](https://docs.stripe.com/api/setup_intents/create.md#create_setup_intent-confirm) parameter set to true.

## Create a Customer

```curl
curl https://api.stripe.com/v1/customers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "description=Test Customer"
```

This returns a Customer [id](https://docs.stripe.com/api/customers/object.md#customer_object-id) that you can use in subsequent calls.

## Create and confirm a SetupIntent

Create and confirm the SetupIntent, passing the network token details and Customer [id](https://docs.stripe.com/api/customers/object.md#customer_object-id). Include a cryptogram when the customer is on session, for example when they save their card during checkout.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d confirm=true \
  -d "customer={{CUSTOMER_ID}}" \
  -d usage=off_session \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][exp_month]=4" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][last4]=1234" \
  -d "payment_method_data[card][network_token][number]=4242424242424242" \
  -d "payment_method_data[card][network_token][exp_month]=1" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_data[card][network_token][payment_account_reference]=5001a9f027e5629d11e3949a0800a" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

This request returns a reusable PaymentMethod [id](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-id) attached to the Customer that you can use for subsequent PaymentIntents.

## Set up an existing PaymentMethod

If you already have a network token PaymentMethod, pass its [id](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-id) with a new cryptogram.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d confirm=true \
  -d "customer={{CUSTOMER_ID}}" \
  -d usage=off_session \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

## Include the underlying card number

To let Stripe fall back to the underlying card number on future payments, include `number` alongside the network token. Don’t provide `last4` when you provide `number`. See [Provide both network token and card details](https://docs.stripe.com/processing-external-network-tokens.md#network-token-and-card-details) for more information.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d confirm=true \
  -d "customer={{CUSTOMER_ID}}" \
  -d usage=off_session \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][number]=4242424242424242" \
  -d "payment_method_data[card][exp_month]=5" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][network_token][number]=4000056655665556" \
  -d "payment_method_data[card][network_token][exp_month]=4" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

## Inspect the result

Retrieve the SetupIntent and expand [latest_attempt](https://docs.stripe.com/api/setup_intents/object.md#setup_intent_object-latest_attempt) to view the network token details.

```curl
curl -G https://api.stripe.com/v1/setup_intents/{{SETUP_INTENT_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "expand[]=latest_attempt"
```

```json
{
  "id": "seti_123",
  "object": "setup_intent",
  "status": "succeeded",
  "latest_attempt": {
    "id": "setatt_123",
    "object": "setup_attempt",
    "payment_method_details": {
      "type": "card",
      "card": {
        "brand": "visa",
        "exp_month": 4,
        "exp_year": 2032,
        "last4": "1234",
        "fingerprint": null,
        "network_token": {
          "last4": "4242",
          "exp_month": 1,
          "exp_year": 2032,
          "fingerprint": "Xt5EWLLDS7FJjR1c"
        },
        "wallet": null
      }
    }
  }
}
```

## Create a reusable PaymentMethod

You can create a reusable network token PaymentMethod in any of these ways:

- Create it directly when you [create a PaymentMethod](https://docs.stripe.com/api/payment_methods/create.md).
- [Confirm a PaymentIntent](https://docs.stripe.com/api/payment_intents/confirm.md) with `setup_future_usage`, as shown in the following steps.
- Confirm a SetupIntent, as described in [Save a network token with a SetupIntent](https://docs.stripe.com/processing-external-network-tokens.md#setup-intents).

## Create a PaymentMethod directly

The Payment Methods API doesn’t accept cryptograms. Provide the cryptogram when you confirm a PaymentIntent or SetupIntent that uses the PaymentMethod.

```curl
curl https://api.stripe.com/v1/payment_methods \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d type=card \
  -d "card[exp_month]=4" \
  -d "card[exp_year]=2032" \
  -d "card[last4]=1234" \
  -d "card[network_token][number]=4242424242424242" \
  -d "card[network_token][exp_month]=1" \
  -d "card[network_token][exp_year]=2032" \
  -d "card[network_token][payment_account_reference]=5001a9f027e5629d11e3949a0800a"
```

If you use a PaymentMethod with a cryptogram shortly after you create it, Stripe might return a `lock_timeout` error with an HTTP status code of `429`. Retry the request.

## Create a Customer

```curl
curl https://api.stripe.com/v1/customers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "description=Test Customer"
```

This returns a Customer [id](https://docs.stripe.com/api/customers/object.md#customer_object-id) that you can use in subsequent calls.

## Create a PaymentIntent

Create and confirm the PaymentIntent, passing the network token details and Customer [id](https://docs.stripe.com/api/customers/object.md#customer_object-id). Set the [setup_future_usage](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-setup_future_usage) field also.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount=1000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://example.com/return" \
  -d "customer={{CUSTOMER_ID}}" \
  -d setup_future_usage=off_session \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][exp_month]=4" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][last4]=1234" \
  -d "payment_method_data[card][network_token][number]=4242424242424242" \
  -d "payment_method_data[card][network_token][exp_month]=1" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_data[card][network_token][payment_account_reference]=5001a9f027e5629d11e3949a0800a" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

This request returns a reusable PaymentMethod [id](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-id) that you can use for subsequent PaymentIntents, including those with cryptograms.

## Using the created PaymentMethod for transactions

You can now use the PaymentMethod [id](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-id) to make subsequent transactions. You can also continue to send the network token details instead if you prefer. For on-session transactions, you should continue to send cryptograms when confirming the PaymentIntent.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount=1000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://example.com/return" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

## Updating a PaymentMethod

You can update the card [exp_month](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-card-exp_month) and [exp_year](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-card-exp_year) or the network token [exp_month](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-card-network_token-exp_month) and [exp_year](https://docs.stripe.com/api/payment_methods/object.md#payment_method_object-card-network_token-exp_year). If the network token number changes, Stripe requires that you create a new PaymentMethod. This mirrors how non-tokenized cards work today.

```curl
curl https://api.stripe.com/v1/payment_methods/{{PAYMENT_METHOD_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d "card[exp_month]=2" \
  -d "card[exp_year]=2032" \
  -d "card[network_token][exp_month]=1" \
  -d "card[network_token][exp_year]=2032"
```

## Handle validation errors 

Stripe validates network token requests and returns these errors when a request doesn’t meet the requirements.

| Condition | HTTP status | Error code |
| --- | --- | --- |
| The network token isn’t a Visa or Mastercard network token. | `400` | `payment_method_invalid_parameter` |
| The request includes both `last4` and `number`. | `400` | None. The error type is `invalid_request_error`. |
| The payment account reference isn’t valid. | `400` | `payment_method_invalid_parameter` |
| The cryptogram isn’t 16 to 32 bytes long. | `400` | `payment_method_invalid_parameter` |
| The ECI isn’t `05`, `06`, or `07`, or is provided for a Mastercard network token. | `400` | `payment_method_invalid_parameter` |
| The ECI is provided without a cryptogram. | `400` | `parameter_missing` |
| A PaymentIntent creation request includes `payment_method_options.card.network_token` without setting `confirm` to `true`. | `400` | `payment_intent_invalid_parameter` |
| The network token number or expiration date isn’t valid. | `402` | `invalid_number`, `invalid_expiry_month`, or `invalid_expiry_year` |
| The network token is expired. | `402` | `expired_card` |

## Handle soft declines 

Transactions using external network tokens can sometimes encounter soft declines, denoted by the `authentication_required` [error code](https://docs.stripe.com/error-codes.md). This means Stripe needs to perform [3D Secure](https://docs.stripe.com/payments/3d-secure.md) (3DS) to further authenticate the transaction.

For external network token transactions that use a cryptogram and are soft declined, Stripe requires a new network token cryptogram to be supplied, since cryptograms are one-time-use and the original cryptogram has already been consumed by the card networks.

If the response has [error.code](https://docs.stripe.com/api/errors.md#errors-code) set to `authentication_required`, Stripe encountered a soft decline and requires a new network token cryptogram. The `PaymentIntent`’s status also transitions to `requires_payment_method`.

To resolve this, confirm the `PaymentIntent`, providing a new network token cryptogram in the [payment_method_options.card.network_token.cryptogram](https://docs.stripe.com/api/payment_intents/confirm.md?api-version=preview#confirm_payment_intent-payment_method_options-card-network_token-cryptogram) parameter and setting [payment_method_options.card.request_three_d_secure](https://docs.stripe.com/api/payment_intents/confirm.md#confirm_payment_intent-payment_method_options-card-request_three_d_secure) to `any`. This manually requests 3DS before Stripe sends the transaction to the card networks for authorization. You can use the original values for all other parameters.

Additionally, make sure that your integration can handle the [3DS flow](https://docs.stripe.com/payments/3d-secure/authentication-flow.md#when-to-use-3d-secure).

```curl
curl https://api.stripe.com/v1/payment_intents/{{PAYMENT_INTENT_ID}}/confirm \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --data-urlencode "return_url=https://www.stripe.com" \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][exp_month]=4" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][last4]=1234" \
  -d "payment_method_data[card][network_token][number]=4242424242424242" \
  -d "payment_method_data[card][network_token][exp_month]=1" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_data[card][network_token][payment_account_reference]=5001a9f027e5629d11e3949a0800a" \
  -d "payment_method_options[card][network_token][cryptogram]=BBEBAwQjSQAAXXXXXXXJYe0BbB" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05" \
  -d "payment_method_options[card][request_three_d_secure]=any"
```

SetupIntents behave the same way. If a SetupIntent confirmation returns `authentication_required`, confirm the SetupIntent again with a new cryptogram and `request_three_d_secure` set to `any`.

```curl
curl https://api.stripe.com/v1/setup_intents/{{SETUP_INTENT_ID}}/confirm \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method_options[card][network_token][cryptogram]=BBEBAwQjSQAAXXXXXXXJYe0BbB" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05" \
  -d "payment_method_options[card][request_three_d_secure]=any"
```

For external network token transactions that don’t use a cryptogram, Stripe handles 3DS internally and the first confirm call returns the final authorization outcome.

## Provide both network token and card details 

You can provide both the network token and the underlying card number in the same request. This allows for fallback to the card number if the network token processing fails. To use this feature, include the full card details alongside the network token details when creating a PaymentIntent or SetupIntent. The card number and the network token must belong to the same card brand.

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.preview" \
  -d amount=2000 \
  -d currency=usd \
  -d confirm=true \
  --data-urlencode "return_url=https://example.com/return" \
  -d "payment_method_data[type]=card" \
  -d "payment_method_data[card][number]=4242424242424242" \
  -d "payment_method_data[card][exp_month]=5" \
  -d "payment_method_data[card][exp_year]=2032" \
  -d "payment_method_data[card][network_token][number]=4000056655665556" \
  -d "payment_method_data[card][network_token][exp_month]=4" \
  -d "payment_method_data[card][network_token][exp_year]=2032" \
  -d "payment_method_options[card][network_token][cryptogram]=AAEBAwQjSQAAXXXXXXXJYe0BbQ" \
  -d "payment_method_options[card][network_token][electronic_commerce_indicator]=05"
```

### Response with both network token and card details

When providing both the card number and the network token, the response includes the `used` field, which indicates whether the network token was used for the charge.

```json
{
  "payment_method_details": {
    "card": {
      "network_token": {
        "used": false
      }
    }
  }
}
```

### Card number retries

If a charge is eligible, Stripe runs the Synchronous [Card Account Updater](https://docs.stripe.com/payments/analytics/optimization.md#card-account-updater) during the underlying card number retry.

### Adaptive Acceptance

Stripe automatically retries the underlying card number for a limited set of decline codes, even without [Adaptive Acceptance](https://docs.stripe.com/payments/analytics/optimization.md#adaptive-acceptance). To retry more proactively across a wider range of cases and achieve the highest authorization rates, activate Adaptive Acceptance.
