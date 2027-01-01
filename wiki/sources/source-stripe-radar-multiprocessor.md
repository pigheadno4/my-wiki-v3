---
title: "Stripe — Radar Risk Signals for Multiple Payment Processors"
type: source
date_ingested: 2026-05-10
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/multiprocessor"
raw_files:
  - "stripe-radar-multiprocessor-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-payment-evaluations-nullable-score-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-04-22-payment-evaluations-optional-radar-session-2026-11-07.md"
  - "stripe-radar-multiprocessor-2026-11-07.md"
  - "stripe-radar-multiprocessor-2026.md"
tags: [stripe, radar, multiprocessor, payment-evaluation, external-processor, fraudulent-payment, early-fraud-warning]
---

## December 29, 2026 · Radar risk signals for any payment processor

The business server can request a Stripe Radar `PaymentEvaluation` at any point in the payment lifecycle, regardless of processor. Only `fraudulent_payment` returns by default. Explicitly request additional signals and include `fraudulent_payment` in `requested_signals`.

- For non-Stripe payments, collect customer email and provide a Radar Session or separately approved direct device details. Use a tokenized card or private-preview `us_bank_account` collected through Financial Connections. Masked and raw card details each require separate approval. Masked cards return only `fraudulent_payment`. Raw cards require PCI DSS compliance. The guide specifies SAQ D for API creation of a `PaymentMethod`.
- Request access to the API and additional capabilities. The `2026-11-18.preview` card example requests five signals. `bot` requires Radar Pro and a Radar Session. Private-preview `bank_initiated_return` predicts a funding failure, without establishing customer or account fraud. Radar Pro card evaluations can include optional `additional_details.name_verification.outcome` without extra parameters. Handle omitted fields and distinguish `not_provided` from `unavailable`. A verification error returns `unavailable` without failing the evaluation or recommending acceptance or blocking.
- For `fraudulent_payment`, elevated risk starts at 65 and high risk at 75. Stripe recommends blocking at 75 or above. If Stripe processes a separately evaluated payment, both evaluations are billed by default and results can differ. To avoid reevaluation, confirm the `PaymentIntent` with `radar_options.payment_evaluation_options.skip_radar=true` and the same payment’s evaluation IDs. The `2026-07-29.preview` example illustrates this option. Complex flows can include up to five evaluations or set `skip_radar=false`. Never reuse an evaluation associated with another payment.

On 2026-11-07, the guide described three signals, listed tokenized cards and placed elevated and high risk above 65 and above 75 respectively (lines 11–21, 41–48, 121–127). On 2026-12-29, it explicitly requires selection of additional signals, adds bank-return, bot and card-testing predictions, documents optional Radar Pro cardholder name verification and adds private-preview US bank accounts. It now includes 65 and 75 in the respective risk categories, resolving the earlier endpoint ambiguity for this guide (lines 11–55, 73–82, 155–185). The blocking recommendation remains 75 or above. Approval conditions for card alternatives and the Stripe reevaluation and billing rules are unchanged (2026-11-07 lines 45–47, 125, 135–150 and 2026-12-29 lines 79–81, 183, 193–208).

Evidence — [[raw/stripe-radar-multiprocessor-2026-12-29|Radar risk signals for any payment processor, December 29]] · 2026-12-29 lines 11–55 cover signals and name verification, 57–92 cover access and prerequisites, 113–177 cover card alternatives and signal selection, 179–208 cover scoring and evaluation reuse, and 210–220 cover sandbox testing, retries and separate Payment Records access.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 10, 2026 [[stripe|Stripe]] guide describes real-time Radar evaluation for externally processed payments. The November 7 guide describes evaluation for any processor and adds a path for a separately evaluated payment later processed on Stripe. The business server calls `POST /v1/radar/payment_evaluations` to receive a PaymentEvaluation. The November diagram shows the server then transacting separately with the third-party processor. Evaluation provides risk information at any point in the payment lifecycle. The processor separately determines the transaction outcome.

