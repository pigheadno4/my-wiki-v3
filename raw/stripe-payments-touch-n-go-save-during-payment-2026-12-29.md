<!-- Source URL: https://docs.stripe.com/payments/touch-n-go/save-during-payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Save payment details during a Touch 'n Go payment

Learn how to save your customer's Touch 'n Go payment details from a payment.

> Recurring Touch 'n Go payments need recurring access, which is enabled separately from Touch 'n Go preview access. Without it, requests that use `setup_future_usage` or a SetupIntent return an error. Contact us to ask for recurring access.

Use a PaymentIntent with `setup_future_usage` to collect an initial Touch 'n Go payment and save the payment method for future payments. To collect Touch 'n Go details in advance without a payment, [set up future Touch 'n Go payments](https://docs.stripe.com/payments/touch-n-go/set-up-future-payments.md).

## Set up Stripe [Server-side]

First, you need a Stripe account. [Register now](https://dashboard.stripe.com/register).

To access the Stripe API from your application, use our official libraries:

#### Ruby

```bash
# Available as a gem
sudo gem install stripe
```

```ruby
# If you use bundler, you can add this line to your Gemfile
gem 'stripe'
```

If you use a [restricted API key](https://docs.stripe.com/keys/restricted-api-keys.md), give it write permission for the resources in this guide (Checkout Sessions, PaymentIntents, SetupIntents, and PaymentMethods), and read permission for Mandates (`mandate_read`).

## Create and confirm a PaymentIntent [Server-side]

Create and confirm a [PaymentIntent](https://docs.stripe.com/api/payment_intents.md) with the customer, the amount, the `myr` currency, and `setup_future_usage` set to `off_session`. Touch 'n Go doesn’t support `on_session`.

Pass `mandate_data` to record that the customer authorized you to use their Touch 'n Go account for future payments. Specify the `return_url` where we redirect the customer after they complete the payment.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=100000 \
  -d currency=myr \
  -d "payment_method_types[]=touch_n_go" \
  -d "payment_method_data[type]=touch_n_go" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d setup_future_usage=off_session \
  -d "mandate_data[customer_acceptance][type]=online" \
  -d "mandate_data[customer_acceptance][online][ip_address]={{CUSTOMER_IP_ADDRESS}}" \
  -d "mandate_data[customer_acceptance][online][user_agent]={{CUSTOMER_USER_AGENT}}" \
  --data-urlencode "return_url=https://example.com/checkout/complete" \
  -d confirm=true
```

#### Customers v1

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=100000 \
  -d currency=myr \
  -d "allowed_payment_method_types[]=touch_n_go" \
  -d "payment_method_data[type]=touch_n_go" \
  -d "customer={{CUSTOMER_ID}}" \
  -d setup_future_usage=off_session \
  -d "mandate_data[customer_acceptance][type]=online" \
  -d "mandate_data[customer_acceptance][online][ip_address]={{CUSTOMER_IP_ADDRESS}}" \
  -d "mandate_data[customer_acceptance][online][user_agent]={{CUSTOMER_USER_AGENT}}" \
  --data-urlencode "return_url=https://example.com/checkout/complete" \
  -d confirm=true
```

The PaymentIntent has a status of `requires_action` and a `next_action` of type `redirect_to_url`. Redirect the customer to the URL in the `next_action.redirect_to_url.url` property.

We create a pending multi-use mandate for the payment. The mandate becomes active only after the customer completes the payment and the PaymentIntent has a status of `succeeded`. Wait for the `payment_intent.succeeded` webhook event and check that the mandate’s status is `active` before you charge the payment method off session. [Verify the signature of each incoming webhook](https://docs.stripe.com/webhooks.md#verify-events) and check that it comes from a [Stripe IP address](https://docs.stripe.com/ips.md), so you don’t treat an unauthenticated request as proof of payment. An off-session charge fails if the payment method has no active mandate.

The mandate ID is in `payment_method_details.touch_n_go.mandate` on the Charge. To get it, retrieve the PaymentIntent with `expand[]=latest_charge`. Then [retrieve the Mandate](https://docs.stripe.com/api/mandates/retrieve.md) and check that its `status` is `active`.

## Charge a saved Touch 'n Go payment method [Server-side]

When you’re ready to charge your customer, create and confirm a [PaymentIntent](https://docs.stripe.com/api/payment_intents.md) with the customer’s ID, the *PaymentMethod* (PaymentMethods represent your customer's payment instruments, used with the Payment Intents or Setup Intents APIs) ID, and the amount and currency of the payment. To charge your customer *off session* (A payment is described as off-session if it occurs without the direct involvement of the customer, using previously-collected payment information), set [off_session](https://docs.stripe.com/api/payment_intents/confirm.md#confirm_payment_intent-off_session) to true. That indicates that the customer isn’t in your checkout flow during this payment attempt.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=100000 \
  -d currency=myr \
  -d "payment_method_types[]=touch_n_go" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d off_session=true \
  -d confirm=true
```

#### Customers v1

```curl
curl https://api.stripe.com/v1/payment_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d amount=100000 \
  -d currency=myr \
  -d "allowed_payment_method_types[]=touch_n_go" \
  -d "payment_method={{PAYMENT_METHOD_ID}}" \
  -d "customer={{CUSTOMER_ID}}" \
  -d off_session=true \
  -d confirm=true
```

The `return_url` parameter isn’t required for an off-session payment that uses a saved Touch 'n Go payment method. The Charge’s `payment_method_details.touch_n_go.mandate` attribute contains the ID of the mandate that the payment used.

## Test your integration

Use your test API keys to confirm the PaymentIntent, then open the `next_action.redirect_to_url.url`.

Click **Authorize test payment** to test a successful payment. The PaymentIntent transitions from `requires_action` to `succeeded`. Click **Fail test payment** to test a failed authentication. The PaymentIntent transitions from `requires_action` to `requires_payment_method`.
