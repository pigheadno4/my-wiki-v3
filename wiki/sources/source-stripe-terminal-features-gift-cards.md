---
title: "Stripe — Accept gift card payments with Terminal"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/gift-cards"
raw_files:
  - "stripe-terminal-features-gift-cards-2026-12-29.md"
  - "stripe-terminal-features-gift-cards-2026-11-07.md"
tags: [stripe, terminal-gift-cards]
---

## December 29, 2026 · Accept gift card payments

The December 29, 2026 US private preview guide covers accepting and managing closed-loop magnetic stripe gift cards from SVS and Fiserv ValueLink on swipe-capable Terminal readers. It requires an existing provider relationship, onboarding through an Account Executive and `Stripe-Version: 2026-02-25.preview` on every API request.

- For redemption, include `gift_card` in the PaymentIntent’s `allowed_payment_method_types` and match `process_config[gift_card_brand]` to `svs` or `fiserv_valuelink`. ValueLink cards don’t support PINs. For SVS, set `payment_method_options[gift_card][request_partial_authorization]` to `if_available` and collect any shortfall separately. Redemption settles outside Stripe.
- For activation, balance checks, reloads and cashout, request the reader action, have the cardholder swipe, then poll or await `terminal.reader.action_succeeded` and expand the completed action’s `gift_card_operation`. Set `enable_customer_cancellation` to `true` to allow cancellation on the reader. It defaults to disabled.

> [!warning] Contradiction
> The activation instructions require activation before balance checks, but the SVS rules describe successful zero-balance checks on inactive cards (L61, L86).

On November 7, 2026, the guide listed only SVS, directed readers to Sales for onboarding and showed balances directly on `gift_card_operation`. Its SVS reload example showed a previous balance despite the cashout-only rule (L9–17, L31–38, L63, L127–130, L188–191, L236–259, L302–325). On December 29, 2026, it explicitly requires an existing provider relationship, directs onboarding to an Account Executive, adds Fiserv ValueLink without PIN support and documents optional reader cancellation. Examples now nest balances under `activation`, `balance_check`, `reload` and `cashout`. The guide resolves the SVS reload discrepancy with `reload.previous_balance` set to `null` and reports the pre-cashout value in `cashout.previous_balance` (L9–17, L31–38, L65–82, L136–141, L199–204, L249–271, L314–339).

Evidence — [[raw/stripe-terminal-features-gift-cards-2026-12-29|Accept gift card payments, December 29]] · December 29, 2026 · Eligibility and availability L9–38, provider rules and reader actions L57–86, reload and cashout results L249–271 and L314–339, redemption and partial authorization L361–435.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Terminal guide documented a US-only private preview for accepting and managing third-party closed-loop magnetic stripe gift cards from Stored Value Solutions (SVS). It covered reader operations, PaymentIntent redemption, Connect settlement, sandbox testing and error handling. Redemption settled outside Stripe and moved no funds on Stripe.

## Key takeaways and detail locators

- The guide listed swipe-capable Stripe Reader S700/S710, Stripe Reader T600, BBPOS WisePOS E and Verifone devices. Access requests went to an Account Executive or terminal-gift-cards@stripe.com with the use case, device and integration type, provider, countries and estimated annual volume. Provider onboarding through Sales and `Stripe-Version: 2026-02-25.preview` on every API request were required (L9–19, L28–38).
- Gift card payment methods could neither be attached to a `Customer` nor saved. The Refunds endpoint returned an error for gift card PaymentIntents. Manual refunds required reloading the original card or activating a new one. Operations could be retrieved individually by ID but could not be listed (L40–44).
- The provider and program governed load amounts, balance limits, denominations and expiration. A card past its expiration date could remain usable if the provider honored it. Stripe imposed no separate balance cap. Activation or reload above the provider maximum failed with `invalid_amount` (L46–55, L562–564).
- For activation, balance checks, reloads and cashout, the integration requested a reader action and the cardholder swiped. An initial `in_progress` response indicated pending work. The integration polled the reader or listened for `terminal.reader.action_succeeded`, then retrieved the completed action and expanded its `gift_card_operation`. Omitting the activation `balance` deferred brand-specific validation until after the swipe. Cashout reduced the full remaining balance to zero (L66–138, L140–199, L201–267, L269–333).

> [!warning] Contradiction
> The activation instructions required activation before balance checks (L77), while the SVS rules described successful zero-balance checks on inactive cards and `card_not_activated` for all other operations on inactive cards (L61). The SVS rules also limited `previous_balance` to cashout (L63), while the reload instructions and example included it for an SVS reload (L205–210, L236–259).

- The back end could request a void of an activation, reload or cashout within 24 hours. The provider could reject a void when later activity depended on the operation. Rejection left the original operation in effect (L335–345).
- Redemption used `gift_card` in the PaymentIntent’s `allowed_payment_method_types`, optionally alongside `card_present`. The reader’s `process_payment_intent` collected and confirmed the payment with the brand in `process_config[gift_card_brand]`. The guide described a confirmed gift card payment returning a `PaymentRecord` instead of a `Charge` (L347–413).
- SVS authorized the available balance when the requested amount exceeded it. The guide instructed integrations to set `payment_method_options[gift_card][request_partial_authorization]` to `if_available` for SVS. With the default `never`, insufficient funds caused the payment to fail despite the provider’s authorization behavior. For partial success, the PaymentRecord’s `amount_authorized` was below `amount_requested`, and the remaining amount required a second payment method (L62, L371, L415–455).
- When the connected account held the provider relationship, Connect platforms passed its ID in `on_behalf_of` for all non-payment operations and on the PaymentIntent for redemption. Platforms needing to settle separately used a transfer for funds held on Stripe or managed settlement outside Stripe for externally held funds. The guide directed platforms to Account Debits for gift card usage fees (L457–470).
- Simulated reader testing required provider sandbox credentials and the provider’s own test track2 data. The `present_payment_method` helper made an actual request to the provider sandbox. The guide showed simulated swipes after starting a non-payment operation or processing a redemption PaymentIntent. SVS sandbox `payment_reference` values were not unique per transaction (L64, L472–545).
- The guide called for `terminal.reader.action_succeeded` and `terminal.reader.action_failed` subscriptions. The reader payload included `gift_card` and `gift_card_operation` only when the webhook endpoint was registered with `Stripe-Version: 2026-02-25.preview`. Failed actions exposed `action.failure_code` and `action.failure_message`. Reader connectivity failure produced `connection_error` (L549–560).
- Failed redemption PaymentIntents could include an unnormalized provider `network_decline_code`. Non-payment reader actions used a Stripe-normalized `failure_code` (L566–570). The guide linked to server-driven [simulated reader setup](https://docs.stripe.com/terminal/payments/connect-reader.md?terminal-sdk-platform=server-driven&reader-type=simulated#create-a-simulated-reader), [payment timeouts](https://docs.stripe.com/terminal/payments/collect-card-payment.md?terminal-sdk-platform=server-driven#payment-timeout) and [Terminal webhooks](https://docs.stripe.com/terminal/payments/collect-card-payment.md?terminal-sdk-platform=server-driven#webhooks) (L474, L560, L575).

## Related

- [[stripe]]
- [[stripe-terminal-gift-cards]]

## Raw Sources

- [[raw/stripe-terminal-features-gift-cards-2026-12-29|December 29, 2026 · Accept gift card payments]]

- [[raw/stripe-terminal-features-gift-cards-2026-11-07|terminal/features/gift-cards · 2026-11-07]]
