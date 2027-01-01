---
title: "Stripe Terminal Gift Cards"
type: concept
category: technology
tags: [stripe, terminal, gift-cards, closed-loop, readers]
---

## Overview

The [[source-stripe-terminal-features-gift-cards#December 29, 2026 · Accept gift card payments|December 29 US private preview guide]] lists SVS and Fiserv ValueLink. It requires a provider relationship, onboarding through an Account Executive and `Stripe-Version: 2026-02-25.preview`. Its activation prerequisite for balance checks conflicts with the SVS description of a successful zero-balance check on an inactive card.

- [[stripe-terminal#In-Person Fundamentals]] — Terminal Reader actions for gift card activation, balance checks, reloads and cashout.

## Reader actions

- [[source-stripe-api-terminal-readers-activate-gift-card|Activate a Gift Card]] — required brand and Reader ID, optional initial balance, and the initiated Reader action.
- [[source-stripe-api-terminal-readers-cashout-gift-card|Cash Out a Gift Card]] — initiates the Reader flow that sets the card balance to zero.
- [[source-stripe-api-terminal-readers-check-gift-card-balance|Check a Gift Card Balance]] — starts a Reader inquiry. The example returns an in-progress action.
- [[source-stripe-api-terminal-readers-reload-gift-card|Reload a Gift Card]] — initiates adding to a balance using the required amount and currency.

## Action results

- [[source-stripe-api-terminal-readers-object#Reader action and Location|Terminal Reader object]] — nullable most recent action and the linked nested action schema.

## Related routes

- [[stripe-terminal-collect-inputs]] — Separate Reader input collection workflow.

## Sources

- [[source-stripe-terminal-features-gift-cards]] — Terminal private preview guide for US SVS gift card reader operations, redemption, Connect settlement and sandbox testing.

> [!warning] Contradiction
> On November 7, 2026, the SVS rules conflicted with the activation instructions on inactive-card balance checks and with the reload example on `previous_balance` (L61–63, L77, L236–259). The [[source-stripe-terminal-features-gift-cards#December 29, 2026 · Accept gift card payments|December 29 guide]] sets `reload.previous_balance` to `null`, resolving the reload discrepancy. Its inactive-card conflict remains. See [[source-stripe-terminal-features-gift-cards]].

- [[source-stripe-api-terminal-readers-activate-gift-card]] — Activate Gift Card API capture.

- [[source-stripe-api-terminal-readers-cashout-gift-card]] — Gift Card Cashout API capture.

- [[source-stripe-api-terminal-readers-check-gift-card-balance]] — Gift Card Balance Check API capture.

- [[source-stripe-api-terminal-readers-reload-gift-card]] — Reload Gift Card API capture.

## December 2026 documentation

- [[source-stripe-terminal-features-gift-cards#December 29, 2026 · Accept gift card payments|Accept gift card payments]] — US Terminal private preview guide for SVS and Fiserv ValueLink gift card reader operations and PaymentIntent redemption with `2026-02-25.preview`.
