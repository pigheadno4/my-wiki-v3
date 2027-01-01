---
title: "November 2026 Connect embedded Issuing cards list"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/issuing-cards-list"
raw_files:
  - "stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md"
tags: [stripe, connect, issuing]
---

## November 2026 Connect embedded Issuing cards list

The [[stripe|Stripe]] component displays the connected account’s issued cards in a table. Its permission boundary covers the whole connected account. Show it only to users authorized for every card in that account. The guide distinguishes the preview demo from production and gives Custom accounts without Dashboard access as a production example that needs no user authentication. [Table, permission and demo scope](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L5-L13)

Enable `issuing_cards_list` in [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components|the Account Session]]. The example enables `card_management`, `cardholder_management`, `card_spend_dispute_management` and `spend_control_management`. After ConnectJS initialization, mount `issuing-cards-list`. Use `showSpendControls` to display spending controls. Editing requires the session feature `spend_control_management=true`. [Session and component example](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L15-L37) · [View and edit spending controls](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L49-L69)

The optional session feature `disable_stripe_user_authentication` defaults to `false` and can be `true` only with `controller.requirement_collection=application`. The guide recommends platform 2FA or equivalent. In account configurations supporting the feature, such as Custom, it says the platform covers negative balances if the connected account cannot repay them. [Authentication setting, safeguards and liability](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L39-L47)

For virtual cards the PAN and CVV or CVC render inside Stripe-hosted iframes. When a card loads or is selected, Stripe generates a nonce from its card ID. The async callback accepts `issuingCard` and `nonce` and returns these plus `ephemeralKeySecret`. A valid key enables Show numbers. The server example expects `card_id` and `nonce` and creates the key in the connected account’s context with `2026-10-28.endive`. The illustrated server adapter leaves the field-name conversion implicit. The prose covers both components, while the callback sample mounts `issuing-card`. The capture supplies no list-specific response or invalid-key error contract. [Virtual-card display and key flow](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L71-L86) · [Server and callback examples](../../raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md#L104-L148)

- [[source-stripe-issuing-integration-guides-fleet]] — November 2026 Stripe guide — Fleet integration guide.

## Related Pages

- [[stripe-issuing#Cardholders and cards]]
- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components]]
- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded issuing card]]
- [[source-stripe-api-ephemeral-keys-create#Resource scope]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07|Connect embedded Issuing cards list]]
