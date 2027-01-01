---
title: "Stripe Issuing"
type: concept
category: technology
tags: [stripe, issuing, cards, cardholders, authorizations, transactions, disputes]
---

## Overview

Stripe Issuing provides physical and virtual cards for cardholders. The API has separate resources for the issued card, authorization decisions, transactions and Issuing disputes. See [[stripe]] and the dated API references below.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia reference. Four Issuing and Treasury Account Session Create component controls.

## Cardholders and cards

- [[source-stripe-api-issuing-cardholders-create]] — November 2026 API reference for Cardholder creation, program-dependent type and review requirements.

- [[source-stripe-api-issuing-cardholders-object]] — November 2026 API object reference for Cardholder authorization status, verification and spending controls.

Cardholder status governs authorizations across attached cards. An active Cardholder’s attached-card authorizations can still be blocked pending identity verification. The separate `blocked` Cardholder status is irreversible.

- [[source-stripe-api-issuing-cards]] — November 2026 API family for card operations and lifecycle events.

- [[source-stripe-api-issuing-cards-create]] — November 2026 API reference for creating a physical or virtual Card, activation limits and replacements.

- [[source-stripe-api-issuing-cards-object]] — November 2026 Card schema, permanent cancellation, replacement and virtual credential scope.

Card status is separate from Cardholder status. A Card can be prevented from activating by past-due Cardholder requirements, and Card cancellation is permanent.

- [[raw/stripe-api-issuing-cardholders-list-2026-11-07]] — List Issuing Cardholders and follow the Cardholder object status reference.

- [[raw/stripe-api-issuing-cards-list-2026-11-07]] — List issued cards under the Issuing Card API.

- [[raw/stripe-api-issuing-cardholders-2026-11-07]] — Issuing Cardholders operation and event map.

- [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation|September 2024 Acacia Issuing shipping validation]] — Dated physical Card shipping address validation default and `submitted` response enum addition.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components|January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia changelog for the Issuing and Treasury embedded component Create inputs.

