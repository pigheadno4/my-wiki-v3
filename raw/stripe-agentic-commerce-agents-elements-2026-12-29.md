<!-- Source URL: https://docs.stripe.com/agentic-commerce/agents/elements -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Collect cards for agentic tokens with Elements

Save a supported card with Elements and a SetupIntent to enroll it for agentic tokens.

Use the Payment Element with a SetupIntent to collect and save a card without charging the customer. After setup succeeds, use the saved `PaymentMethod` to [enroll the card for agentic tokens](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#enroll-the-card).

This guide is for integrations that use Elements with the Intents APIs. For an integration that uses Checkout Sessions, see [Collect cards for agentic tokens with Checkout](https://docs.stripe.com/agentic-commerce/agents/checkout.md?payment-ui=embedded-components).

## Before you begin

Before collecting a card:

- Complete the [agentic token prerequisites](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md).
- [Create a Customer](https://docs.stripe.com/api/customers/create.md) on your agent platform’s Stripe account, or use an existing Customer.
- Follow [Save a customer’s payment method without making a payment](https://docs.stripe.com/payments/save-and-reuse.md) to load Stripe.js, add a payment form, and collect consent to save and reuse the card. Apply the following configuration to that integration and skip its steps for charging the saved payment method.
- Store server-side API keys securely. See [best practices for managing secret keys](https://docs.stripe.com/keys-best-practices.md).

## Create a SetupIntent [Server-side]

Agentic tokens support only Visa and Mastercard cards. On your server, [create a SetupIntent](https://docs.stripe.com/api/setup_intents/create.md) with `allowed_payment_method_types: ['card']` to exclude other payment method types. Pass `customer` so the saved card attaches to that Customer and you can reuse it when creating an SPT.

```curl
curl https://api.stripe.com/v1/setup_intents \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "allowed_payment_method_types[]=card"
```

Return the SetupIntent’s `client_secret` to the customer’s browser. Keep the SetupIntent ID on your server, associated with the customer who’s saving the card.

## Configure the Payment Element [Client-side]

Initialize Elements with the SetupIntent’s client secret. Use [card brand filtering](https://docs.stripe.com/payments/customize-payment-methods.md#filter-card-brands-and-funding-types) to block `american_express` and `discover_global_network` (Discover, Diners, JCB, UnionPay, and Elo). Disable Link because the filter doesn’t apply to cards collected through Link.

Apple Pay merchant tokens (MPANs) aren’t supported for shared payment tokens (SPTs). Skip the setup guide’s merchant token request options, such as `applePay.deferredPaymentRequest`.

```javascript
const elements = stripe.elements({
  clientSecret,
  disallowedCardBrands: ['american_express', 'discover_global_network'],
});

const paymentElement = elements.create('payment', {
  wallets: {
    link: 'never',
  },
});
paymentElement.mount('#payment-element');
```

Use the setup guide for the surrounding form and Stripe.js initialization. To collect a full billing or shipping address, add an [Address Element](https://docs.stripe.com/elements/address-element.md) to the same Elements instance.

The brand filter applies in the browser. It doesn’t enforce your policy on the server, so [validate the saved card](https://docs.stripe.com/agentic-commerce/agents/elements.md#retrieve-payment-method) before creating an SPT.

## Confirm the setup [Client-side]

Follow the setup guide’s form submission handling and call [stripe.confirmSetup](https://docs.stripe.com/js/setup_intents/confirm_setup) with your Elements instance. Stripe handles any authentication required to save the card and returns the customer to your `return_url`.

```javascript
const {error} = await stripe.confirmSetup({
  elements,
  confirmParams: {
    return_url: 'https://example.com/setup/return',
  },
});

if (error) {
  document.getElementById('error-message').textContent = error.message;
}
```

Saving a card doesn’t require creating or confirming a PaymentIntent. After setup succeeds, continue with agentic token enrollment.

## Retrieve and validate the saved card [Server-side]

On your server, [retrieve the SetupIntent](https://docs.stripe.com/api/setup_intents/retrieve.md) using the ID you stored for this customer. Verify that it belongs to the expected Customer and has a `succeeded` status. Its `payment_method` is the saved card’s ID.

Before creating an SPT, [retrieve the PaymentMethod](https://docs.stripe.com/api/payment_methods/retrieve.md) on your server. Verify that it belongs to the expected Customer, its `type` is `card`, and its `card.brand` is `visa` or `mastercard`. Use the PaymentMethod ID from the verified SetupIntent rather than accepting an arbitrary ID from the browser.

Use the ID to [enroll the card and provide mandate details](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#enroll-the-card). If enrollment requires customer verification, follow [Handle identity verification](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md#handle-id-and-v).

## Test card collection

In a testing environment, use [test cards](https://docs.stripe.com/testing.md#cards) for Visa and Mastercard to complete setup. Verify that your server retrieves a succeeded SetupIntent and a card PaymentMethod attached to the expected Customer.

Try American Express and Discover test cards, then verify that the payment UI rejects them. Also verify that your server rejects unsupported payment method types and card brands before creating an SPT.