## Signals and access

| Signal | Documented scope |
| --- | --- |
| `fraudulent_payment` | Default signal for payments likely to result in a fraud-coded dispute or early fraud warning. |
| `fraudulent_dispute` | Both captures describe predicting a dispute and blocking such payments with a fraudulent reason code. May labels this private preview. |
| `early_fraud_warning` | Predicts an early fraud warning. May labels this private preview. |

November omits the private-preview labels in the two signal headings and provides a form to request API access or additional capabilities. Approval and availability depend on the scope Stripe grants. The assessment response carries `recommended_action` and separate scores. The guide’s blocking language for `fraudulent_dispute` does not establish automatic blocking by the evaluation API at a third-party processor. See May lines 6–20 and November lines 7–37, 50–59 and 121–127.

- [[raw/stripe-changelog-endive-2026-09-30-new-radar-signals-for-payment-evaluations-2026-11-07]] — 2026-09-30.endive reference. Dated Radar signals for Payment Evaluations.

## Evaluation inputs for non-Stripe payments

The May guide required a tokenized card PaymentMethod, a Radar Session and customer email. The November prerequisite section is specifically for non-Stripe payments and describes these routes.

- **Tokenized card.** The minimum PaymentEvaluation example supplies a card PaymentMethod, amount, currency, customer email and Radar Session. It omits a Stripe-Version header. The separately worded SAQ D condition concerns creating a PaymentMethod through the API.
- **Masked card.** The November guide requires separate approval and accepts the first six and last four digits with expiration details. Using these details instead of a tokenized PaymentMethod returns only `fraudulent_payment`. Its sample uses `2026-07-29.preview`.
- **Raw card.** The November guide requires both separate approval and PCI DSS compliance. It documents card number and expiry, with optional CVC, in the card details object. Its sample also uses `2026-07-29.preview`.
- **Device details and email.** Stripe recommends a Radar Session where possible. Direct device metadata in lieu of a Radar Session requires separate approval. Collect email using the PaymentMethod's `billing_details.email` or a Customer or customer-configured Account. The examples set `customer_details.email` on the evaluation. The guide also documents optional billing and shipping addresses.

See May lines 22–28 and November lines 39–48 and 61–133. The approval and version conditions belong to their specific routes.

