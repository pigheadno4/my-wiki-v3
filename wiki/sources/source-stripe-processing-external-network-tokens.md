---
title: "Stripe — Processing external network tokens"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-network-tokens]
canonical_url: "https://docs.stripe.com/processing-external-network-tokens"
raw_files:
  - "stripe-processing-external-network-tokens-2026-12-29.md"
---

## December 29, 2026 · Processing external network tokens

Stripe documents how server integrations with an external network token vault can process Visa and Mastercard payments and save tokens for future use. The Stripe account needs raw card data API access even when the integration sends only a token and the card’s last four digits.

- Request access through Stripe Support for American Express or Discover. The validation table lists non-Visa and non-Mastercard tokens as a 400 error. The examples use `2026-12-16.preview`.
- For a one-time payment, submit token details when creating the PaymentIntent with `confirm=true`. Supply the token’s own number and expiration. Use the underlying card’s expiration for display, falling back to the token’s expiration if necessary. Supply the card’s `last4` if omitting its number. Sending both card fields fails with `invalid_request_error`.
- Visa and Mastercard require fresh cryptograms for on-session payments and first recurring use. Subsequent transactions with a network transaction ID omit the cryptogram. Stripe reports inconsistent network enforcement and recommends following these rules. Use Visa ECI `05`, `06` or `07` with a cryptogram and omit ECI for Mastercard.
- To save a token without charging the customer, confirm a SetupIntent with the Customer ID and include a cryptogram when on session. Creation with `confirm=false` is also allowed, with validation at confirmation. A PaymentIntent with `setup_future_usage` or direct PaymentMethod creation also supports reuse. The Payment Methods API accepts no cryptograms. Supply them at Intent confirmation. A changed token number requires a new PaymentMethod.
- Providing full underlying card details alongside a same-brand token enables card-number fallback. Stripe automatically retries only a limited set of decline codes without Adaptive Acceptance. Check `payment_method_details.card.network_token.used` on the charge to see whether Stripe used the token.
- The standard Visa and Mastercard sandbox tokens accept previously submitted cryptograms and require one unless `off_session=true`. A missing required cryptogram produces `do_not_honor`. These tests cannot fully simulate subsequent transactions.

Evidence — [[raw/stripe-processing-external-network-tokens-2026-12-29|Processing external network tokens, December 29]] · Lines 7–38 cover network access, server prerequisites and one-time confirmation. Lines 41–73 cover card and token fields, response differences, ECI and cryptogram rules. Lines 75–97 cover sandbox behavior and 3DS testing. Lines 99–218 cover SetupIntents and inspecting `latest_attempt`. Lines 220–317 cover reusable PaymentMethods, retries and updates. Lines 319–377 cover validation and soft declines. Lines 379–424 cover card-number fallback and retry scope.

## Related

[[stripe]] · [[stripe-network-tokens]]

## Raw Sources

- [[raw/stripe-processing-external-network-tokens-2026-12-29|December 29, 2026 · Processing external network tokens]]

