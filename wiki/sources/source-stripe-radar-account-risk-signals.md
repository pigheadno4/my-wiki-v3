---
title: "Stripe — Account Risk Signals"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/fraudulent-merchant"
raw_files:
  - "stripe-radar-merchant-delinquency-risk-2026-12-29.md"
  - "stripe-radar-fraudulent-website-2026-12-29.md"
  - "stripe-radar-fraudulent-merchant-2026-12-29.md"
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

## December 29, 2026 · Merchant delinquency risk

Connect platforms can fetch the merchant delinquency signal identified by a readiness webhook or list the latest signal for a connected account. The December 29, 2026 guide describes requesting early access by email and assessing the risk of a negative balance lasting more than 90 days.

- Verify webhook signatures before processing `v2.signals.account_signal.merchant_delinquency_ready` and follow Stripe’s API key management guidance. This thin event always has `data` set to `{}`. Use its `related_object.id` to fetch `/v2/signals/account_signals/{id}`.
- To retrieve the latest assessment, the list example sends `account_details[account]` and `type[0]=merchant_delinquency` to `/v2/signals/account_signals`. By default, the API returns only the most recent signal per requested type. Both fetch and list examples use `2026-12-16.preview`.
- The assessment includes `risk_level` (`highest`, `elevated`, `normal` or `low`) and explanatory indicators. Radar Plus and Pro also include a 0–100 `probability` score. The examples show indicators under `merchant_delinquency.additional_details.indicators`. After receiving a signal, the platform can use Radar tools to act on the connected account.
- In a sandbox only, append a documented test suffix to the connected account’s `business_profile.name`. Only one suffix can be active per account at a time. Stripe creates the simulated signal and sends the webhook without waiting for a real risk evaluation.

November 7, 2026 named the readiness event when Stripe evaluated a delinquency signal and linked to `2026-07-29.preview` for the latest assessment. December 29, 2026 links to `api-version=preview`, specifies that the thin event’s `data` is always `{}` and directs platforms to verify signatures before processing events. It explains how to fetch the notified signal using `related_object.id` and how to list by account and type for the latest assessment. Listing returns only the most recent signal per requested type by default. Both new examples use `2026-12-16.preview` (November lines 23–25 and 60–66, December lines 23–25 and 60–150). December adds sandbox-only simulation with one active business-name suffix per account (November lines 60–66, December lines 152–173). Both guides retain the email request for early access, the predicted negative balance duration of more than 90 days, four risk levels, 15 indicators and the 0–100 score on Radar Plus and Pro (both lines 7–58). The additions do not establish a changed event payload, a new listing default, a mandatory upgrade or a rollout date.

Evidence — [[raw/stripe-radar-merchant-delinquency-risk-2026-12-29|Merchant delinquency risk, December 29]] · December 29, 2026 lines 7–25 for risk and early access, 27–58 for levels and indicators, 60–101 for signature verification and thin-event retrieval, 103–150 for listing, 152–173 for sandbox testing and 175–177 for platform actions.

## December 29, 2026 · Fraudulent website signal

The December 29, 2026 fraudulent website signal guide requires Radar Pro for live evaluations and allows sandbox testing on any Radar plan. Platforms can request an asynchronous assessment of a business’s website with or without an existing Stripe account and use the risk level and explanation to inform their decisions.

- Request `fraudulent_website` in `requested_signals` through `POST /v2/signals/account_evaluations`. The examples use `2026-12-16.preview`. Supply an accessible account ID in `account_details.account`. Stripe starts at `business_profile.url` for Accounts v1 or `defaults.profile.business_url` for Accounts v2. Without an account, supply `account_details.data.defaults.profile.business_url`. Product description and business names are optional. Stripe uses the registered name when the trading name is absent.
- Stripe’s AI agent examines the website for deception and can consult public information. Most evaluations finish within a few minutes, though some take longer. Verify webhook signatures before processing either thin event. Use `related_object.id` from `v2.signals.account_signal.fraudulent_website_ready` to retrieve the signal or from `v2.signals.account_evaluation.complete` to retrieve the evaluation after all requested signals finish, including a website-only request. The creation response also supplies the evaluation ID. Event IDs and illustrative response IDs cannot substitute for the corresponding resource IDs.
- For a website-only request, `pending_signals` contains `fraudulent_website` while pending and is empty on completion. Read `risk_level` and `additional_details.explanation` under `fraudulent_website` on the signal or `evaluated_signals.fraudulent_website` on the evaluation. An `unknown` result explains why Stripe could not assess the site. Retrieval does not restart evaluation. Each resource is retrievable for up to 180 days from its own creation.
- With a sandbox key, pass a reserved test URL in the direct business data to simulate a risk level. Other URLs return the `normal` mock. These tests cannot establish actual website content or live completion times. Live mode performs a real assessment.
- Radar subscriptions include 10, 40, 100, 300 or 1,000 evaluations per month by tier. Check the country-specific rate for additional live evaluations. The capture shows 110.72 JPY per excess request and quotes monthly subscription prices in USD.

November 7, 2026 allowed Radar Plus or Pro in live mode with a 4,000-request monthly limit. December 29, 2026 requires Pro and describes monthly included evaluations plus country-specific charges for excess requests. Both allow any Radar plan in a sandbox. The omitted cap does not establish unlimited use (November line 11, December lines 11 and 204–218).

Both guides support on-demand evaluation with or without an account. December clarifies account access, the starting URL for Accounts v1 and v2, optional business context and the meaning of each risk level. Request and retrieval examples move from `2026-10-28.preview` to `2026-12-16.preview`. Both result examples move the explanation from `details` to `additional_details.explanation` (November lines 13–59, 73–90 and 95–130, December lines 13–93, 109–128 and 138–159).

