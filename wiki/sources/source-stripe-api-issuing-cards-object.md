---
title: "Stripe Issuing — Card object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/cards/object"
raw_files:
  - "stripe-api-issuing-cards-object-2026-12-29.md"
  - "stripe-issuing-controls-lifecycle-controls-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-issuing-card-lifecycle-controls-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-fulfillment-error-to-issuing-card-cancellation-and-replacement-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-issuing-card-presence-spending-control-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-issuing-fraud-warnings-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-issuing-card-second-line-2026-11-07.md"
  - "stripe-api-issuing-cards-object-2026-11-07.md"
tags: [stripe, issuing, cards, api, cardholders, shipping]
---

## December 29, 2026 · The Card object

If `latest_fraud_warning` is non-null on an Issuing Card, Stripe advises canceling and reissuing the card to reduce fraud risk. Stripe may remove the warning if the cardholder confirms the activity is legitimate.

- Cancellation is permanent. A canceled Card declines authorizations with `card_canceled`.
- Treat `livemode` as a live-mode indicator. A value of `false` includes sandbox objects.

On November 7, 2026, Stripe advised cancellation and reissue for a non-null `latest_fraud_warning` and described `livemode` as false in test mode (lines 258–259 and 264–265). On December 29, 2026, Stripe retained that advice, added the possibility of warning removal after cardholder confirmation of legitimate activity, and explicitly described `livemode` as false for all non-live objects, including sandbox objects (lines 258–259 and 264–265). The `design_rejected` change only redirects the partner guidelines link (both captures, lines 225–226).