- [[source-stripe-api-issuing-cards-create#August 2025 Basil Issuing virtual card expiration|August 2025 Basil Issuing virtual card expiration]] — August 2025 Basil changelog for the two virtual Card expiration inputs and date bounds.

- [[source-stripe-api-issuing-cards-object#November 2025 Clover Issuing fraud warnings|November 2025 Clover Issuing fraud warnings]] — The dated note distinguishes Card compromise signals from cardholder reports and Radar detection and scopes the webhook guidance to cardholder reports.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing card presence spending controls|April 2026 Dahlia Issuing card presence spending controls]] — The April 22, 2026 Dahlia release documents Card and Cardholder spending controls based on card presence and distinct Authorization readback.

- [[source-stripe-api-issuing-cardholders-update#July 2026 preview Issuing Cardholder name updates|July 2026 preview Issuing Cardholder name updates]] — July preview Cardholder Update name input for legal name changes or corrections.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded issuing card]] — Embedded issuing card details, Account Session scope and scoped ephemeral keys.

- [[source-stripe-connect-supported-embedded-components-issuing-cards-list#November 2026 Connect embedded Issuing cards list]] — Embedded Issuing list responsibilities and Account Session scope.

## Authorizations and transactions

- [[source-stripe-api-issuing-authorizations-approve]] — November 2026 deprecated authorization approval API and its direct webhook-response replacement route.

- [[source-stripe-api-issuing-authorizations-decline]] — November 2026 deprecated authorization decline API and its direct webhook-response replacement route.

- [[source-stripe-api-issuing-authorizations-object]] — November 2026 object reference for approval, lifecycle status and webhook-only pending-request wording.

Authorization approval and capture are separate: a pending authorization can already be approved and awaiting capture, while a closed authorization may have been declined or captured.

- [[source-stripe-api-issuing-transactions]] — November 2026 API family for issued-card funds movement, receipt events and test helpers.

- [[source-stripe-api-issuing-transactions-object]] — November 2026 API object reference for issuer-side amount signs, currency and optional reconciliation links.

- [[raw/stripe-api-issuing-authorizations-retrieve-2026-11-07]] — Retrieve the Issuing Authorization by ID.

- [[raw/stripe-api-issuing-authorizations-update-2026-11-07]] — Update an Issuing Authorization metadata field.

- [[raw/stripe-api-issuing-authorizations-2026-11-07]] — Authorization family endpoint and sandbox test-helper map.

- [[raw/stripe-api-issuing-transactions-list-2026-11-07]] — List Issuing transactions, with the object reference covering signed amounts and linked resources.

- [[source-stripe-api-issuing-authorizations-list]] — List Issuing authorizations and check the documented filters and pagination.

- [[source-stripe-api-issuing-transactions-object#June 2024 Issuing Transaction purchase details|June 2024 Issuing Transaction purchase details]] — Dated Issuing Transaction fuel quantity field rename and test helper scope.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations|December 2024 Acacia Issuing network fallback authorizations]] — 2024-12-18.acacia changelog for network fallback decisions, reason codes and associated webhooks.
- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing merchant tax ID|December 2024 Acacia Issuing merchant tax ID]] — 2024-12-18.acacia changelog for merchant tax ID fields and the Authorization population scope.

- [[source-stripe-api-issuing-authorizations-object#September 2025 Clover Issuing authorization risk levels|September 2025 Clover Issuing authorization risk levels]] — The September 30, 2025 Clover release maps legacy `high` to different readback values for merchant-dispute risk and card-testing risk.

- [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|May 2026 preview Issuing Settlement Mastercard network]] — May 2026 preview Issuing Settlement Mastercard readback, externally funded program scope and enum parser compatibility.

- [[source-stripe-data-query-issuing-data#November 2026 Stripe Issuing data queries]] — November 2026 Sigma and Data Pipeline table joins, Connect prefixes, absent analytical fields and SQL fixture limits.

## Disputes

- [[source-stripe-api-issuing-dispute-submit]] — November 2026 API reference for submission to the network and reason-specific evidence validation.

- [[source-stripe-api-issuing-disputes]] — November 2026 API family for issuer-side disputes and separate submission, closure and funds events.

Issuing Dispute creation produces an unsubmitted dispute. Stripe checks for required evidence when the dispute is submitted to the network.

- [[source-stripe-api-issuing-disputes-object]] — November 2026 API object reference for issuer evidence, statuses and expandable balance transactions.

- [[raw/stripe-api-issuing-disputes-list-2026-11-07]] — List issuer-side disputes. The raw supplies transaction, status and cursor locators.

## Testing and shipping

- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — November 2026 API reference for test authorization capture and the multi-capture option.
- [[source-stripe-api-issuing-authorizations-test-mode-create]] — November 2026 API reference for simulating an authorization and controlling its test inputs.
- [[source-stripe-api-issuing-cards#Test-mode shipping helpers]] — November 2026 route map for simulated shipping actions.

- [[raw/stripe-api-issuing-cards-test-mode-submit-2026-11-07]] — Submit a test-mode card shipment. Requires `2024-09-30.acacia` or later. The fixture shows separate shipping and Card status.

- [[raw/stripe-api-issuing-authorizations-test-mode-expire-2026-11-07]] — Expire a test-mode Issuing Authorization. See the fixture for the illustrated authorization status.

- [[raw/stripe-api-issuing-authorizations-test-mode-reverse-2026-11-07]] — Reverse a test-mode Issuing Authorization, with an optional minor-unit amount.

- [[raw/stripe-api-issuing-authorizations-respond-to-fraud-challenges-2026-11-07]] — Respond to an Issuing fraud challenge in test mode.

- [[raw/stripe-api-issuing-cards-test-mode-deliver-2026-11-07]] — Deliver a test-mode card shipment.

- [[raw/stripe-api-issuing-cards-test-mode-fail-2026-11-07]] — Simulate failed shipping. The documentation prose and fixture use different status strings.

- [[raw/stripe-api-issuing-cards-test-mode-ship-2026-11-07]] — Ship a test-mode card. Inspect the dated example and response shipping field.

- [[source-stripe-api-issuing-cards#August 2022 physical Issuing Card shipping test helpers|August 2022 physical Issuing Card shipping test helpers]] — Dated physical Card shipping transition and test helper launch.

- [[source-stripe-api-issuing-authorizations-test-mode-create#November 2024 Acacia test-mode authorization amounts|November 2024 Acacia test-mode authorization amounts]] — 2024-11-20.acacia changelog for the test authorization amount and merchant-currency inputs.

- [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|May 2026 preview Issuing Settlement Mastercard network]] — The May 2026 preview note mentions test-mode settlements and its link points to test Authorization Create.

## Funding

- [[source-stripe-api-issuing-funding-instructions]] — November 2026 API family for reusable bank-transfer instructions and the test-mode top-up route.

## Physical cards and personalization

- [[source-stripe-api-issuing-personalization-designs]] — November 2026 API family for design and bundle relationships, review events and separate test helpers.

- [[source-stripe-api-issuing-personalization-designs-object]] — November 2026 API object reference for artwork, design review and fulfillment states.

A personalization design in `review` can be used to create cards. Those cards fulfill only after the design becomes active.

- [[source-stripe-api-issuing-physical-bundles-object]] — November 2026 API object reference for bundle features, inventory responsibility and fulfillment states.

- [[raw/stripe-api-issuing-personalization-designs-list-2026-11-07]] — List Issuing Personalization Designs.

- [[raw/stripe-api-issuing-physical-bundles-list-2026-11-07]] — List Physical Bundles. Check the dated endpoint and the conflicting return description.

- [[raw/stripe-api-issuing-personalization-designs-reject-testmode-2026-11-07]] — Reject a test-mode design. The required `rejection_reasons` input is documented at raw lines 49–55.

- [[raw/stripe-issuing-cards-physical-create-design-2026-11-07]] — Physical card creation design guide with Dashboard and API variant routes.

- [[source-stripe-api-issuing-cards-object#September 2025 Clover Issuing Card second line|September 2025 Clover Issuing Card second line]] — The September 30, 2025 Clover note adds the Card’s second printed line beneath the holder name, subject to the Physical Bundle’s capabilities.

## Wallet tokens

- [[source-stripe-api-issuing-tokens]] — November 2026 API family for issuer-managed digital-wallet tokens, read and update routes, and event triggers.
- [[source-stripe-api-issuing-tokens-object]] — November 2026 API object reference for wallet token status and time-limited network data.

- [[raw/stripe-api-issuing-tokens-list-2026-11-07]] — List Issuing wallet tokens by card with date, status and cursors.
