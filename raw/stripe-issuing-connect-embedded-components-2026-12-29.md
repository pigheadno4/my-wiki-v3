<!-- Source URL: https://docs.stripe.com/issuing/connect/embedded-components -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Embed Issuing card management into your website

Use prebuilt UI components to embed Issuing card management into your website.

Give your connected accounts access to Issuing card management functionality on your website by using [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md). Connect embedded components allow you to create complex integrations with Stripe products that require minimal coding and configuration out of the box.

Stripe offers two different components for Issuing card management:

- Issuing Card component
- Issuing Cards List component

> These components are for **admin users** of connected accounts, who can access sensitive card and cardholder data of the entire connected account. These components shouldn’t be used to render UI for individual cardholders in any circumstance.

## Quickstart

Issuing Connect embedded components requires access to [Issuing and Connect](https://docs.stripe.com/issuing/connect.md).

To learn how embedded components work, see the [Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md) guide. The corresponding [embedded components quickstart](https://docs.stripe.com/connect/connect-embedded-components/quickstart.md) can help you set up your environment.

To embed Issuing card management into your website:

1. Follow the steps to [create a connected account with Issuing capabilities](https://docs.stripe.com/issuing/connect.md#create-connected-accounts-with-issuing-capabilities).
2. [Create a cardholder and cards](https://docs.stripe.com/issuing/connect/cardholders-and-cards.md) for that connected account.
3. [Create an AccountSession](https://docs.stripe.com/connect/connect-embedded-components/quickstart.md#server-endpoint) with `issuing_card: {enabled: true}` or `issuing_cards_list: {enabled: true}`.
4. Add the `issuing-card` or `issuing-cards-list` [component to the DOM](https://docs.stripe.com/connect/connect-embedded-components/quickstart.md#embedded-component).

## Issuing Card component 

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

The Issuing Card component allows an admin to view individual card details. From this view, they can set spend controls, as well as activate, deactivate (freeze), or cancel cards. If you implement [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display), they can also view card numbers (PANs) and CVVs or CVCs for virtual cards.

### Issuing Card configuration

This embedded component supports the following parameters:

#### HTML + JS

| Method | Type | Description |
| --- | --- | --- |
| `setShowSpendControls` | `boolean` | Specifies whether to render the Spend controls tab. Default value is false. |
| `setDefaultCard` | `string` | Sets the Issuing [Card](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-id) ID to display upon initial load. |
| `setCardSwitching` | `boolean` | Sets whether or not to render the card dropdown selector. Sets to `true` by default. |
| `setFetchEphemeralKey` | `Function` | Sets the callback that fetches the ephemeral key for the card. See [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display). |

#### React

| React prop | Type | Description |
| --- | --- | --- |
| `showSpendControls` | `boolean` | Specifies whether to render the Spend controls tab. Default value is false. |
| `defaultCard` | `string` | The Issuing [Card](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-id) ID to display upon initial load. |
| `cardSwitching` | `boolean` | Whether or not to render the card dropdown selector. This is true by default. |
| `fetchEphemeralKey` | `Function` | The callback that fetches the ephemeral key for the card. See [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display). |

## Issuing Cards List component 

Note: The following is a preview/demo component that behaves differently than live mode usage with real connected accounts. The actual component has more functionality than what might appear in this demo component. For example, for connected accounts without Stripe dashboard access (custom accounts), no user authentication is required in production.

The Issuing Cards List component allows an admin to view all the cards on a connected account. They can filter cards by cardholder, creation date, and card type.

When the admin clicks on a row in the table, they see a view of the selected card where they can activate, deactivate (freeze), or cancel the card. If you implement [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display), they can also view card numbers (PANs) and CVC or CVVs for virtual cards.

### Issuing Cards List configuration

This embedded component supports the following parameters:

#### HTML + JS

| Method | Type | Description |
| --- | --- | --- |
| `setShowSpendControls` | `boolean` | Specifies whether to render the Spend controls tab. Default value is false. |
| `setFetchEphemeralKey` | `Function` | Sets the callback that fetches the ephemeral key for the currently selected card. See [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display). |

#### React

| React prop | Type | Description |
| --- | --- | --- |
| `showSpendControls` | `boolean` | Specifies whether to render the Spend controls tab. Default value is false. |
| `fetchEphemeralKey` | `Function` | The callback that fetches the ephemeral key for the currently selected card. See [sensitive data display](https://docs.stripe.com/issuing/connect/embedded-components.md#sensitive-data-display). |

## Set spending controls 

You can use Issuing Connect embedded components to view and, optionally, edit [spending controls](https://docs.stripe.com/issuing/controls/spending-controls.md) on your cards by turning on the Issuing component’s `showSpendControls` attribute.

#### JavaScript

```js
const issuingCard = stripeConnectInstance.create('issuing-card');
issuingCard.setShowSpendControls(true);
document.body.appendChild(issuingCard);
```

#### Account Sessions v1

To enable editing spend controls in the component, pass `spend_control_management: true` as a feature when you [create an AccountSession](https://docs.stripe.com/connect/connect-embedded-components/quickstart.md#server-endpoint).

```curl
curl https://api.stripe.com/v1/account_sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "account={{CONNECTED_ACCOUNT_ID}}" \
  -d "components[issuing_card][enabled]=true" \
  -d "components[issuing_card][features][spend_control_management]=true"
```

#### Account Sessions v2 [Private preview]

Account Sessions v2 is in private preview. [Request access](https://docs.stripe.com/connect/using-v2-account-sessions.md).

To enable editing spending controls, set the top-level `manage_issuing_spending_controls` scope to `enabled`.

```curl
curl -X POST https://api.stripe.com/v2/core/account_sessions \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "account": "{{CONNECTED_ACCOUNT_ID}}",
    "components": {
        "issuing_card": {
            "enabled": true
        }
    },
    "scopes": {
        "manage_issuing_spending_controls": "enabled"
    }
  }'
```

## Sensitive data display 

Issuing Connect embedded components integrate with [Issuing Elements](https://docs.stripe.com/issuing/elements.md) to provide a PCI-compliant way for you to allow your admins to view card numbers (PANs) and CVV or CVCs for virtual cards. The sensitive data renders inside Stripe-hosted iframes and never touches your servers.

The components can use an ephemeral key to securely retrieve card information from the Stripe API without publicly exposing your secret keys.

To enable this functionality you must:

1. Set up an ephemeral key exchange on your server.
2. Pass an asynchronous callback to the components.

Stripe generates a `nonce` from the [Card ID](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-id) in the Issuing Card or Issuing Cards List component when a card is selected or loaded. Stripe then calls your callback function which returns an ephemeral key, and then renders a `Show numbers` button if the ephemeral key is valid.

### Ephemeral key exchange

Your server-side endpoint needs to accept a JSON request containing a [Card ID](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-id) (`card_id`) and a `nonce`. It can then create an ephemeral key using Stripe.

Here’s how you might implement an ephemeral key creation endpoint in web application frameworks across various languages:

#### Node.js

```javascript
// This example sets up an endpoint using the Express framework.

const express = require('express');
const app = express();

app.use(express.json());

// Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
const stripe = require('stripe')('<<YOUR_SECRET_KEY>>');

app.post('/ephemeral-keys', async (request, response) => {
  const { card_id, nonce } = request.body;

  const ephemeralKey = await stripe.ephemeralKeys.create({
    nonce: nonce,
    issuing_card: card_id,
  }, {
    apiVersion: '2026-12-16.endive',
    stripeAccount: '{{CONNECTED_ACCOUNT_ID}}',
  });

  response.json({
    ephemeralKeySecret: ephemeralKey.secret,
    nonce: nonce,
    issuingCard: card_id,
  });
});
```

### Asynchronous callback

You must define an asynchronous function that accepts a named argument with property `issuingCard` which is a [Card](https://docs.stripe.com/api/issuing/cards/object.md#issuing_card_object-id) ID and additionally, a `nonce` property. This function must return an `Object` with properties `issuingCard`, `nonce`, and `ephemeralKeySecret` which are retrieved from the endpoint you set up in the previous step.

Here’s how you might implement this callback:

#### JavaScript

```js
const issuingCard = stripeConnectInstance.create('issuing-card');
const fetchEphemeralKey = async (fetchParams) =>  {
  const { issuingCard, nonce } = fetchParams;

  // This may vary greatly based on your implementation
  const response = await myServer.getEphemeralKey({issuingCard, nonce})

  return {
    issuingCard: response.issuingCard,
    nonce: response.nonce,
    ephemeralKeySecret: response.ephemeralKeySecret
  }
}

issuingCard.setFetchEphemeralKey(fetchEphemeralKey);
document.body.appendChild(issuingCard);
```

## Additional configuration 

You can customize and configure your Connect embedded components to match your website’s look and feel. You can set this configuration when you initialize the `StripeConnectInstance`. See [customize the look of Connect embedded components](https://docs.stripe.com/connect/get-started-connect-embedded-components.md#customize-the-look-of-connect-embedded-components) for more details.