Evidence — [[raw/stripe-api-issuing-cards-object-2026-12-29|The Card object, December 29]] · Attributes, lines 258–265 and 309–319

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.card`, a physical or virtual Card associated with an Issuing Cardholder. The reference lists USD cards in the US, EUR in the EU and GBP in the UK. The Card's spending controls, lifecycle status and shipping details are distinct from the Cardholder's fields (raw lines 211–244 and 300–331).

- [[source-stripe-api-issuing-cards#August 2022 physical Issuing Card shipping test helpers]] — 2022-08-01 reference. August 2022 test-mode physical Issuing shipping status endpoints.

- [[source-stripe-api-issuing-cards-create#July 2026 Dahlia Issuing shipping business name]] — 2026-07-29.dahlia reference. Dated Issuing Card shipping address business name input and readback.

### April 2026 Dahlia Issuing card presence spending controls

The April 22, 2026 Dahlia changelog adds Issuing spending controls that can allow or block authorizations based on card presence. The REST table lists `spending_controls.allowed_card_presences` and `spending_controls.blocked_card_presences` on Card and Cardholder Create and Update requests and on the two returned objects. The [[source-stripe-api-issuing-authorizations-object#Overview|Issuing Authorization]] object separately adds `card_presence`, which shows the assessed presence so integrations can understand which authorizations these controls will decline.

The Go and .NET rows list the fields for both objects and their Create-linked bindings. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The note leaves the accepted values, card-presence classification, rule precedence, and decline payload unspecified. See [[stripe-issuing#Cardholders and cards|Issuing Cardholders and cards]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[source-stripe-issuing-controls-spending-controls]] — November 2026 Stripe guide — Issuing spending controls.

## Card activation and cancellation

Card `status` defaults to `inactive`, which declines authorizations with `card_inactive`. An active Card can approve authorizations, but past-due Cardholder requirements may prevent activation. `canceled` is permanent and declines authorizations with `card_canceled`. See [[source-stripe-api-issuing-cardholders-object]] for the separate Cardholder states (raw lines 309–319).

A non-null `latest_fraud_warning` is Stripe's assessment that the card details may have been compromised. The reference advises canceling and reissuing the Card. `replaced_by` points to the latest replacement and `replacement_for` points to the prior Card. The `damaged` and `fulfillment_error` replacement reasons apply to physical cards, while `lost` and `stolen` require the replaced Card to be marked accordingly (raw lines 258–262 and 273–298).

- [[raw/stripe-changelog-2022-08-01-adds-design-rejected-value-cards-2026-11-07]] — 2022-08-01 archived Stripe API reference. Historical Card design-rejected enum.

- [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation]] — 2024-09-30.acacia reference. Acacia physical Issuing shipping validation default and submitted enum.

- [[source-stripe-api-issuing-cards-create#November 2026 Issuing card replacements]] — November 2026 Stripe guide — Replacement cards.

- [[source-stripe-issuing-connect-cardholders-and-cards]] — November 2026 Stripe guide — Connected accounts, cardholders, and cards.

### November 2025 Clover Issuing fraud warnings

The November 17, 2025 Clover changelog adds `latest_fraud_warning` to the Issuing Card object to signal possible compromise, including a cardholder report. Stripe recommends monitoring a populated value and using it to inform issuer cancellation and reissue. The note gives no warning-value schema, evidence of confirmed fraud, or automatic Card status change. (November changelog lines 9–13 and 21–25.)

The note directs integrations to `issuing_card.updated` for warning changes resulting from cardholder reports. Radar can separately update the field when Stripe detects a possible compromise. The note gives no equivalent event rule for Radar-origin updates and no delivery guarantee. REST and seven SDK tables show the Card object field. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. (Lines 15–17 and 21–78.)

See [[source-stripe-api-issuing-cards#Card routes and events|Issuing Card routes and events]], [[source-stripe-api-issuing-authorizations-object#November 2025 Clover Issuing fraud risk assessments|the separate Authorization assessment]], and [[source-stripe-api-changelog#Named release families and preview companions|Clover release navigation]].

- [[source-stripe-issuing-controls-radar]] — November 2026 Stripe guide — Radar.

### March 2026 Dahlia Issuing Card lifecycle controls

The March 25, 2026 Dahlia changelog says to set `lifecycle_controls.cancel_after.payment_count` when [[source-stripe-api-issuing-cards-create#Replacement and optional fields|creating a virtual Issuing Card]]. Stripe automatically cancels the card at the configured number of non-zero payment authorizations and transactions. Penny authorizations count. Non-payment actions, such as authorization advice, do not count.

The REST and SDK change tables list `lifecycle_controls` on the Issuing Card object. The Create instruction comes from the prose. The direct REST upgrade uses `Stripe-Version: 2026-03-25.dahlia`. The release leaves the allowed count range, authorization and transaction pairing, Update support, cancellation timing, and event behavior unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### November 2026 Issuing payment-count lifecycle controls

The separately dated November 7, 2026 [[stripe|Stripe]] guide describes usage-based cancellation for a virtual card. Set `lifecycle_controls.cancel_after.payment_count` when [[source-stripe-api-issuing-cards-create#Replacement and optional fields|creating the card]]. Reaching the count sets Card status to `canceled` and causes future authorization requests to decline (lifecycle guide raw lines 7–13).

The guide counts approvals **over USD 1** at authorization, amounts **at or below USD 1** when captured into transactions, and force posts without a prior authorization. Declined authorizations do not count. Uncaptured authorizations at or below USD 1 do not count toward the payment total, and the guide allows only up to the configured `payment_count` of those uncaptured authorizations. The single-use scenarios illustrate the second uncaptured USD 1 authorization declining and a captured USD 1 authorization counting after funds transfer (lifecycle guide raw lines 15–28 and 45–74).

The guide’s post-cancellation example still processes a force post under network rules, transfers funds, and says a dispute might be needed because the single-use card then has two payments. See [[stripe-issuing#Cardholders and cards]] and [[stripe-issuing#Disputes]]. The March 2026 Dahlia changelog above gives the release’s broader penny-authorization wording. The November guide supplies more specific USD counting examples, and the captures leave any intervening behavior change unspecified (lifecycle guide raw lines 75–79 and March changelog discussion above).

### April 2026 Dahlia Issuing Card fulfillment failure

The April 22, 2026 Dahlia changelog adds `fulfillment_error` to the Issuing Card object’s `cancellation_reason` and `replacement_reason` enums. Its [[source-stripe-api-issuing-cards-retrieve#Related|Retrieve a Card]] example applies when a physical card was canceled and reissued because of fulfillment issues. The prose calls the returned value a status, while the REST change table places it on the two reason fields. Integrations that read those fields should handle the new enum value.

Python, PHP, Node.js, and Go list the reason additions. The change tables mark Ruby, Java, and .NET unaffected. The direct REST upgrade uses `Stripe-Version: 2026-04-22.dahlia`. The release leaves a separate lifecycle state, request-side acceptance, per-card response placement, and reissue automation unspecified. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[raw/stripe-changelog-dahlia-2026-07-29-adds-correos-as-an-issuing-card-shipping-carrier-in-the-eu-2026-11-07]] — 2026-07-29.dahlia reference. Dated Issuing Card Correos shipping carrier reference.

## Virtual-card credential fields

Full card number and CVC are omitted by default. Both are available only for virtual Cards, only by explicit `expand` on [[source-stripe-api-issuing-cards-retrieve|Retrieve a Card]]. Listing and other endpoints do not expose those fields (raw lines 246–247 and 270–271).

The virtual and physical test fixtures show active Cards with past-due Cardholder requirements and wallet ineligibility. The physical fixture includes a pending shipment and address-validation data, whereas the virtual fixture has no shipping object. These examples do not establish wallet eligibility or shipment and activation outcomes (raw lines 13–89 and 97–209).

- [[source-stripe-issuing-cards-virtual]] — November 2026 Stripe guide — Virtual cards with Issuing.

## September 2025 Clover Issuing Card second line

The September 30, 2025 Clover release says a caller can specify `second_line` when [[source-stripe-api-issuing-cards-create|creating an Issuing Card]]. The text prints beneath the cardholder name on physical cards whose [[source-stripe-api-issuing-physical-bundles-object|Physical Bundle]] permits a second line.

The REST and SDK change tables list the addition on the Issuing Card object only. Creation usage is described in the prose, with no exact Create request path in the tables. The release does not list qualifying bundles, text-validation rules, rejection behavior, or a fulfillment example. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`.

