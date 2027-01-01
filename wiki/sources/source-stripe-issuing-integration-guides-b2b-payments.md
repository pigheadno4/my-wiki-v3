---
title: "Stripe Issuing — B2B payments integration guide"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/integration-guides/b2b-payments"
raw_files:
  - "stripe-issuing-integration-guides-b2b-payments-2026-11-07.md"
tags: [stripe, issuing, b2b, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide walks through a US B2B integration in which the business, its employees or contractors use cards to make purchases on the business’s behalf. It starts with a Stripe account and Dashboard activation of Issuing in a sandbox. The Dashboard funding step adds money to the account’s Issuing balance, which the guide describes as reserved for Issuing and separate from earnings, payouts and other Stripe product funds (raw lines 9–28). See [[stripe-issuing#Cardholders and cards|Cardholders and cards]] for the object model.

## Create the Cardholder and activate the Card

The `POST /v1/issuing/cardholders` example uses `type=company` and `status=active` with a display name, contact fields and a US billing address. Stripe returns the Cardholder and sends `issuing_cardholder.created`. Eligibility for a company Cardholder depends on the [[source-stripe-api-issuing-cardholders-create#Cardholder type and program requirements|program]] (raw lines 30–53).

The `POST /v1/issuing/cards` example attaches a USD virtual Card to that Cardholder. The response shows `inactive`, and the guide documents the `issuing_card.created` event. Its update example sets the Card’s `status` to `active`. The guide also says a virtual Card can be activated in the creation call, and a physical Card requires separate activation. It describes shipping physical cards in live mode. See [[source-stripe-api-issuing-cards-create#Card activation and wallet eligibility|Card activation]] for API restrictions (raw lines 55–101).

## Simulate authorization and capture

Generate a test authorization on the Issuing Dashboard page or via [[source-stripe-api-issuing-authorizations-test-mode-create#Amount and test inputs|test authorization Create]], `POST /v1/test_helpers/issuing/authorizations`. The example supplies the Card ID, amount `1000`, `chip` and taxi merchant data. After approval, the illustrated Authorization is `pending` with an empty `transactions` array while it awaits capture (raw lines 110–142).

Pass that Authorization ID to `POST /v1/test_helpers/issuing/authorizations/{id}/capture`. The guide says this sandbox sequence creates an Issuing Transaction and changes the Authorization status to `closed`. The walkthrough shows the request and narrates the transition. The separate [[source-stripe-api-issuing-authorizations-test-mode-capture#Capture amount and multiple captures|capture API reference]] covers amount, closing options and multiple captures. See [[stripe-issuing#Testing and shipping|Issuing testing references]] for additional sandbox behavior (raw lines 144–161).

## Raw Sources

- [[raw/stripe-issuing-integration-guides-b2b-payments-2026-11-07|November 7, 2026 capture]]
