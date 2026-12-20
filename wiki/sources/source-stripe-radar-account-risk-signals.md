---
title: "Stripe — Account Risk Signals"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-03
original_format: webpage
raw_files:
  - "stripe-changelog-endive-2026-09-30-fraudulent-merchant-and-fraudulent-website-account-signals-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-08-26-adds-account-signals-account-evaluations-and-account-activity-apis-in-public-preview-2026-11-07.md"
  - "stripe-radar-account-risk-signals-2026-11-07.md"
  - "stripe-radar-fraudulent-website-2026-11-07.md"
  - "stripe-radar-merchant-delinquency-risk-2026-11-07.md"
  - "stripe-radar-fraudulent-merchant-2026-11-07.md"
  - "stripe-radar-account-risk-signals-2026.md"
  - "stripe-radar-fraudulent-merchant-signal-2026.md"
  - "stripe-radar-merchant-delinquency-signal-2026.md"
  - "stripe-radar-fraudulent-website-signal-2026.md"
tags: [stripe, radar, connect, platforms, account-signals, fraud, delinquency, website]
---

## Summary

The May 10 and November 7, 2026 captures of https://docs.stripe.com/radar/account-risk-signals describe programmatic risk signals for Connect platforms. The overview shows Stripe evaluating connected-account activity and notifying the platform about changes. The individual guides document the event and retrieval behavior for each signal. The May guide lists three signal types. November adds payment delinquency exposure and illustrates the platform retrieving the signal and deciding how to respond.

## Signal types and retrieval

| Signal | Documented scope |
| --- | --- |
| Fraudulent merchant | Risk indicators such as misrepresentation, unauthorized transactions or first-party fraud. Stripe evaluates account activity. |
| Merchant delinquency risk | Financial distress associated with potential unfulfilled orders, disputes, refunds or negative balances. |
| Fraudulent website | On-demand evaluation for deceptive or policy-violating websites, including misleading claims or fake storefronts. |
| Payment delinquency exposure | Added to the November overview. Estimates dollars at risk from potential disputes and refunds if a connected account becomes delinquent. |

November says account signals and account evaluations can be retrieved for up to 90 days after creation. List requests omit account signals created more than 90 days ago. The overview states a retrieval and list boundary. The separate delinquency-risk guide's negative balance lasting more than 90 days describes the risk being assessed. [[raw/stripe-radar-merchant-delinquency-risk-2026-11-07|November delinquency risk detail, lines 8–13]]

## August 2026 preview Account Signals, Evaluations and Activity

The August 26, 2026 changelog introduces three v2 Signals APIs in public preview. Record activity such as login and registration attempts for use in an Account Evaluation. The named `requested_signals` are `user_account_sharing` and `user_multi_accounting`. Stripe describes returning a risk score to inform the integration’s decision and accepting feedback on the action taken to reconcile decisions and improve future evaluations. Stripe sends `v2.signals.account_evaluation.complete` when all pending evaluation signals finish processing. (Changelog raw lines 9–17.)

| Resource | REST operations listed |
| --- | --- |
| Account Activity | Create, Delete, Retrieve |
| Account Evaluation | Create, Retrieve |
| Account Signal | List, Retrieve |

