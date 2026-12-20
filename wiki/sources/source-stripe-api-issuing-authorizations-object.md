---
title: "Stripe Issuing — Authorization object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/object"
raw_files:
  - "stripe-issuing-purchases-enriched-merchant-data-2026-11-07.md"
  - "stripe-issuing-controls-radar-stripes-risk-score-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-fraud-risk-assessments-for-issuing-authorizations-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-risk-levels-issuing-authorizations-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-issuing-authorizations-expired-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-issuing-json-webhook-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-new-network-fallback-issuing-authorization-reason-code-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-issuing-auths-when-stripe-unavailable-2026-11-07.md"
  - "stripe-changelog-acacia-2024-12-18-issuing-merchant-tax-id-2026-11-07.md"
  - "stripe-api-issuing-authorizations-object-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, webhooks, transactions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference describes `issuing.authorization`. It relates a card authorization to its Card, cardholder, request history, balance transactions and captured transactions where present. `amount` and `currency` use the cardholder's currency. `merchant_amount` and `merchant_currency` use the currency presented at authorization. Both amounts use the respective smallest currency unit and should match unless the currencies differ (raw lines 149–162, 182–204, 218–225 and 257–258).

- [[raw/stripe-changelog-2024-06-20-renames-fuel-attribute-authorization-object-2026-11-07]] — June 2024 archived Issuing Authorization fuel attribute rename.

- [[raw/stripe-changelog-2024-06-20-deprecates-alphanumeric-id-issuing-2026-11-07]] — June 2024 archived Issuing Authorization `alphanumeric_id` deprecation and alternative identifier fields.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing card presence spending controls]] — 2026-04-22.dahlia reference. Dated Card and Cardholder controls and Authorization readback.

- [[raw/stripe-issuing-categories-2026-11-07]] — Dated merchant category directory for merchant_data.category, including miscellaneous.

### December 2024 Acacia Issuing merchant tax ID

The `2024-12-18.acacia` changelog adds `merchant_data.tax_id` for the seller's tax ID. The Authorization prose says the field is populated only for French sellers at that release. Separately, the REST table lists the field on both the Issuing Authorization and [[source-stripe-api-issuing-transactions-object#Links and optional fields|Issuing Transaction]] objects. The Transaction row specifies schema coverage and provides no separate population criteria (changelog raw lines 5–21, 63–70).

### November 2026 enriched merchant data