November described `v2.signals.account_evaluation.complete` for multiple signals. December explicitly includes website-only requests, adds signature verification and explains pending and completed states. Both use thin events and `related_object.id`. December drops November’s explicit empty `data` statement and extends documented retrieval from 90 to 180 days per resource (November lines 61–70 and 95–121, December lines 95–106 and 133–165).

December retains the sandbox outcomes and shows direct business data without repeating November’s existing-account test steps. It also omits November’s closing reference to Radar actions on connected accounts (November lines 132–214, December lines 167–218). These edits do not establish a rollout date, mandatory version upgrade, changed event body or removal of the earlier testing or response options.

Evidence — [[raw/stripe-radar-fraudulent-website-2026-12-29|Fraudulent website signal, December 29]] · December 29, 2026 lines 9–29 for access, assessment and risk levels, 31–93 for request variants, 95–165 for events, result fields and retrieval windows, 167–202 for sandbox tests and 204–218 for pricing.

## December 29, 2026 · Fraudulent merchant signal

The December 29, 2026 guide limits the fraudulent merchant signal to connected accounts for which the Connect platform or marketplace bears losses. Stripe evaluates eligible accounts automatically after onboarding, and platforms can retrieve stored signals for up to 180 days after creation.

- Radar Standard and higher include `risk_level`. `highest` means at least 90% probability of fraud, `elevated` at least 50%, `normal` low probability and `unknown` an undetermined level. Only Plus and Pro provide the 0–100 `probability` and `additional_details.indicators`. Both are absent for `unknown`, and indicators are available only for `elevated` or `highest`.
- Expect the first signal within a couple of minutes after account creation and completed onboarding. Stripe reassesses activity and creates a new signal only when the assessment changes enough to warrant one. There is no fixed schedule or on-demand evaluation.
- Verify webhook signatures before processing each `v2.signals.account_signal.fraudulent_merchant_ready` notification. Use the thin event’s `related_object.id` to fetch the signal from `/v2/signals/account_signals/{id}`. Neither fetching nor listing triggers evaluation. Both examples use `2026-12-16.preview`.
- The illustrated list request uses `account_details[account]` and `type[0]=fraudulent_merchant`. Use a connected account accessible to the API key in the same sandbox or live environment. The default returns the latest signal per requested type. Set `latest_per_type=false` to include history. Lists still omit signals more than 180 days old. The preview requires `account_details.account` or `account_details.customer` and also supports the optional `created` filter (merchant guide lines 104–118, December preview update S2506 lines 11 and 29–31). The separate `2026-12-16.endive` GA release confirms the same default, history option and age limit (S2473 lines 19–20).
- In a sandbox, use an eligible account and append one test suffix at a time to `business_profile.name` for Accounts v1 or `defaults.profile.doing_business_as` for Accounts v2. Stripe creates the simulated signal and sends the webhook. The platform decides how to respond using Radar tools.

November 7, 2026 described new or existing accounts and a 90-day retrieval window. December 29, 2026 explicitly excludes accounts where Stripe bears losses and extends documented retrieval to 180 days. Both guides omit older signals from lists and illustrate the latest signal per requested type (November lines 11–15, 89–97, December lines 11–15, 104–118). The December `2026-12-16.preview` release clarifies that latest-per-type is the default. Set `latest_per_type=false` for history within 180 days (S2506 lines 11 and 29–31). The separate `2026-12-16.endive` GA release confirms that behavior (S2473 line 20). These December instructions do not establish history support for November’s example version. December changes approximately 90% and 50% to at least 90% and 50%, explains indicator impacts and limits indicators to `elevated` or `highest` while retaining the Plus and Pro and `unknown` conditions (November lines 19–30, 85, December lines 19–37, 102). December adds onboarding and update timing, stored-read behavior and signature verification. It retains thin-event retrieval by `related_object.id` but drops November’s explicit empty `data` statement. Fetch and list examples move from `2026-10-28.preview` to `2026-12-16.preview` (November lines 44–52, 89–97, December lines 51–69, 104–118). December adds the Accounts v2 sandbox field alongside v1 and makes platform loss responsibility explicit for testing (November lines 131–147, December lines 152–189). These edits do not establish rollout dates, a required API upgrade or a changed event payload.

Evidence — [[raw/stripe-radar-fraudulent-merchant-2026-12-29|Fraudulent merchant signal, December 29]] · December 29, 2026 merchant guide lines 9–15 for eligibility, 17–49 and 102 for risk levels and indicators, 51–69 for evaluation and thin-event retrieval, 104–118 for the list example and retention, 152–193 for sandbox tests and platform response. December preview update S2506 lines 11 and 29–31 for list requirements and history. Separate GA release S2473 lines 19–20 for `2026-12-16.endive` listing.

Related December 29 guidance — [[source-stripe-changelog-endive-2026-12-16-account-signals-api#December 29, 2026 · Makes the Signals API generally available|Makes the Signals API generally available]]

Related — [[stripe]] · [[stripe-signals]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-radar-merchant-delinquency-risk-2026-12-29|December 29, 2026 · Merchant delinquency risk]]

- [[raw/stripe-radar-fraudulent-website-2026-12-29|December 29, 2026 · Fraudulent website signal]]

- [[raw/stripe-radar-fraudulent-merchant-2026-12-29|December 29, 2026 · Fraudulent merchant signal]]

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
