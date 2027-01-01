---
title: "Stripe Issuing — Create a card"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/create"
raw_files:
  - "stripe-issuing-cards-replacements-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-issuing-cards-shipping-address-business-name-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-issuing-custom-expiration-dates-2026-11-07.md"
  - "stripe-changelog-acacia-2024-09-30-card-shipping-status-submitted-address-validation-2026-11-07.md"
  - "stripe-api-issuing-cards-create-2026-11-07.md"
tags: [stripe, issuing, cards, cardholders, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/cards`. Supply a Cardholder ID, currency and `physical` or `virtual` type. Success returns an Issuing Card. Physical cards are printed and shipped for terminal use. Virtual cards can be used online and are eligible for digital wallets when their wallet requirements are met (raw lines 5–7, 107–122 and 178–180).

- [[source-stripe-issuing-agents-mcp]] — November 2026 Stripe guide — Manage Issuing cards with AI agents.

## Card activation and wallet eligibility

Card status defaults to `inactive`. An inactive Card declines authorizations with `card_inactive`; past-due Cardholder requirements may prevent setting a Card to `active`. See [[source-stripe-api-issuing-cardholders-object]] for Cardholder-level states and decline reasons (raw lines 169–176).

> [!warning] Example and default
> The `2026-10-28.endive` example sets up an individual Cardholder and requests a USD virtual Card without setting status. The non-live response shows an active Card with past-due Cardholder requirements. It also marks Apple Pay and Google Pay ineligible because of missing Cardholder contact. The fixture neither changes the documented default nor establishes authorization or wallet provision (raw lines 9–25, 49–72 and 79–104).

- [[source-stripe-issuing-bridge-stablecoin-cards]] — November 2026 Bridge stablecoin funding for Issuing cards. Apple Pay and Google Pay eligibility is covered separately above.

- [[source-stripe-issuing-cards-virtual]] — November 2026 Stripe guide — Virtual cards with Issuing.

## Replacement and optional fields

When specifying `replacement_for`, use `replacement_reason` to identify why. `damaged` applies to physical Cards only. `lost` and `stolen` require the previous Card to be marked accordingly. `expired` covers passed or imminent expiry. See raw lines 124–167 for custom expiration, lifecycle and spending controls, PIN, personalization and shipping inputs.

- [[source-stripe-api-issuing-personalization-designs-create]] — Create a distinct Personalization Design and review the lookup-key transfer option.

- [[raw/stripe-changelog-acacia-2024-09-30-issuing-address-validation-2026-11-07]] — Separate Acacia archived address validation mode for Issuing physical card shipping.

- [[source-stripe-api-issuing-cards-object#September 2025 Clover Issuing Card second line]] — 2025-09-30.clover reference. Dated optional physical card second-line text and bundle requirement.

- [[source-stripe-api-issuing-cards-object#March 2026 Dahlia Issuing Card lifecycle controls]] — 2026-03-25.dahlia reference. Dated Issuing lifecycle trigger and card creation limits.

- [[source-stripe-api-issuing-cards-object#November 2026 Issuing payment-count lifecycle controls]] — November 2026 Stripe guide — Issuing lifecycle controls.

### November 2026 Issuing card replacements

The November 7, 2026 replacement guide describes expiry and damage replacements retaining the original card number. Lost or stolen replacements get a new number and require cancellation of the original before the replacement is created. Every replacement gets a new expiration date and security code and needs activation before use. For expiry or damage, the original can remain usable until activation only while it is still unexpired and sufficiently undamaged. Activating the replacement cancels the original if it was still uncanceled. Stripe does not automatically replace expiring cards. The card program operator is responsible for identifying cards approaching expiry, canceling them and creating replacements (replacement guide raw lines 9–51).

The guide says original authorizations migrate to the replacement but can still clear on the original. Card-on-file updating applies to many programs and can support recurring and stored payments after expiration or damage. Stripe says it does not provide merchants the replacement number, expiry or security code if the original is marked lost or stolen. The guide leaves program coverage and clearance conditions unspecified. See [[source-stripe-api-issuing-cards-object#Card activation and cancellation|Card activation and cancellation]] for the separate object status and links (replacement guide raw lines 49–63).

### September 2024 Acacia Issuing shipping validation

The `2024-09-30.acacia` changelog sets `validation_and_normalization` as the default for physical Issuing Card shipping addresses. It describes the default change as breaking and says addresses deemed likely undeliverable generate an error. The note does not give the request field path, previous default or error shape (Changelog raw lines 5–17 and 57–64).

The REST change table separately adds `submitted` to the Issuing Card's `shipping.status` enum to indicate submission for shipping. The note leaves the sequence and transition prerequisites unspecified. SDK change tables list no binding change, with package upgrade instructions given separately (Changelog raw lines 19–53 and 68–141). See [[source-stripe-api-issuing-cards-object|Issuing Card object]] for the separate response reference.

- [[source-stripe-issuing-cards-physical-address-validation]] — November 2026 Stripe guide — Physical cards address validation.

- [[source-stripe-issuing-cards-physical-ship-cards]] — November 2026 Stripe guide — Ship cards.

### August 2025 Basil Issuing virtual card expiration

The August 27, 2025 Basil changelog adds `exp_month` and `exp_year` when creating an Issuing virtual card. The custom date must be at least one month ahead and less than five years ahead. The REST row labels the operation Create, while its link points to Card Update. The prose confirms Create and supplies no Update behavior. The direct header is `Stripe-Version: 2025-08-27.basil`. The note gives no date-rounding, partial-input, default or validation-error details. (Changelog raw lines 9–21 and 65–72.)

The SDK table links also point to Update, though the named types are Create or generic parameter bindings. PHP lists no SDK change, separately from package upgrade guidance. (Changelog raw lines 23–61 and 98–105.)

### July 2026 Dahlia Issuing shipping business name

The July 29, 2026 changelog adds optional `shipping.business_name` to Issuing Card Create and Update. The name can be up to 50 characters. When supplied and supported by the shipping configuration, it prints on the shipping label with the cardholder’s address. The REST table lists the Create and Update inputs and the Issuing Card response. See the [[source-stripe-api-issuing-cards-object#Overview|Issuing Card object]] for the separate object reference. Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. (Changelog raw lines 9–25 and 69–78.)

The changelog prose also mentions related Issuing Authorization, Treasury Transaction and Treasury TransactionEntry readback. Its REST table only maps Issuing Card surfaces and gives no field paths for those related objects. The capture leaves supported shipping configurations, validation errors, shipment cutoff and delivery outcomes unspecified. (Changelog raw lines 9–25.)

- [[source-stripe-issuing-cards-physical-ship-cards]] — November 2026 Stripe guide — Ship cards.

## Related

- [[source-stripe-api-issuing-cardholders-create]] — create the associated Cardholder.
- [[source-stripe-api-issuing-cards-object]] — status and replacement fields on the Card.
- [[source-stripe-radar-issuing]] — issuer-side authorization scoring.
- [[stripe-issuing#Cardholders and cards]] — card and cardholder scope.

## Raw Sources

- [[raw/stripe-issuing-cards-replacements-2026-11-07|November 7, 2026 replacement behavior guide]]
- [[raw/stripe-changelog-dahlia-2026-07-29-issuing-cards-shipping-address-business-name-2026-11-07|July 29, 2026 Dahlia Issuing shipping business name changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-issuing-custom-expiration-dates-2026-11-07|August 27, 2025 Basil Issuing virtual card expiration changelog]]
- [[raw/stripe-changelog-acacia-2024-09-30-card-shipping-status-submitted-address-validation-2026-11-07|Issuing physical Card shipping validation and submitted status, API 2024-09-30.acacia]]
- [[raw/stripe-api-issuing-cards-create-2026-11-07|Create an Issuing Card, captured 2026-11-07]]