The November 7, 2026 Stripe guide describes `enriched_merchant_data` on the Authorization for US Issuing users. Stripe enriches data using its US merchant database and says no additional setup is needed to access available enrichment. A matched counterparty ID persists across transactions and locations. Each location has its own ID and geographic coordinates. No returned counterparty ID means no database match and no enrichment. The guide also describes industry hierarchy and contact details. This enrichment is separate from standard network merchant data. Compare timestamps and other fields when the sources disagree, and fall back to the network data if enrichment is missing or inaccurate. [November guide, lines 7–31](../../raw/stripe-issuing-purchases-enriched-merchant-data-2026-11-07.md#L7-L31)

Enrichment may be present in `issuing_authorization.request`, `issuing_authorization.created` and `issuing_authorization.updated`. Sandbox requests provide sample data. If enrichment is absent, check Authorization API setup and event subscriptions. The [[source-stripe-issuing-purchases-authorizations#Request gate, decision, and event delivery|existing event gates]] and [[source-stripe-issuing-purchases-authorizations#Outcomes and declines without a record|declines without a record]] retain their own scope. [November guide, lines 31–35](../../raw/stripe-issuing-purchases-enriched-merchant-data-2026-11-07.md#L31-L35)

## Approval and lifecycle status

| Status | Meaning |
| --- | --- |
| `pending` | Awaiting approval, or approved and awaiting capture. |
| `closed` | Declined or captured through one or more transactions. |
| `expired` | Expired without capture. |
| `reversed` | Reversed by the merchant. |

Read `approved` separately from the lifecycle status. A closed authorization alone does not tell you it was captured. See [[source-stripe-api-issuing-transactions]] for the separate Transaction family and [[source-stripe-api-issuing-authorizations-list]] for List filters (raw lines 161–162 and 239–258).

- [[source-stripe-issuing-purchases-authorizations]] — November 2026 Stripe guide — Issuing authorizations.

### March 2025 Basil Issuing authorization expiry status

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. It changes authorizations that Stripe expires from `reversed` to `expired`. Previously, Stripe expiry and acquiring-business reversal shared `reversed`. The changelog says a reversed authorization cannot be captured and the held funds can be released. A Stripe-expired authorization can still be captured later. The note leaves the late-capture window, eligibility and fund-release timing unspecified (changelog raw lines 9–19, 69–76).

The REST table adds `expired` to both the Issuing Authorization object’s `status` and the List request’s `status` filter. The language tables give separate binding scopes (changelog raw lines 23–65). For the separately dated November filter documentation and its parameter-summary and enum discrepancy, see [[source-stripe-api-issuing-authorizations-list#Status filter|Issuing Authorization List status filter]]. See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

- [[source-stripe-issuing-customer-support]] — November 2026 Stripe guide — Customer support for Issuing and Treasury for platforms.

## Pending request and verification history

The object schema says `pending_request` is non-null only during an `issuing_authorization.request` webhook. The [[source-stripe-api-issuing-authorizations-approve|deprecated Approve response example]] shows the field populated outside that documented webhook scope. That example does not establish general REST availability (object raw lines 233–234, Approve capture lines 123–134). See [[source-stripe-api-events-types#Selection and preview scope]] for the event selection requirement.

`request_history` retains decisions for pending authorization requests and earlier requests if the merchant made an incremental authorization. `fraud_challenges` is nullable and includable with `expand` when declined for fraud risk reasons. `verified_by_fraud_challenge` separately records whether risk checks were bypassed after a prior challenge on a similar high-risk authorization from the same merchant. See the nested parameter links for field-specific details (raw lines 209–210, 236–237 and 260–267).

- [[raw/stripe-changelog-2024-06-20-adds-enum-request-history-reasons-issuing-2026-11-07]] — June 2024 archived Issuing Authorization request_history reason enum.

- [[raw/stripe-changelog-acacia-2024-11-20-issuing-fraud-challenges-2026-11-07]] — 2024-11-20.acacia reference. Two Issuing Authorization fraud challenge evidence fields.

- [[source-stripe-issuing-bridge-stablecoin-cards-hold-details]] — November 2026 Stripe guide — Holds for reserves and fees.

- [[source-stripe-issuing-controls-authorization-rules]] — Dated Radar-enabled Issuing authorization rule guide covering rule lifecycle, evaluation order and sandbox readback.

- [[source-stripe-issuing-controls-fraud-challenges]] — November 2026 Stripe guide — Fraud challenges.

- [[source-stripe-issuing-controls-real-time-authorizations]] — November 2026 Stripe guide — Issuing real-time authorizations.

- [[source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration]] — November 2026 Stripe guide — Migrate to direct webhook response.

- [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves]] — November 2026 Stripe guide — Post-fund your integration with Dynamic Reserves.

- [[source-stripe-issuing-purchases-atm-usage]] — November 2026 Stripe guide — Use cards at automated teller machines (ATMs).

- [[source-stripe-issuing-purchases-authorizations]] — November 2026 Stripe guide — Issuing authorizations.

### March 2025 Basil Issuing authorization JSON response

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. On real-time `issuing_authorization.request` webhook requests, Stripe sends `Accept: application/json` to match the integration's existing JSON response requirement. A webhook handler that cannot respond in JSON might return HTTP 406, which Stripe says is visible in Workbench. A response other than HTTP 200 can cause a real-time authorization to decline (changelog raw lines 9–17, 21–28).

The note calls for updating the webhook endpoint API version and testing the integration, including Connect if used. The release does not specify the decision response body, response deadline, retries or fallback behavior. See the separate [[source-stripe-api-events-types#Selection and preview scope|event selection guidance]] (changelog raw lines 21–28).

- [[source-stripe-issuing-controls-real-time-authorizations-quickstart]] — November 2026 Stripe guide — Set up and manage real-time authorizations.

### December 2024 Acacia Issuing network fallback authorizations

The `2024-12-18.acacia` changelog says an Issuing Authorization is created when the card network responds on Stripe's behalf because Stripe is unavailable. For backward compatibility, `request_history.reason` is `card_active` on network approval and `webhook_error` on network decline. These mappings apply to the documented network fallback (changelog raw lines 5–13, 17–24).

The new authorization triggers `issuing_authorization.created`. Stripe might also send `issuing_authorization.request` depending on the failure mode. The changelog does not specify which failure modes send it or an event order. See the [[source-stripe-api-events-types#Trigger distinctions|v1 event taxonomy]] for general event navigation (changelog raw lines 9–13).

### March 2025 Basil Issuing network fallback reason

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and adds `network_fallback` to the Issuing Authorization object’s `request_history[].reason` enum. This value identifies authorizations handled by the card network when Stripe is unavailable. Stripe calls the addition breaking for integrations that expect a fixed set of values and directs them to accommodate it (changelog raw lines 9–25, 63–70).

The December Acacia section above documents its contemporaneous approval and decline reason mapping and event scope. The March note lists no enum removal or new rule for approval, decline or event delivery. Python, Node.js and Go list the new value in their SDK change tables. Ruby, PHP, Java and .NET are marked unaffected in their binding sections (changelog raw lines 27–59). See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

- [[source-stripe-issuing-controls-real-time-authorizations]] — November 2026 Stripe guide — Issuing real-time authorizations.

### September 2025 Clover Issuing authorization risk levels

The September 30, 2025 Clover note lists `unknown`, `not_assessed`, `low`, `normal`, `elevated`, and `highest` as standard risk levels for Issuing Authorizations. It gives different replacements for `high` in two returned fields. `risk_assessment.merchant_dispute_risk.risk_level` gains `low` and replaces `high` with `highest`. `risk_assessment.card_testing_risk.risk_level` also gains `low`, and Stripe says existing authorizations with `high` in that field now show `elevated`. The note describes readback and gives no changed scoring thresholds or evidence of stored values being rewritten.

The REST and SDK change tables separately add `fraud_disputability_likelihood` and `risk_assessment` inputs to [[source-stripe-api-issuing-authorizations-test-mode-create|test-helper Authorization Create]]. The note gives no exact validation response or live authorization result. The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. See the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] for release navigation.

### November 2025 Clover Issuing fraud risk assessments

The November 17, 2025 Clover release documents generally available `risk_assessment.fraud_risk` on Issuing Authorizations for Radar users. The prose says the assessment is available on Authorization retrieval and can inform approval, decline or monitoring. It gives six `level` values: `elevated`, `highest`, `low`, `normal`, `not_assessed` and `unknown`. The `score` is a float. For Radar preview consumers, the note expands the possible levels, renames `risk_level` to `level` and `fraud_score` to `score`, and changes scores from integers to floats. There is no scoring range, threshold, guarantee of field presence on every Authorization, or observed authorization decision. The September section above covers different risk fields. (November changelog lines 9–28.)

The REST and SDK change tables separately add a `fraud_risk` input to `risk_assessment` on [[source-stripe-api-issuing-authorizations-test-mode-create|test-helper Authorization Create]]. This is a test-mode input, separate from the object readback in the prose. The changelog gives no exact validation response. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. (Lines 32–89.)

See [[source-stripe-radar-issuing#Key Details|Radar for Issuing]] for product context and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]].

- [[source-stripe-issuing-controls-radar]] — November 2026 Stripe guide — Radar.

### November 2026 deprecated Issuing risk score and fraud classification

The November 7, 2026 capture marks the historical [[stripe|Stripe]] Issuing risk score guide deprecated and directs readers to [[source-stripe-issuing-controls-radar|Issuing Radar]]. The legacy guide describes a composite 0–99 score with higher values indicating greater risk and `normal` or `high` categorization. It describes an Issuing-customer beta access path. Its precision, recall, and affected-volume table and portfolio blocking example are directional and intended for backtesting (deprecated guide raw lines 5–28, 45).

The guide describes optional Fraud Classification API feedback on misclassifications and correct assessments. A false positive is a legitimate transaction flagged as high risk, and a false negative is fraud classified outside high risk. The guide says Stripe sends a fraud report to the card networks when a false negative is flagged. It supplies no observed classification response or report timing (deprecated guide raw lines 30–43).

The November 2025 Clover section above covers the later float `score` and named `level` values for the versioned Radar context. The deprecated guide’s score range and two categories belong to its historical capture, alongside separate merchant-dispute and card-testing categories in the September 2025 Clover section. See [[stripe-issuing#Authorizations and transactions]].

## Related

- [[stripe-issuing#Authorizations and transactions]] — Issuing lifecycle.
- [[source-stripe-radar-issuing]] — separate issuer-side risk scoring.

## Raw Sources

- [[raw/stripe-issuing-purchases-enriched-merchant-data-2026-11-07|November 7, 2026 enriched merchant data guide]]
- [[raw/stripe-issuing-controls-radar-stripes-risk-score-2026-11-07|November 2026 deprecated Issuing risk-score guide]]
- [[raw/stripe-changelog-clover-2025-11-17-fraud-risk-assessments-for-issuing-authorizations-2026-11-07|November 17, 2025 Clover Issuing fraud risk assessments changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-risk-levels-issuing-authorizations-2026-11-07|September 30, 2025 Clover Issuing authorization risk levels changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-issuing-authorizations-expired-2026-11-07|March 31, 2025 Basil Issuing Authorization expiry changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-issuing-json-webhook-2026-11-07|March 31, 2025 Basil Issuing real-time authorization JSON response changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-new-network-fallback-issuing-authorization-reason-code-2026-11-07|March 31, 2025 Basil Issuing network fallback reason changelog]]
- [[raw/stripe-changelog-acacia-2024-12-18-issuing-auths-when-stripe-unavailable-2026-11-07|Issuing authorizations during Stripe unavailability, 2024-12-18.acacia]]
- [[raw/stripe-changelog-acacia-2024-12-18-issuing-merchant-tax-id-2026-11-07|Issuing merchant tax ID, 2024-12-18.acacia]]
- [[raw/stripe-api-issuing-authorizations-object-2026-11-07|Issuing Authorization object, captured 2026-11-07]]
