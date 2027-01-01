---
title: "Stripe Terminal Gift Cards"
type: concept
category: technology
tags: [stripe, terminal, gift-cards, closed-loop, readers]
---

## Overview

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

- [[source-stripe-api-terminal-readers-activate-gift-card]] — Activate Gift Card API capture.

- [[source-stripe-api-terminal-readers-cashout-gift-card]] — Gift Card Cashout API capture.

- [[source-stripe-api-terminal-readers-check-gift-card-balance]] — Gift Card Balance Check API capture.

- [[source-stripe-api-terminal-readers-reload-gift-card]] — Reload Gift Card API capture.
