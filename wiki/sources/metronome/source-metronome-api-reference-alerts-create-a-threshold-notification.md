---
title: "Metronome API Reference: Create a Threshold Notification"
type: source
date_ingested: 2026-08-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/api-reference/alerts/create-a-threshold-notification"
raw_files:
  - "metronome/api-reference/alerts/create-a-threshold-notification-2026-12-29.md"
  - "metronome/api-reference/alerts/create-a-threshold-notification-2026-08-28.md"
tags: [metronome, api, alerts, threshold-notifications, webhooks, idempotency]
---

## December 29, 2026 · Create a threshold notification

Metronome’s bearer-authenticated `POST /v1/alerts/create` creates a threshold notification for one customer when you supply a UUID `customer_id` or for all customers when you omit it. The December reference adds a combined contract credit and commit percentage alert and defines the HTTP `409` response body for a reused `uniqueness_key`.

- Configure webhook endpoints before creation. A supplied JSON payload requires `alert_type`, `name` and numeric `threshold`. The request body itself lacks a required flag. Usage guidance also requires an organization-unique `uniqueness_key` of 1–128 characters, `billable_metric_id` for usage alerts and `credit_type_id` for credit-based alerts. The payload required list omits all three, and the example omits `uniqueness_key`. To reuse a key, set `release_uniqueness_key` to `true` when archiving.
- For `low_remaining_contract_credit_and_commit_percentage_reached`, use `alert_specifiers` to select the commits and credits for the calculation. The field applies only to this type and its combined balance counterpart. Both support `access_type`. With `QUANTITY`, omit `credit_type_id` even though the general credit guidance calls for it.
- `evaluate_on_create` defaults to `true` and immediately evaluates existing customers who already meet the threshold. With `false`, evaluation applies only to future customers who trigger it. Creation alone does not confirm webhook delivery.

> [!warning] Contradiction
> The success prose describes a `CustomerAlert` with configuration and customer evaluation status. The OpenAPI `200` schema and example show only UUID `data.id`. The reference leaves the runtime response shape unresolved.

On 2026-08-28, the key description already said reuse prevented creation and returned `409`, but the operation listed only `200` (lines 196–210 and 351–358). On 2026-12-29, the operation explicitly lists `409` and requires JSON strings `message`, `conflicting_id` for the existing resource and `conflicting_value` for the reused key (lines 210–226, 366–373, 428–445 and 479–490). The 2026-08-28 enum had 12 types and allowed `alert_specifiers` only for combined balance (lines 220–235 and 314–342). The 2026-12-29 enum adds `low_remaining_contract_credit_and_commit_percentage_reached` as the 13th type and includes it in both `access_type` and `alert_specifiers` support. The earlier `access_type` feature and SDK annotations are absent (lines 236–252 and 331–357). These captures do not establish rollout or SDK availability.

Evidence — [[raw/metronome/api-reference/alerts/create-a-threshold-notification-2026-12-29|Create a threshold notification, December 29]] · 2026-12-29 lines 29–41 cover success and usage guidance. OpenAPI lines 53–57, 124–125 and 195–226 cover authentication, the operation, request example and responses. Lines 229–284, 294–300 and 317–373 cover payload requirements, scope, evaluation, filters and key limits. Lines 428–445 and 479–490 define the conflict body and example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Bearer-authenticated `POST /v1/alerts/create` creates a threshold-notification configuration for one customer or all customers. Subsequent threshold evaluation can produce a notification delivered through configured webhooks as a merchant action signal; creation itself is not an automatic customer-access, collection, payment, or billing intervention.

## Query-critical facts

- When a JSON payload is supplied, `alert_type`, `name`, and numeric `threshold` are required properties. The enclosing OpenAPI `requestBody` is not marked `required: true`, so omitted-body behavior is not established. The payload schema does not declare `additionalProperties: false`, so unknown-field handling is also unspecified.
- Supplying UUID `customer_id` scopes the configuration to that customer; omitting it creates a notification for all customers. The twelve documented `alert_type` values span spend, monthly-invoice spend, usage, remaining days, balances or percentages for commits and contract credits, combined credit-and-commit balance, invoice total, and seat balance. Depending on type, numeric `threshold` can represent a financial amount, days remaining, or a percentage; the page does not define the comparison boundary, rounding, or percentage basis.
- Narrative usage guidance says `billable_metric_id` is required for usage notifications and `credit_type_id` for credit-based threshold notifications, but neither property appears in `CreateCustomerAlertPayload`'s required array. The `credit_type_id` description says it identifies the pricing unit or currency for types that require one and defaults to USD. This narrative-versus-required-array boundary is separate from `seat_filter`: its description says the object is required for `low_remaining_seat_balance_reached`, while the nested `seat_filter` schema itself requires `seat_group_key` and leaves `seat_group_value` optional. The raw reference remains authoritative for all other filters, supported-type lists, and nested schemas.
- `evaluate_on_create` defaults to true: true immediately evaluates existing customers already meeting the threshold, while false evaluates only future customers that trigger it. This does not define a completion response, evaluation snapshot, initial state, latency, ordering with concurrent billing data, or whether a webhook is emitted during the create call.
- The usage guidance says each threshold notification must have a `uniqueness_key` unique within the organization, while the payload required array omits that field even though the schema attaches it to `CreateCustomerAlertPayload`. Its component permits 1-128 characters, stores a resource-level duplicate guard, and says reuse prevents a new record and fails with HTTP `409`; archival guidance says `release_uniqueness_key: true` permits reuse. Separately, the API-wide [[source-metronome-api-reference-idempotency|POST idempotency authority]] applies `Idempotency-Key`: identical same-key parameters replay the original result, changed parameters return `409`, retention is at least 24 hours, and a cached result can be HTTP `500`. Resource uniqueness and request-result replay are distinct. Their interaction or precedence, uniqueness-key normalization, concurrent-creation ordering, release visibility, failed-attempt key consumption, behavior after header-key expiry, and recovery after a cached or ambiguous failure are not defined.

