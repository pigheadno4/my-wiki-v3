<!-- Source URL: https://docs.stripe.com/agentic-commerce/agents/embed-checkout -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Embed checkout UIs within your agent

Collect and verify payment details directly within your AI assistant.

Use the Stripe [embedded form](https://docs.stripe.com/payments/checkout/how-checkout-works.md?payment-ui=checkout-form) or [elements](https://docs.stripe.com/payments/elements.md) to collect and verify customer information, such as payment methods and addresses, within your UI. Customize the appearance and branding to match your agent.

## What you can build

| Use case | What your agent does | Example |
| --- | --- | --- |
| Collect new payment details | Displays the UI component needed to collect information for a purchase. | A buyer instructs the agent to complete a purchase on their behalf but doesn’t have any saved payment methods. |
| Display existing payment details for confirmation | Uses Elements to display saved information so the buyer can choose a payment method or address. | The agent displays saved payment methods and addresses so the buyer can choose which payment method and address to use for a purchase. |

One integration can use any combination of these capabilities, depending on the scopes you request.

## Choose a Checkout UI

Stripe offers UI components to collect customer information securely and meet compliance requirements.

| Checkout UI | Use it when |
| --- | --- |
| [Embedded form](https://docs.stripe.com/payments/checkout/how-checkout-works.md?payment-ui=checkout-form) | Display a complete form that includes contact details, payment credentials, and address information. The form includes a view for returning customers so buyers can view and edit saved information. Its [compact layout](https://docs.stripe.com/payments/checkout/how-checkout-works.md?payment-ui=checkout-form#multi-step-layout) fits condensed interfaces, such as chats. |
| [Payment Element](https://docs.stripe.com/payments/payment-element.md) | Collect payment details in a PCI-compliant way for an agent to use for a purchase. You can also display saved payment methods for the buyer to choose from during an approval or confirmation step. |
| [Address Element](https://docs.stripe.com/elements/address-element.md) | Collect shipping or billing addresses for an agent to use for a purchase. You can also display a saved address during an approval or confirmation step. |

## Completing a purchase

Use payment methods collected through Stripe checkout UIs to create [shared payment tokens](https://docs.stripe.com/agentic-commerce/concepts/shared-payment-tokens.md) and [agentic tokens](https://docs.stripe.com/agentic-commerce/concepts/agentic-tokens.md) for agents to complete purchases.

To collect cards for agentic tokens, follow the integration guide for [Checkout Sessions](https://docs.stripe.com/agentic-commerce/agents/checkout.md?payment-ui=embedded-components) or [Elements with the Intents APIs](https://docs.stripe.com/agentic-commerce/agents/elements.md).

### Handling customer financial data

A hosted agent makes your company a data recipient. You’re responsible for how your application handles customer financial data.