The changelog gives no exact feedback call, payload schema, scoring scale, plan eligibility, deletion effects or event delivery guarantees. Its completion trigger does not establish a common payload or delivery timing across the separately documented signal families below. Direct REST uses `Stripe-Version: 2026-08-26.preview`. See [[stripe-radar#Radar for Platforms|Radar for Platforms]]. (Changelog raw lines 9–35 and 149–160.)

- [[source-stripe-radar-account-risk-signals#September 2026 preview merchant and website Account Signals]] — 2026-09-30.preview reference. Dated Account Signal notification and retrieval scope.

## Notification and platform response

May links to the [Core event-types route for `2026-03-25.preview`](https://docs.stripe.com/api/v2/core/events/event-types.md?api-version=2026-03-25.preview). November links to the [Account Signals API with `api-version=preview`](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=preview). Its diagram shows connected-account payments or disputes feeding Stripe's models, a signal-ready webhook to the platform backend, retrieval by `GET /v2/signals/account_signals/{id}`, and the platform receiving signal level and indicators before deciding whether to review, pause or reject. The notification signals readiness. The November fraudulent merchant and fraudulent website detail guides specify thin events. The separate merchant delinquency risk and payment delinquency exposure guides describe when readiness notifications are sent and leave those event bodies unspecified.

May's Radar for Platforms action table lists raising a review, pausing payouts, pausing payments, rejecting a confirmed fraudulent account, setting reserves and requesting identity verification. November replaces the table with a route to account fraud prevention. That guide retains the six options, qualifies request identity verification on use of Stripe Identity, directs platforms to Stripe Support to reverse rejection, and names Connect Risk Analyst, Administrator or Super Administrator for risk reviews. These are platform decisions. A signal is an input to that decision and leaves confirmed fraud and action execution unverified. [[source-stripe-radar-for-platforms|Radar for Platforms]] · [[raw/stripe-radar-account-fraud-prevention-2026-11-07|November account fraud prevention, lines 102–126, 140–154 and 162–166]]

### September 2026 preview merchant and website Account Signals

The September 30, 2026 preview documents two Signals API account assessments for eligible Radar plans. `fraudulent_merchant` gives a merchant fraud risk level, probability and indicators such as disputes, bank activity, location and owner email patterns. `fraudulent_website` gives a website fraud risk level and a details summary. `v2.signals.account_signal.fraudulent_merchant_ready` and `v2.signals.account_signal.fraudulent_website_ready` fire when their respective signals are computed. The breaking-change prose specifically says the merchant ready event becomes thin and no longer includes detailed signal data (changelog raw lines 9–24).

The REST table adds `identity` to `account_details.data` on AccountActivity and AccountEvaluation Create and objects. It lists `fraudulent_website` on the Evaluation’s `pending_signals`, `requested_signals` and `evaluated_signals`, plus the Create `requested_signals` input. Both signal types appear on the AccountSignal object and its `type` enum and List `type` filter. The table also lists both event types. Its separate payout-method code rows give no associated endpoint or stated relationship to Signals (raw lines 28–50).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.preview` (raw lines 184–191). The note leaves exact plan eligibility, thresholds, complete event bodies and delivery timing unspecified. See [[#August 2026 preview Account Signals, Evaluations and Activity|August API preview]] and the separately dated [[#Fraudulent Merchant Signal Detail|merchant]] and [[#Fraudulent Website Signal Detail|website]] guides for their own request and event details.

## Separately captured November signal details

- **Fraudulent merchant.** The ready event is thin with an empty `data` object. Retrieve the signal using `related_object.id`. The detail guide lists the signal from Radar Standard upward and the returned 0–100 probability only on Plus and Pro. The earlier detailed capture below describes a payload with full details. [[raw/stripe-radar-fraudulent-merchant-2026-11-07|November fraudulent merchant detail, lines 9–24 and 43–51]]
- **Merchant delinquency risk.** The detail names `v2.signals.account_signal.merchant_delinquency_ready`, compared with the earlier v1 event below, and gives an early-access request. [[raw/stripe-radar-merchant-delinquency-risk-2026-11-07|November delinquency risk detail, lines 8–13 and 60–66]]
- **Fraudulent website.** On-demand evaluation uses `POST /v2/signals/account_evaluations`, compared with the earlier Core endpoint below. The individual ready event `v2.signals.account_signal.fraudulent_website_ready` and optional `v2.signals.account_evaluation.complete` for multiple signals are thin. Use `related_object.id` to retrieve the resource. The detail allows sandbox testing on any Radar plan and specifies Plus or Pro with 4,000 monthly requests for live use. [[raw/stripe-radar-fraudulent-website-2026-11-07|November fraudulent website detail, lines 9–26 and 63–73]]
- **Payment delinquency exposure.** The separate guide describes requesting early access and lists `v2.signals.account_signal.payment_delinquency_exposure_ready`. Its conditional monetary estimate is a separate signal from merchant delinquency risk. [[raw/stripe-radar-payment-delinquency-exposure-2026-11-07|November payment delinquency exposure, lines 7–13 and 55–61]]

The overview's diagram and these child guides leave account-specific entitlement and common delivery semantics across signal types unresolved.

## Related Pages

- [[stripe]]
- [[stripe-radar]] — concept page
- [[source-stripe-radar-for-platforms]] — full Radar for Platforms guide (actions, investigation, reject codes)

The three detailed sections compare the May and November 2026 signal guides. Each section describes the request, result and any eligibility conditions stated in its guide.

## Fraudulent Merchant Signal Detail

The May 10 and November 7, 2026 captures of the [fraudulent merchant signal guide](https://docs.stripe.com/radar/fraudulent-merchant) describe the dated contract below.

- [[source-stripe-radar-account-risk-signals#September 2026 preview merchant and website Account Signals]] — 2026-09-30.preview reference. Dated Account Signal notification and retrieval scope.

### November 7, 2026 guide

Stripe automatically evaluates the signal for new or existing connected accounts. Radar Standard and higher include the signal. Plus and Pro can receive the 0–100 `probability` score and `additional_details.indicators`. Both details are absent if the risk level is `unknown`.

| Risk level | November meaning |
| --- | --- |
| `highest` | Approximately 90% probability that the account is fraudulent |
| `elevated` | Approximately 50% probability that the account is fraudulent |
| `normal` | Low probability of fraud |
| `unknown` | Stripe could not determine a risk level |

These are fraudulent-merchant signal probabilities. General Radar account scoring separately estimates platform financial loss from fraud or insolvency. Use the signal as evidence for review and decide on any account action separately.

November’s indicators each carry an `impact` (`decrease`, `neutral`, `slight_increase` or `strong_increase`) and an `explanation`. The dated table uses `geolocation`, includes `other` for a type the API version does not support, and omits May’s `web_presence` row. See the November **Indicators** table for the exact vocabulary.

#### Event and retrieval

Stripe sends `v2.signals.account_signal.fraudulent_merchant_ready` when it creates a signal. The November event is thin with `data: {}`. Use `related_object.id` to fetch that signal. The dated fetch and list samples use `Stripe-Version: 2026-10-28.preview` with `/v2/signals/account_signals`. Fetch appends the signal ID. List filters with `account_details[account]` and the requested type, with `type[0]=fraudulent_merchant` in the example. It returns only the latest signal per requested type. Signals can be retrieved for up to 90 days after creation. List results omit older signals.

Both response examples nest `risk_level`, `probability` and `additional_details.indicators` under `fraudulent_merchant`. The example serializes the score as the JSON string `"53.75"`. The guide describes the 0–100 score range. The example gives the wire representation for that sample.

#### Sandbox

To simulate a signal, the November guide adds a suffix to the connected account’s `business_profile.name`. Stripe creates a signal and sends the same readiness webhook. The supplied fixtures cover `normal`, `elevated` and `highest`, with one suffix active per account, in a sandbox only. See the dated **Test in a sandbox** section for the exact fixture values.

### May 10, 2026 guide

May listed `highest` (approximately 90%), `elevated` (approximately 50%), `normal`, `low` and `not_assessed`. It said each signal returned `risk_level` and a 0–100 `probability`, and described the same readiness event as carrying `risk_level`, `probability` and `indicators`. The May indicator table listed `bank_account`, `business_information_and_account_activity`, `disputes`, `failures`, `geo_location`, `other_related_accounts`, `other_transaction_activity`, `owner_email` and `web_presence`. The paired captures leave any mapping between May’s omitted levels and November’s `unknown` unresolved.

## Merchant Delinquency Risk Signal Detail

The May 10 and November 7, 2026 captures at [Merchant delinquency risk](https://docs.stripe.com/radar/merchant-delinquency-risk) describe a Connect platform retrieving Stripe's latest delinquency evaluation, with a risk level and indicators for the connected account. The November guide defines the prediction as risk of carrying a negative balance for more than 90 days. It gives disputes, refunds and failed payouts as examples of events that can contribute to unrecoverable balances. The 90 days is a prediction horizon. The guide describes an email request for early access. Individual access and whether an account is currently delinquent remain separate.

### November 7, 2026 delinquency guide

- Use the linked [Account Signals API](https://docs.stripe.com/api/v2/signals/account-signals.md?api-version=2026-07-29.preview) reference to retrieve the latest assessment. Listen for `v2.signals.account_signal.merchant_delinquency_ready` when a delinquency signal has been evaluated. This guide specifies notification timing and separate latest-result retrieval. It leaves the event body, retrieval parameters and retention period unspecified.
- Risk levels listed are `highest`, `elevated`, `normal` and `low`. On Radar Plus and Pro the signal also includes a `probability` score from 0 to 100. The separate fraudulent-merchant result list includes `unknown` and omits `low`, and its guide describes a thin-event contract specific to that signal.
- The November delinquency table lists 15 indicators: `account_balance`, `aov`, `charge_concentration`, `dispute_window`, `disputes`, `exposure`, `firmographic`, `lifetime_metrics`, `payment_processing`, `payment_volume`, `payouts`, `refunds`, `related_accounts`, `tenure` and `transfers`. The table retains `related_accounts` and omits May's `duplicates` row. November also omits `not_assessed` from the displayed risk levels. Field deprecation or equivalence to the separate merchant signal is unverified.

The readiness notification reports when evaluation has occurred. The platform can separately choose an appropriate account action using the [Account Fraud Prevention action guide](https://docs.stripe.com/radar/account-fraud-prevention.md#take-action), such as raising a review, pausing payments or setting reserves. See November raw lines 7–25, 27–58 and 60–66, and the separate action guide at lines 113–126.

### May 10, 2026 delinquency guide

May describes broader financial distress that might lead to unrecoverable negative balances from disputes, refunds or failed payouts. The guide links its `2026-03-25.preview` core event reference for latest-result retrieval, and describes `v1.account_signals[delinquency].created` when evaluated. It lists `highest`, `elevated`, `normal`, `low` and `not_assessed`. May includes 16 indicators, adding `duplicates` to the 15 listed above alongside the separate `related_accounts` row. The previous action route led to Radar for Platforms and Account Risk Signals. See May raw lines 6–24 and 26–55.

## Fraudulent Website Signal Detail

The May 10 and November 7, 2026 guides at [the fraudulent website signal URL](https://docs.stripe.com/radar/fraudulent-website) describe an on-demand asynchronous evaluation for an existing connected account or a prospective business. An invalid or unreachable website yields `unknown` and an explanation. Risk values are `low`, `normal`, `elevated`, `highest` and `unknown`. The results include an LLM-generated `details` description.

- [[source-stripe-radar-account-risk-signals#September 2026 preview merchant and website Account Signals]] — 2026-09-30.preview reference. Dated Account Signal notification and retrieval scope.

### November 7, 2026 website guide

- **Access.** Sandbox testing is available with any Radar plan. Live use requires Radar Plus or Pro and is limited to 4,000 requests per month. These are website-specific conditions, distinct from the preview API version used in the samples.
- **Request.** The samples use `POST /v2/signals/account_evaluations` and Stripe API version `2026-10-28.preview`. Request `fraudulent_website` in `requested_signals`. Use `account_details.account` for an existing account. For an evaluation before account creation, use `account_details.data.defaults.profile.business_url`. The business URL is the only required business-data field for that entity-less evaluation. Stripe documents optional additional fields for a more informed assessment.
- **Readiness and retrieval.** Listen for `v2.signals.account_signal.fraudulent_website_ready` when the individual website signal is ready. When multiple signals were requested, Stripe sends `v2.signals.account_evaluation.complete` after all requested results are ready. Both events are thin and their `data` is always `{}`. Use `related_object.id` to fetch the corresponding object. Both object types are retrievable for up to 90 days after creation.
- **Result shape.** The fetched `v2.signals.account_signal` example has its own `id` and `created`, an `account_evaluation` reference, and the `fraudulent_website.risk_level` and `fraudulent_website.details` result. The full `v2.signals.account_evaluation` example has its own evaluation ID, requested and pending signals, and `evaluated_signals.fraudulent_website` with the signal reference, `evaluated_at`, risk level, and details.
- **Sandbox.** Reserved test URLs produce deterministic results without a real crawl. Other URLs in sandbox receive the standard `normal` mock response. The guide shows updating an existing account's business URL using Accounts v1 or v2, or supplying it directly for an entity-less sandbox evaluation. Live mode performs a real evaluation.

See November raw lines 9–59 for access and request samples, lines 61–130 for webhook and result retrieval, including aggregate retrieval at lines 95–121, and lines 132–210 for sandbox tests. The guide links to [[raw/stripe-radar-account-fraud-prevention-2026-11-07|Account Fraud Prevention]] for separate platform actions on existing connected accounts. The evaluation itself returns risk intelligence, including for a prospective business. Platform operators choose any applicable action on an existing connected account through the documented tools.

### May 10, 2026 website guide

The earlier example used `POST /v2/core/account_evaluations` with API version `2026-03-25.preview`, `signals`, and either top-level `account` or `account_data.defaults.profile.business_url`. It described the `v2.core.account_signals.fraudulent_website_ready` event as carrying `risk_level`, `details`, `evaluation_id`, `signal_id` and `evaluated_at`. See May raw lines 10–64. The captures describe these contracts on their respective dates. Interoperability between the samples is unverified.

## Raw Sources

- [[raw/stripe-changelog-endive-2026-09-30-fraudulent-merchant-and-fraudulent-website-account-signals-2026-11-07|September 2026 preview merchant and website Account Signals]]
- [[raw/stripe-changelog-dahlia-2026-08-26-adds-account-signals-account-evaluations-and-account-activity-apis-in-public-preview-2026-11-07|August 26, 2026 public-preview Account Signals, Evaluations and Activity changelog]]
- [[raw/stripe-radar-account-risk-signals-2026-11-07|Account risk signals overview, captured 2026-11-07]] — full 36-line overview with the retrieval boundary and platform decision diagram.
- [[raw/stripe-radar-fraudulent-merchant-2026-11-07|November 7, 2026 fraudulent merchant guide]] — plan-specific details, thin event, fetch/list and sandbox.
- [[raw/stripe-radar-merchant-delinquency-risk-2026-11-07]] — November 7, 2026 full merchant delinquency risk guide
- [[raw/stripe-radar-fraudulent-website-2026-11-07]] — November 7, 2026 full fraudulent website signal guide with request, thin events, retrieval and sandbox tests
- [[raw/stripe-radar-account-risk-signals-2026|Account risk signals overview, captured 2026-05-10]] — full 40-line overview with dated preview routing and action table
- [[raw/stripe-radar-fraudulent-merchant-signal-2026]] — verbatim fraudulent merchant signal detail (risk levels, 9 indicators, webhook)
- [[raw/stripe-radar-merchant-delinquency-signal-2026]] — verbatim merchant delinquency risk signal detail (16 indicators, webhook)
- [[raw/stripe-radar-fraudulent-website-signal-2026]] — verbatim fraudulent website signal detail (on-demand, LLM details, unknown risk level)