- [[#April 2026 preview optional Radar Session for payment evaluations]] — Dated response nullability for the Radar Session field.

- [[source-stripe-radar-multiprocessor#April 2026 preview optional Radar Session for payment evaluations]] — 2026-04-22.preview reference. Dated optional Radar Session and exact payment evaluation scope.

## Result and score boundaries

Stripe returns `recommended_action` and a `signals` object containing each signal name, `evaluated_at`, `risk_level` and `score`. Predictions are scored independently. In the November multiprocessor guide, the fraudulent-payment categories are written as above 65 for elevated and above 75 for high. The blocking recommendation is 75 or above. The same-day [[raw/stripe-radar-transaction-risk-prevention-2026-11-07|Transaction Risk Prevention capture]] uses inclusive thresholds of 65 and 75 for the categories. Classification at the endpoints remains unresolved across these two guides (multiprocessor lines 121–127, transaction risk line 40).

- [[raw/stripe-changelog-endive-2026-09-30-adds-a-new-outcome-type-for-rerouted-bank-payments-to-payment-evaluations-2026-11-07]] — 2026-09-30.endive reference. Dated Payment Evaluation rerouted outcome for bank payments.

- [[raw/stripe-changelog-endive-2026-09-30-new-radar-signals-for-payment-evaluations-2026-11-07]] — 2026-09-30.endive reference. Dated Radar signals for Payment Evaluations.

### April 2026 preview optional Radar Session for payment evaluations

The April 22, 2026 preview changes the returned Payment Evaluation `radar_session` field from string to nullable string. Stripe calls this breaking for callers that assume the field always has a value. Check for `null` before using it. The note says that supplying `radar_session` on evaluation creation still populates the response.

The prose and linked field fragment use `client_device_metadata`, while the REST change table names `Radar.PaymentEvaluation.client_device_metadata_details.radar_session`. The release leaves the exact wire-name discrepancy, omission, and the complete set of null conditions unresolved. The existing [[#Evaluation inputs for non-Stripe payments|evaluation inputs]] describe the separately scoped request and approval rules.

The direct REST upgrade uses `Stripe-Version: 2026-04-22.preview`. See [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

### September 2026 Endive nullable Payment Evaluation scores

The September 30, 2026 Endive release makes returned Payment Evaluation signal scores nullable. The REST table covers `fraudulent_payment`, `fraudulent_dispute`, `early_fraud_warning`, `stolen_card`, `non_fraud_dispute` and `bot`. Where an unavailable score previously used `-1`, it now returns `null`. Use the corresponding `risk_level` when no score is available. Radar Standard gets `null` scores and still gets risk levels. Other eligible Radar plans continue to receive rounded numeric scores (changelog raw lines 9–31).

Radar Standard now requires `2026-09-30.endive` or later for all Payment Evaluation requests. Earlier versions return HTTP 403 with `payment_evaluation_on_api_version_not_supported`. The REST table also lists the code on `StripeError`, `Invoice.last_finalization_error`, `PaymentIntent.last_payment_error`, `SetupAttempt.setup_error`, `SetupIntent.last_setup_error` and `Terminal.Reader.action.api_error`. Those are schema locations. The prose specifies the Standard request failure (raw lines 11–23 and 33–35).

The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive` (raw lines 91–98). The notice gives no revised thresholds, full plan matrix or payment outcome. See [[stripe-radar#Multiprocessor Payment Evaluation|Multiprocessor Payment Evaluation]].

## Stripe processing after a separate evaluation

November says Radar evaluates again by default when Stripe processes a payment that already had a separate PaymentEvaluation. Signals can change between evaluations, and both evaluations are billed. To avoid duplicate evaluations, the guide's `2026-07-29.preview` PaymentIntent confirm example sets `radar_options.payment_evaluation_options.skip_radar=true` and sends the prior evaluation IDs for the same payment. The guide describes including up to five evaluations or setting `skip_radar=false`. An evaluation ID already associated with another payment cannot be reused. The separate [[raw/stripe-api-payment-intents-confirm-2026-11-07|captured Confirm API reference]] lists optional `radar_options` at lines 627–631. The nested reuse options above are documented by the preview example (November multiprocessor lines 135–150). See [[source-stripe-api-payment-intents-confirm]] for the separate general Confirm API parameters.

November also documents sandbox keys and Radar test cards, idempotency keys for retries and expansion of related resources. Payment lifecycle reporting through the Payment Records API requires separate integration access (November lines 152–162).

## Related Pages

- [[stripe]] — provider overview
- [[stripe-radar]] — Radar concept and evaluation routes
- [[source-stripe-radar-sessions]] — collecting device signals in Radar Sessions
- [[source-stripe-radar-payg-abuse]] — separate PAYG abuse signal
- [[source-stripe-payment-records]] — separate payment lifecycle reporting integration

## Raw Sources

- [[raw/stripe-radar-multiprocessor-2026-12-29|December 29, 2026 · Radar risk signals for any payment processor]]

- [[raw/stripe-changelog-endive-2026-09-30-payment-evaluations-nullable-score-2026-11-07|September 2026 Endive nullable Payment Evaluation scores]]
- [[raw/stripe-changelog-dahlia-2026-04-22-payment-evaluations-optional-radar-session-2026-11-07|April 2026 preview Payment Evaluation Radar Session nullability changelog]]
- [[raw/stripe-radar-multiprocessor-2026-11-07]] — November 7, 2026 full guide to evaluation, approval and payment reuse
- [[raw/stripe-radar-multiprocessor-2026]] — May 10, 2026 full guide to external payment evaluations
