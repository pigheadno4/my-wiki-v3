---
title: "November 2026 Connect embedded Issuing cards list"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/issuing-cards-list"
raw_files:
  - "stripe-connect-supported-embedded-components-issuing-cards-list-2026-12-29.md"
  - "stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07.md"
tags: [stripe, connect, issuing]
---

## December 29, 2026 · Issuing cards list

Stripe’s `issuing-cards-list` displays every issued card in a connected account. Show it only to users authorized for all those cards, enable `issuing_cards_list` in the Account Session and mount the component after initializing ConnectJS.

- Use `showSpendControls` to display spending controls. Editing requires the component feature `spend_control_management=true` in Account Sessions v1 or the top-level scope `manage_issuing_spending_controls` set to `enabled` in Account Sessions v2 private preview. The v2 creation link specifies `2026-11-18.preview`, while both curl examples use `2026-12-16.preview`.
- `disable_stripe_user_authentication` defaults to `false` and can be `true` only when `controller.requirement_collection` for Accounts v1 or `defaults.responsibilities.requirements_collector` for Accounts v2 is `application`. Stripe recommends 2FA or equivalent. For configurations supporting this feature, the platform bears liability for connected accounts’ unpaid negative balances.

On 2026-11-07 the guide showed `/v1/account_sessions`, named only `controller.requirement_collection` and illustrated URL-encoded parsing with `2026-10-28.endive` for ephemeral keys (lines 15–25, 39–47, 61–68, 86–112). On 2026-12-29 it retains v1, adds private-preview v2 session scopes and the Accounts v2 collector field, and explicitly requires JSON containing `card_id` and `nonce`. The Node.js example now uses `express.json()` and `2026-12-16.endive` (lines 15–56, 69–77, 91–124, 141–166). The account-wide permission boundary and valid-key condition for `Show numbers` remain unchanged (2026-11-07 lines 13, 82 and 2026-12-29 lines 13, 137).

Evidence — [[raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-12-29|Issuing cards list, December 29]] · 2026-12-29 lines 9–17, 30–66, 69–81, 91–124 and 126–202. The callback takes `issuingCard`, while the JSON endpoint expects `card_id`. The sample leaves that mapping implicit and mounts `issuing-card` even though the prose covers both components.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-12-29|December 29, 2026 · Issuing cards list]]

- [[raw/stripe-connect-supported-embedded-components-issuing-cards-list-2026-11-07|Connect embedded Issuing cards list]]
