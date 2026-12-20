---
title: "Stripe Issuing — Fleet integration guide"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/integration-guides/fleet"
raw_files:
  - "stripe-issuing-integration-guides-fleet-2026-11-07.md"
tags: [stripe, issuing, fleet, connect, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] Commercial Fleet guide covers physical and virtual cards for operators of electric and traditional fuel fleets, with point-of-sale controls, expense reconciliation and fleet purchase data. The walkthrough starts with sandbox activation and Connect branding, then represents each fleet operator as a connected business account (raw lines 11–43).

## Connected account and card setup

The US example sets the [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Connect controller]] to no Stripe-hosted Dashboard and application responsibility for fees, payment losses and requirements collection. Create requests `transfers`, `card_issuing` and `us_bank_account_ach_payments`. The compatible account update example requests `transfers` and `card_issuing`. The guide calls for recreation of incompatible accounts. Capability requests precede verification and active capability status. The hosted onboarding option uses an Account Link in the authenticated platform application. The embedded option renders the onboarding component in the platform. The API option collects required account and person information, presents Issuing agreements and records acceptance in the Card Issuing terms hash (raw lines 37–197).

A business customer authorizes an individual driver, such as an employee or contractor, as the Cardholder. The guide’s [[source-stripe-connect-supported-embedded-components-issuing-cards-list#November 2026 Connect embedded Issuing cards list|embedded cards list]] uses the connected account’s Account Session and scoped card, cardholder, dispute and spend-control features. Its preview demo and its production Custom-account authentication example have separate contexts. The embedded text describes Financial Account association. The API prose describes the Issuing balance, and its Card request supplies the Cardholder ID, currency and type. The capture does not show the same funding association in both paths (raw lines 199–286).

The API shows `issuing_cardholder.created` and `issuing_card.created` for the two resource creations, with an inactive virtual Card example. Virtual Card activation can happen during creation. Physical Card activation is separate, and the guide describes shipping physical cards in live mode. See [[stripe-issuing#Cardholders and cards|Cardholders and cards]] for relevant object references (raw lines 250–320).

## Pump authorization and completion

A configured Fleet program uses a fleet-specific card chip to collect driver ID, odometer, fuel type and quantity, and itemized non-fuel purchase data at the pump or point of sale. The guide describes data appearing at authorization and transaction processing. Its diagram shows `issuing_authorization.request` for the real-time decision, approval with a maximum amount, and `issuing_authorization.updated` after fueling with the final amount. Some dispensers support partial authorization. The guide describes a default dispenser hold unless a different partial amount is provided in the request-webhook response (raw lines 330–372).

The sandbox test authorization uses `chip`, Fleet data, an automated fuel dispenser merchant category and `is_amount_controllable=true`. The request’s `amount=100` differs from the illustrated Authorization’s `amount: 10000`. The capture does not explain that fixture difference. The approved Authorization is `pending` with no transactions. The test helper’s `finalize_amount` route simulates fuel completion and updates the pending Authorization amount to `1000` in the example, with `fleet` and `fuel` fields supplied at the request’s top level. The Authorization remains pending after completion (raw lines 349–452).

## Capture and transaction purchase data

The sandbox capture helper takes fields nested under `purchase_details[fleet]` and `purchase_details[fuel]`. The guide says capture closes the Authorization and creates an Issuing Transaction. Its Transaction fixture shows both nested groups, including fleet odometer and breakdown and fuel `quantity_decimal`, unit and unit cost. See [[source-stripe-api-issuing-transactions-object#June 2024 Issuing Transaction purchase details|the dated purchase-details field reference]] and [[stripe-issuing#Authorizations and transactions|Issuing authorization and transaction resources]] (raw lines 454–513).

## Raw Sources

- [[raw/stripe-issuing-integration-guides-fleet-2026-11-07|November 7, 2026 capture]]
