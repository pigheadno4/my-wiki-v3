---
title: "Stripe — Embed Issuing card management into your website"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-issuing]
canonical_url: "https://docs.stripe.com/issuing/connect/embedded-components"
raw_files:
  - "stripe-issuing-connect-embedded-components-2026-12-29.md"
  - "stripe-issuing-connect-embedded-components-2026-11-07.md"
---

## December 29, 2026 · Embed Issuing card management into your website

Connect platforms can embed Issuing Card or Issuing Cards List so connected-account admins can inspect, activate, freeze or cancel cards. Both components expose account-wide sensitive data and must never serve as individual cardholder interfaces.

- With access to Issuing and Connect, create a connected account with Issuing capabilities, a cardholder and cards. Enable `issuing_card` or `issuing_cards_list` in an Account Session and mount the corresponding component. The list supports filtering by cardholder, creation date and card type. The single-card selector defaults to on. The demos differ from production, where the guide gives Custom accounts without Stripe Dashboard access as an example requiring no user authentication.
- Turn on `showSpendControls` to display the spending controls tab, which defaults to hidden. Editing additionally requires the v1 component feature `spend_control_management=true` or, with private-preview Account Sessions v2 access, the top-level scope `scopes.manage_issuing_spending_controls` set to `enabled`.
- To display virtual-card PANs and CVVs or CVCs in Stripe-hosted iframes, implement a server-side ephemeral-key exchange and an asynchronous callback. On card load or selection, Stripe generates a nonce. Map the callback’s `issuingCard` to the JSON request’s `card_id` and send `nonce`. Return `issuingCard`, `nonce` and `ephemeralKeySecret` from the callback. A valid key makes the `Show numbers` button appear. Sensitive card data stays off the platform’s servers.

November 7, 2026 documented the v1 `spend_control_management=true` feature for editing (lines 85–105). December 29, 2026 retains it and adds private-preview Account Sessions v2 with the top-level `manage_issuing_spending_controls` scope set to `enabled`. The v2 example posts to `/v2/core/account_sessions` using `2026-12-16.preview` (lines 85–130). November required a Card ID and nonce and illustrated URL-encoded parsing with `2026-10-28.endive` (lines 120–157). December explicitly requires JSON containing `card_id` and `nonce` and illustrates `express.json()` with `2026-12-16.endive` (lines 145–181). The callback contract remains unchanged (November lines 159–184, December lines 183–208). The examples establish neither a mandatory API version upgrade nor general v2 availability.

Evidence — [[raw/stripe-issuing-connect-embedded-components-2026-12-29|Embed Issuing card management into your website, December 29]] · December 29, 2026, lines 9–29 for admin scope and setup, 31–83 for component behavior and configuration, 85–130 for spending controls and Account Sessions, and 132–208 for sensitive data display, key exchange and callback.

## Related

[[stripe]] · [[stripe-issuing]]

## Raw Sources

- [[raw/stripe-issuing-connect-embedded-components-2026-12-29|December 29, 2026 · Embed Issuing card management into your website]]

- [[raw/stripe-issuing-connect-embedded-components-2026-11-07|Previous November 7 capture for comparison]]

