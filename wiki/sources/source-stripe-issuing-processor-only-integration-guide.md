---
title: "Stripe Issuing — Integrate processor-only Issuing"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/processor-only-integration-guide"
raw_files:
  - "stripe-issuing-processor-only-integration-guide-2026-11-07.md"
tags: [stripe, issuing, processor-only, cards, webhooks]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] integration guide requires cardholder KYC before proceeding with [[source-stripe-issuing-processor-only-issuing|processor-only Issuing]]. Each end customer is represented by a Cardholder, which can be the individual or business entity authorized to use the card. The Cardholder Create response supplies the ID used to issue a card. Card Create requires that ID, currency and physical or virtual type. The guide illustrates a USD physical card with US shipping details. See [[stripe-issuing#Cardholders and cards|Cardholders and cards]] for the underlying resources (raw lines 9–46).

## Carrier tracking and activation

Track a physical card using its shipping `tracking_url` or `tracking_number`, or monitor `issuing_card.updated` for `shipping.status` changes. Carrier support for tracking is a prerequisite for the updates. Cards start inactive by default. The guide illustrates activation once the webhook indicates `shipping.status=delivered`, with a separate Card status update. The same API can temporarily deactivate a Card. Only the activation fixture shows a connected-account `Stripe-Account` header, leaving the general request context outside this walkthrough. See [[source-stripe-api-issuing-cards#Card routes and events|Card endpoints]] and [[stripe-issuing#Testing and shipping|shipping references]] (raw lines 48–61).

## Authorization, holds, and clearing

The synchronous `issuing_authorization.request` webhook lets the integrator approve or decline before the transaction completes. The separate authorization-created notification supports handling approved and declined outcomes, including a later network decline after approval, and placing a hold on the cardholder balance. At clearing, the guide uses the transaction-created notification to track finalized spend and update cardholder balances. The clearing record cannot be declined. A transaction can still be disputed. A force capture may lack a linked authorization, and partial capture or over-capture can differ from the authorized amount (raw lines 63–75).

> [!warning] Contradiction
> The guide prints `issuing_authorization.create` and `issuing_transaction.create` for those two notifications. The separately dated [[source-stripe-api-events-types#Selection and preview scope|v1 event catalog]] and [[source-stripe-api-issuing-transactions#Transaction events|Transaction reference]] use `issuing_authorization.created` and `issuing_transaction.created`, respectively. Keep the synchronous event and outcome notifications distinct when reading the [[stripe-issuing#Authorizations and transactions|authorization and transaction references]] (raw lines 63–75).

## Raw Sources

- [[raw/stripe-issuing-processor-only-integration-guide-2026-11-07|November 7, 2026 capture]]