## Related

- [[stripe-issuing#Cardholders and cards]] — Issuing lifecycle.
- [[source-stripe-api-issuing-cards-create]] and [[source-stripe-api-issuing-cards-update]] — create and update contracts.
- [[source-stripe-api-cards-object]] — separate generic Cards API object.
- [[source-stripe-radar-issuing]] — separate authorization evaluation.

## Raw Sources

- [[raw/stripe-api-issuing-cards-object-2026-12-29|December 29, 2026 · The Card object]]

- [[raw/stripe-issuing-controls-lifecycle-controls-2026-11-07|November 2026 Issuing lifecycle controls guide]]
- [[raw/stripe-changelog-dahlia-2026-03-25-issuing-card-lifecycle-controls-2026-11-07|March 2026 Dahlia Issuing Card lifecycle controls changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-fulfillment-error-to-issuing-card-cancellation-and-replacement-2026-11-07|April 2026 Dahlia Issuing Card fulfillment failure changelog]]
- [[raw/stripe-changelog-dahlia-2026-04-22-issuing-card-presence-spending-control-2026-11-07|April 2026 Dahlia Issuing card presence spending controls changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-issuing-fraud-warnings-2026-11-07|November 17, 2025 Clover Issuing fraud warnings changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-issuing-card-second-line-2026-11-07|September 30, 2025 Clover Issuing Card second line changelog]]
- [[raw/stripe-api-issuing-cards-object-2026-11-07|Issuing Card object, captured 2026-11-07]]