## Material boundaries

> [!warning] Response-shape conflict
> The narrative says success returns a `CustomerAlert` containing the threshold configuration and customer evaluation status (`ok`, `in_alarm`, or `evaluating`), while the OpenAPI `200` schema and example return only UUID `data.id`. The page does not reconcile these representations, so neither should be elevated beyond its documented narrative or OpenAPI scope. Use the dedicated get source for the separately documented current customer-evaluation lookup, not as proof of the create response's observed runtime shape.

> [!warning] Customer/Contract versus Plan surface
> The assigned [[source-metronome-api-reference-alerts-create-a-threshold-notification]] documents customer-scoped or all-customer `POST /v1/alerts/create` with a twelve-value `CreateCustomerAlertPayload` enum. The separate [[source-metronome-plans-shared-endpoints-notifications]] documents the shared unversioned `/alerts/create` route as creating a Plan or Contract alert, warns that entity-targeted input and response parameters differ, and lists Plan types `low_credit_balance_reached`, `low_remaining_days_in_plan_reached`, `low_remaining_credit_percentage_reached`, and `usage_threshold_reached`. Keep these surfaces and enums distinct: the documents do not establish the Plan route's HTTP method or version prefix, payload mapping, precedence, migration status, or runtime support.

The page says threshold notifications trigger webhook notifications and tells users to configure webhook endpoints before creating them. It supplies no create-specific payload, emission condition, evaluation-to-delivery SLA, destination-selection, retry, deduplication, ordering, signature, or failure guarantee. Dedicated notification guidance documents an ordinary threshold-evaluation cadence and dedicated webhook guidance documents at-least-once delivery; neither makes a successful create response evidence that evaluation completed, a webhook was emitted or delivered, or a downstream merchant action succeeded.

Beyond the `uniqueness_key` description's `409`, the operation declares no error responses. It does not define validation failures for incompatible or missing type-specific fields, authorization or not-found behavior, partial creation, rollback, update or archive lifecycle, uniqueness-key release timing, read-after-create visibility, propagation to reads or exports, concurrent creation, or recovery after an ambiguous or cached failure.

## Raw-detail coverage map

Use the exact raw page for the complete twelve-value alert-type enum; every top-level filter and its supported notification types; the `access_type` spellings and QUANTITY/credit-type restriction; custom-field, group-value, seat-filter, invoice-type, and nested alert-specifier schemas; feature annotations; request and response examples; bearer-security declaration; operation ID; and the complete shared OpenAPI tag descriptions. The raw page also preserves the narrative-versus-schema conflicts for `uniqueness_key`, type-specific requiredness, and the success response; conditionally required descriptions; schemas without closed-object declarations; and the absence of an operation-level error catalog. This coverage map is limited to the assigned customer-scoped or all-customer `POST /v1/alerts/create` surface and its twelve-value `CreateCustomerAlertPayload` enum. Use [[source-metronome-plans-shared-endpoints-notifications]] for the separate unversioned Plan-or-Contract `/alerts/create` route, entity-targeted parameter boundary, and four Plan alert types; that source does not supply an HTTP method, version prefix, payload mapping, precedence, migration status, or runtime-support bridge between the surfaces.

## Related

- Company: [[metronome]]
- Primary concepts: [[metronome-alerts-and-notifications]], [[metronome-api-idempotency]], [[metronome-webhooks]]
- Related sources: [[source-metronome-plans-shared-endpoints-notifications]], [[source-metronome-api-reference-alerts-get-a-threshold-notification]], [[source-metronome-api-reference-alerts-reset-a-threshold-notification]], [[source-metronome-guides-customers-billing-set-up-notifications-create-and-manage-notifications]], [[source-metronome-guides-platform-configuration-setup-webhooks]], [[source-metronome-api-reference-idempotency]]

## Raw Sources

- [[raw/metronome/api-reference/alerts/create-a-threshold-notification-2026-12-29|December 29, 2026 · Create a threshold notification]]

- [[raw/metronome/api-reference/alerts/create-a-threshold-notification-2026-08-28|2026-08-28 snapshot - complete threshold-notification create narrative, request and nested filter schemas, response schema, and OpenAPI metadata]]
