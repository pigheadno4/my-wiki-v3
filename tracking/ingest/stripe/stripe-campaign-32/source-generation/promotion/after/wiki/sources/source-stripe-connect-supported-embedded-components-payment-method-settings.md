---
title: "November 2026 Connect embedded payment method settings"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/payment-method-settings"
raw_files:
  - "stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md"
tags: [stripe, connect, embedded-components, payment-methods]
---

## November 2026 Connect embedded payment method settings

This [[stripe|Stripe]] component renders a connected account’s Payment Method Configuration. It uses the configuration and capability APIs and collects required compliance information before requesting a capability. Dynamic payment methods are required to apply the account’s preferences automatically at checkout. Checkout and Payment Element select eligible methods per transaction. The dated list shows which methods the component supports. [Component and method list](../../raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md#L5-L63) · [Checkout requirement](../../raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md#L65-L67)

Enable `components.payment_method_settings` in the connected account’s Account Session, then mount `payment-method-settings` after ConnectJS initialization. `disable_stripe_user_authentication` defaults to `false`. Omitting it or sending `null` still requires Stripe authentication. Setting it to `true` is allowed only for `controller.requirement_collection=application`. The guide recommends platform 2FA or equivalent. For supported configurations such as Custom, the platform assumes liability if a connected account cannot repay negative balances. The demo note separately uses Custom accounts without Stripe Dashboard access as a production example without required user authentication. [Demo boundary](../../raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md#L9-L11) · [Authentication and setup](../../raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md#L69-L100)

Connected accounts can override **On by default** and **Off by default**. **Blocked** hides the method in the component. By default the component shows the connected account’s default configuration, which inherits the platform’s settings. Set a connected-account-owned configuration with `payment-method-configuration` in HTML, `setPaymentMethodConfiguration` in JavaScript or `paymentMethodConfiguration` in React. Separately, the checkout-flow guide uses the parent ID at payment time and Stripe resolves the account’s child configuration. The component guide shows no observed activation or checkout result. [Platform and component settings](../../raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07.md#L102-L126) · [Checkout configuration guide](../../raw/stripe-connect-multiple-payment-method-configurations-2026-11-07.md#L158-L187)

## Related Pages

- [[source-stripe-api-account-sessions-object#August 2026 preview Payment Method Settings authentication control]]
- [[source-stripe-payment-method-configurations#November 2026 Connect payment method management]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-payment-method-settings-2026-11-07|Connect embedded Payment method settings]]
