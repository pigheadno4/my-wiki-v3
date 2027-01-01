---
title: "Usage-Based Billing (Stripe)"
type: concept
category: technology
tags: [stripe, billing, usage-based, meters, subscriptions, pricing, invoicing]
---

## Definition

**Migration choice, December 29.** Stripe recommends Metronome for new integrations and for legacy Usage Records users who have not adopted Billing Meters. Existing Billing Meters integrations remain supported. See [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide#December 29, 2026 · Migrate to billing meters|migration choices]] and [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade#December 29, 2026 · Upgrade your SDK without migrating from usage records|the temporary SDK upgrade path]].

Stripe's usage-based billing lets you charge customers based on actual product consumption — API calls, data processed, seats used, etc. This page details the **basic Billing Meters API** path, distinct from the legacy `aggregate_usage` metered price approach. The pay-as-you-go guide demonstrates `/v1/billing/meters` and `/v1/billing/meter_events`; its separate Accounts v2 example creates a customer-configured Account. In the 2026-11-07 guide, Stripe recommends Metronome for new usage-based integrations unless maintaining an existing Billing Meters integration; that recommendation is not Meter API deprecation or forced migration.

> [!warning] Contradiction
> The earlier “current approach” wording reflected the Meter-based guide, while the November guide now recommends Metronome for new integrations. The capture does not establish account-specific Metronome eligibility or removal of Billing Meters.

The [[source-stripe-usage-based-billing-how-it-works#November 2026 usage-based billing routes|November basic-billing overview]] recommends Metronome for new usage-based integrations, including when adding usage pricing to an existing flat-rate subscription. It says existing Billing Meters users need not migrate and describes fuller basic-billing compatibility with Connect, Checkout, Adaptive Pricing and Workflows. Individual configurations and eligibility remain unspecified.

The [[source-stripe-billing-subscriptions-usage-based-compare-metronome|November Stripe comparison]] retains support for existing Billing Meters. It distinguishes invoice-time basic credit reconciliation from real-time drawdown and shows limited Checkout support for the Metronome billing path, with custom API calls and webhook configuration. Existing Stripe Subscription Checkout has a separate scope in the documented side-by-side architecture.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Stripe-to-Metronome catalog and object mapping, metric keys and selection of standalone or same-Customer side-by-side invoicing.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — Month-boundary parity testing with unbillable Metronome invoices and a distinct period-end cutover.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — Stripe-to-Metronome planning inventory for ingestion, dimensions, pricing, credit grants, reporting and access controls.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up]] — November 2026 setup guide for catalog dependencies, parallel event mapping and customer billing-provider timing.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy]] — November 2026 migration validation, production parity, cutover, monitoring and rollback.
- [[source-stripe-billing-token-billing]] — November 2026 Metronome token resale and app usage pricing, with dated preview and price-sync qualifications.
- [[source-stripe-billing-token-billing-ai-prices]] — November 2026 Stripe token catalog, provider and publisher distinction, and price update scope.

## Ingestion Methods

Three ways to send meter events to Stripe:

- **API** — `stripe.billing.meterEvents.create(...)` (real-time or batched)
- **Dashboard** — manual input (one event at a time) or CSV file upload (max 5 MB). CSV fields: `timestamp` (`yyyy-MM-dd`, ISO with TZ, or Epoch), `event_name`, `payload_stripe_customer_id` (`cus_xxxx` or `acct_xxxx`), `payload_value` (column name mirrors `value_settings` key). Errors → downloadable error file with per-record reasons.
- **Amazon S3** — bulk ingestion via S3 connector (CSV, JSON, JSON Lines; max 1 GB/file). Configure via Stripe Dashboard → Data management → Connectors with an IAM role + trust policy. The November 7, 2026 guide describes complete S3 object keys up to 1,024 UTF-8 bytes and says zero-byte objects and folder markers are skipped; poll limits can defer eligible files. Polls every 5 minutes; initial sync covers data modified in the last 90 days. The guide advises a new file every 10 seconds or at 1M records; it describes max 50 files/10 GB per poll and 10,000 events/second processing. Two-tier error handling: format errors → `data_management.import_set.failed/succeeded` (snapshot); data errors → the two thin meter-error events. See [[source-stripe-usage-based-billing-recording-usage-s3]].

> [!warning] Contradiction
> The May 5, 2026 S3 guide said filenames must be under 255 characters; the November 7 guide instead describes complete object keys up to 1,024 UTF-8 bytes. These dated captures do not establish which limit applies to a specific live connector.

Must configure the meter before recording usage. Events process asynchronously — summaries and upcoming invoices may lag.

For historical LLM token billing at `stripe/ai` commit `1953b6c`, Stripe's retained `@stripe/token-meter@0.1.0` implementation sends Billing v2 meter events with customer, token count, provider/model, and input/output token type. Its fire-and-forget path catches and logs delivery errors without interrupting model generation. Production use therefore needs independent monitoring, reconciliation, and replay/recovery controls to avoid silent usage undercount.

At `1bb4869`, the repository deprecates this package and `@stripe/ai-sdk` with no further updates and refers readers to Stripe's Token Billing documentation. This does not establish availability or a drop-in migration path. See [Stripe AI repository evidence](../sources/stripe/github/source-github-ai.md).

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — Legacy reporting by Subscription Item ID, pre-Basil RawRequest for SDK maintenance, legacy aggregation and billing-threshold rules.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — Legacy migration with ongoing version-pinned Usage Records, parallel Meter Events and a same-Product Price switch. New Meter Events affect invoices after the subscription moves to the new Price.
- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Report quantity by Subscription Item with idempotency and a current-period timestamp. The clock-drift exception belongs only to legacy `sum` reporting.
- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Temporary classic-mode maintenance for legacy Usage Records. Requires SDK `RawRequest` support and illustrates an Acacia pin on each affected request.

## Lifecycle

1. **Ingestion** — send meter events (usage data) to Stripe
2. **Product catalog** — create usage-based prices linked to meters
3. **Billing** — subscribe customers to prices; Stripe generates invoices at end of billing period
4. **Monitoring** — threshold alerts + usage analytics

## Core Objects

**Meter** — defines what to track and how to aggregate it. Configuration:

| Attribute | Description |
| --- | --- |
| Event name | Unique per meter; must match `event_name` in meter events |
| Event ingestion | **Raw** (default): all events are standalone, multiple events per timestamp all count. **Pre-aggregated**: only the most recently received event within each hourly/daily window is kept (UTC boundaries). |
| Aggregation formula | `sum` / `count` / `last` |
| Payload key overrides | `value_settings.event_payload_key` (default: `value`), `customer_mapping.event_payload_key` (default: `stripe_customer_id`) |

After creation, only `display_name` can be changed — all other configuration is immutable.

API: `stripe.billing.meters.create({ display_name, event_name, default_aggregation: { formula }, customer_mapping: { event_payload_key: 'stripe_customer_id', type: 'by_id' }, value_settings: { event_payload_key: 'value' } })`

- [[source-stripe-api-billing-meter#Billing Meter lifecycle events|Billing Meter lifecycle events]] — November 2026 API overview mapping create, deactivate, reactivate and update actions to their event types.

The November 2026 [[source-stripe-api-billing-meter-deactivate|Deactivate a Billing Meter API reference]] says deactivation stops acceptance of new events and prevents attaching the meter to a price. The test response shows `active` alongside a populated `deactivated_at`, leaving the returned status unresolved.

- [[source-stripe-usage-based-billing-meters-configure#Billing Meter object and status|Billing Meter object and status]] — November 2026 API object reference for active and inactive states, transition timestamps and pre-aggregation windows.

The November 2026 [[source-stripe-api-billing-meter-reactivate|Reactivate a Billing Meter API reference]] says a reactivated meter can accept events and can be attached to a price.

> [!warning] Contradiction
> The Deactivate example shows an active meter with a deactivation timestamp. The Meter object reference describes the event and pricing restrictions for inactive meters.

**Meter event** — a single unit of reported usage. Fields:

- Event name (must match meter config)
- Customer identifier
- Numerical usage value, sent as a **string** in the payload.
- The recording-usage guide says numeric usage values can include decimals. The [[source-stripe-usage-based-billing-recording-usage-api#November 2026 Create a Billing Meter Event with v2 validation|November v2 Create reference]] documents a positive-integer requirement in its `payload_invalid_value` error row. Decimal acceptance on that endpoint remains unresolved.
- Optional: timestamp, meter-event `identifier` (auto-generated if omitted), segmentation dimensions. Use a separate idempotency key to prevent duplicate reporting; the captures do not identify the event identifier as that key.

Timestamp constraints: within the past **35 calendar days** and no more than **5 minutes in the future** (clock drift allowance). This is an event-acceptance window, not an invoice-inclusion guarantee: Stripe might accept an event after finalization and include it in meter summaries without updating the finalized invoice or adding its usage to the next invoice. Threshold invoices include only usage Stripe receives before invoice creation; earlier receipt alone does not guarantee inclusion. An event reported after creation for the period that threshold invoice covers also misses all subsequent invoices. See [[source-stripe-usage-based-billing-recording-usage-api]] and [[source-stripe-usage-based-billing-configure-grace-period]] for dated rules and exceptions.

Rate limits (v1 Meter Event endpoint, live mode): **1,000 calls/second per Stripe account**, separate from its global request limit, plus **one concurrent call per customer per meter**; **100 ops/second** regular limit for Connect platform requests using `Stripe-Account` header. Mitigate higher volume by pre-aggregating or using API v2 streams. See [[source-stripe-usage-based-billing-recording-usage-api]] for sandbox and dimension limits.

**API v2 — Meter Event Streams**. The November usage recording guide describes up to 10,000 events per second in live mode and documents 15-minute stateless authentication tokens. The [[source-stripe-usage-based-billing-recording-usage-api#November 2026 Submit Meter Event Stream events|November async submission reference]] instead states up to 10,000 requests per second in live mode, with a separate cap of 100 events per request. The [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Record usage for billing with the API|December 29 guide]] now agrees with the submission reference on both units. The live-mode limits are up to 10,000 requests per second and up to 100 events per request. Those limits do not establish a guaranteed event rate.

For higher volume, contact sales about sending up to 200,000 events per second. The Ruby example creates a session with `client.v2.billing.meter_event_session.create` and uses the token for `client.v2.billing.meter_event_stream.create`. Stream requests are excluded from Workbench Logs. See [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Record usage for billing with the API|December 29 guide]].

- [[raw/stripe-api-v2-meter-event-streams-2026-11-07]] — Meter Event Streams API family and operation map.

- [[raw/stripe-api-v2-meter-event-streams-meter-event-sessions-create-2026-11-07]] — Create a Meter Event Session and retrieve the 15-minute stream authentication token.

- [[raw/stripe-api-v2-meter-event-streams-meter-event-sessions-object-2026-11-07]] — Meter Event Session object, token and expiry fields.

API: `stripe.billing.meterEvents.create({ event_name, payload: { stripe_customer_id, value } })`

The November 2026 [[source-stripe-usage-based-billing-recording-usage-api#Create a Billing Meter Event API|Create a Billing Meter Event API reference]] says an omitted event `timestamp` defaults to the current timestamp and event `identifier` uniqueness is enforced for a rolling period of at least 24 hours. The guide's separate idempotency-key and adjustment cancellation rules have their own scope.

- The [[source-stripe-usage-based-billing-recording-usage-api#November 2026 v2 Meter Event object|November v2 Meter Event object reference]] distinguishes object creation time from usage time and documents v2's rolling 24-hour identifier rule.

- [[raw/stripe-api-v2-meter-events-2026-11-07]] — The separate v2 Meter Events family and synchronous operation map.

**Meter event summary** — retrieve a customer's aggregated usage for any custom time range. Updates asynchronously as events are processed.

API: `stripe.billing.meters.listEventSummaries(METER_ID, { customer, start_time, end_time })` — Unix timestamps

**December 29, 2026 update.** The revised object reference includes the start and excludes the end of the returned aggregation window, resolving the November wording conflict. It does not establish a runtime change. See [[source-stripe-api-billing-meter-event-summary-object#December 29, 2026 · The Billing Meter Event Summary object|The Billing Meter Event Summary object]].

The November 2026 [[source-stripe-api-billing-meter-event-summary-list#Query window|Billing Meter Event Summaries List API]] defines a minute-aligned inclusive start and exclusive end for the query, with stricter alignment for hour and UTC-day grouping. The November object reference conflicted internally on whether returned summary aggregation includes the end timestamp.

- [[source-stripe-api-billing-meter-event-summary-object#Returned window boundary|Billing Meter Event Summary object]] — November 2026 API object reference with conflicting descriptions of whether the returned summary includes its end timestamp.

> [!note] Historical discrepancy resolved on December 29, 2026
> The November List reference defined the query end as exclusive. The November Object reference gave both inclusive and exclusive descriptions for the returned summary end.

**Meter event adjustment** — To cancel an incorrectly recorded event in the current billing period, supply its `identifier` within 24 hours of sending it. Cancellation leaves finalized invoices unchanged. Stripe does not issue a corrected invoice for the canceled usage. Billing adjustments for that usage are unsupported when the finalized invoice has been sent to the customer. For **Sum**, you can also record a negative quantity to offset usage. If total cycle usage falls below zero, the invoice line shows zero usage. For **Count**, a negative quantity does not reduce the count. Use cancellation within the limits above. The [[source-stripe-usage-based-billing-meters-configure#December 29, 2026 · Create and configure a meter|December 29 guide]] does not specify a negative-quantity correction for **Last**.

API: `stripe.billing.meterEventAdjustments.create({ type: 'cancel', event_name, cancel: { identifier } })`

For a single-event cancellation, the November 2026 [[source-stripe-usage-based-billing-meters-configure#Meter Event Adjustment object|Meter Event Adjustment object reference]] defines `pending` as still processing and `complete` as processed. Time-period cancellation is unsupported in that capture.

**Price** — references a meter via `recurring.meter`; combined with `billing_scheme`, `transform_quantity`, and `unit_amount` to produce the charge. Can be mixed with flat recurring prices in a single subscription.

API: `recurring: { usage_type: 'metered', interval: 'month', meter: METER_ID }`

**Subscription** — links a customer to one or more prices; drives the billing cycle and invoice generation.

- `billing_mode=flexible`: excludes metered line items from the first invoice when no prior usage exists; Stripe creates an invoice if the subscription is backdated with accrued usage or has pending invoice items.
- `billing_mode=classic`: generates a zero monetary value line item for each metered subscription item on the first invoice.

- [[source-stripe-usage-based-billing-recording-usage-api#September 2024 Acacia Meter Event Stream launch|September 2024 Acacia Meter Event Stream launch]] — Dated Meter Event Stream launch and scope of the Acacia throughput statements.

## Pricing Models

| Model | Description | API |
| --- | --- | --- |
| **Pay as you go** | Pure consumption billing | Basic Billing Meters via `/v1/billing/meters`, `/v1/prices`, `/v1/subscriptions`, and `/v1/billing/meter_events` in the captured guide; `/v2/core/accounts` is a separate customer-object example. See [[source-stripe-usage-based-billing-payg]]. |
| **Flat fee + overages** | Flat base rate + arrears usage charges | This captured `usage-based-v1` guide uses `/v1/billing/meters`, `recurring.meter`, and `/v1/billing/meter_events`; the URL name alone does not establish a legacy `aggregate_usage` flow. See [[source-stripe-usage-based-billing-flat-fee-overages]]. |
| **Credit-based** | Pre-purchase credits drawn down by usage | Basic Billing Meters (`/v1/billing/meters` and `/v1/billing/meter_events`) plus Credit Grants in the captured guide; its `/v2/core/accounts` example creates a separate customer object. See [[source-stripe-usage-based-billing-credits]]. |

> [!info] The captured flat fee and overages example uses two prices on one subscription: (1) a graduated metered price tied to a Billing Meter, with the first 1,000 units included, and (2) a $100 monthly licensed price. The May Node example uses `Decimal.from()`; the November curl example uses numeric form values, so `Decimal.from()` is not a general requirement. The guide's first-invoice caveat about metered lines should not erase the separate upfront licensed charge. See [[source-stripe-usage-based-billing-flat-fee-overages]].

> [!warning] Contradiction
> The May and November guide prose says 0.04 USD per hundred units, but the Dashboard tier says 0.04 USD per unit and the API tier has `unit_amount_decimal=4` in USD. Confirm the intended basis before implementing the sample rate; the captures contain no executed invoice result.

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Legacy metered arrears, persistent licensed quantities, combined pricing fixtures and decimal minor-unit amounts.

## Credit Grants

The matched Billing Credits guide describes prepaid or promotional Credit Grants that can apply to eligible metered-price subscription items at invoice finalization. Its 2026-05-05 capture carried a Public preview banner; the 2026-11-07 capture omits it, which does not establish general availability or account eligibility. Advanced UBB (private preview) burns in real time under separately sourced guidance.

**Use cases in the Billing Credits guide**: paid or free credits for memberships, pay-as-you-go plans, subscriptions, or specific merchant products and services. **Prohibited**: gift cards, stored value outside those approved merchant offerings, third-party payments, and digital-wallet linking.

**Credit grant states**:

| State | Description |
| --- | --- |
| Pending | `available_balance` not yet usable |
| Granted | Eligible based on `effective_at`; effective immediately if omitted, as the captured guide states |
| Depleted | Balance fully used |
| Expired | Reached `expires_at` or manually expired |
| Voided | Never applied to any invoice; can't be applied to future invoices |

> [!warning] Contradiction
> Both captures say `effective_at` must occur in the future and also say omitting it makes the grant effective immediately (new line 48; old line 40). This source does not establish a universal future-only validation rule.

**Eligibility** — grant applies to invoice if all 4 true: (1) invoice `period_end` ≥ grant `effective_at`; (2) invoice `period_end` < grant `expires_at` (if set); (3) grant has available balance at finalization; (4) currencies match. Cannot apply to one-off invoices, setup fee items, licensed-price items, or legacy Usage Records items.

**Application**: after discounts, before taxes and `invoice_credit_balance`. Credits apply only at finalization — preview/draft balances may change. No finalization order guarantee across subscriptions.

**Priority when multiple grants match**: (1) priority number, (2) earlier `expires_at`, (3) `promotional` before `paid`, (4) earlier `effective_at`, (5) earlier `created`.

**Ledger vs available balance**: the grant is backed by an immutable, append-only ledger of transactions, while its **ledger balance changes** as credits and debits are recorded. Available balance is the usable amount after expired credits or unrecorded transactions. The **100 unused-grants-per-customer** cap uses ledger balance, not available balance: a pending grant or a non-expired, non-voided grant with positive ledger balance counts, even if available balance is zero. A grant stops counting when a finalized invoice's credit application depletes ledger balance to zero, or the grant expires or is voided; invoice finalization alone does not suffice.

**Void & credit note**: voiding an invoice reinstates credits (immediately expired if grant past expiry). Credit notes do NOT reinstate credits — must create a new grant.

**Credit Grant API**: `stripe.billing.creditGrants.create({ customer, name, applicability_config: { scope: { price_type: 'metered' } }, category: 'paid', amount: { type: 'monetary', monetary: { value: 1000, currency: 'usd' } } })` — `value` in cents. To scope to a single price: pass `applicability_config.scope.billable_items[0].id`.

**Credit balance summary**: `stripe.billing.creditBalanceSummary.retrieve({ customer, filter: { type: 'applicability_scope', applicability_scope: { price_type: 'metered' } } })`

**Credit balance transactions**: `stripe.billing.creditBalanceTransactions.list({ customer, credit_grant })`

**Funding flow**: create invoice → add invoice item → finalize → `invoice.paid` webhook → grant credits.

- [[source-stripe-usage-based-billing-credits-setup#Update a Credit Grant API|Update a Credit Grant API]] — November 2026 API reference for updating an existing grant's expiry or metadata.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers#Recreate remaining Stripe credit balances]] — Manually recreate the remaining balance and preserve priority, expiration and applicability. Its optional threshold cutover separately gates auto-recharge.

- [[source-stripe-usage-based-billing-credits-overview#December 2024 Acacia billing credits after invoice voiding|December 2024 Acacia billing credits after invoice voiding]] — 2024-12-18.acacia changelog for invoice-void credit reinstatement, expiry and the ledger transaction type.

- [[source-stripe-usage-based-billing-credits-setup#October 2025 Clover Credit Grant optional category|October 2025 Clover Credit Grant optional category]] — The October 29, 2025 Clover release makes Credit Grant Create `category` optional and defaults omissions to `paid`.

## Subscription Management

**Transform quantity** — divide reported usage before pricing: `transform_quantity: { divide_by: 60, round: 'up' }`. Not compatible with tiered pricing.

**Mid-cycle price updates:**

- `billing_mode=flexible`: creates invoice item for prior metered usage immediately; `proration_behavior='none'` skips billing the removed price.

  The [[source-stripe-usage-based-billing-manage-setup#November 2026 manage billing setup|November guide]] qualifies the May flexible-swap summary. Rate usage at the Price in effect when it occurred. For the pre-swap amount, `none` skips it, `create_prorations` places it on the next or period-end invoice, and `always_invoice` issues an invoice immediately. Distinguish May’s at-swap line-item creation from invoice issuance. In classic billing, a threshold invoice generated at the old Price before the swap stays chargeable without offsetting later usage at the new Price.
- `billing_mode=classic`: only usage after the update is billed at new price; pre-update usage lost unless re-reported or `billing_cycle_anchor=now` reset. Threshold invoices at old price still charged but don't offset end-of-period usage.

**Backdated subscriptions**: record usage first, then create subscription with `backdate_start_date` (Unix timestamp). Flexible: appears on first invoice. Classic: appears on next cycle invoice.

**Cancellation**: no proration supported. Canceled subscriptions cannot be reactivated — create new subscription. `cancel_at_period_end=true` reversible before period end. The final invoice covers eligible usage received before the applicable cutoff. Stripe may accept late events into summaries without including them in either invoice. Threshold invoices cut off at creation.

When Metronome runs alongside Stripe Subscriptions, the two systems create separate usage and recurring invoices on the same Stripe Customer. Metronome sends invoice data to Stripe, and Stripe payment status syncs back to Metronome. See [[source-stripe-billing-how-metronome-works-with-stripe]].

- [[source-stripe-usage-based-billing-how-it-works#November 2026 usage-based billing routes]] — Billing subscriptions usage based.

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — Billing subscriptions usage based legacy.

- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — Billing subscriptions usage based legacy migration guide.

- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Billing subscriptions usage based legacy pricing models.

- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Billing subscriptions usage based legacy recording usage.

- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Billing subscriptions usage based legacy sdk upgrade.

- [[raw/stripe-billing-subscriptions-usage-based-v1-use-cases-2026-11-07]] — November usage-based pricing-model navigator for pay as you go, flat fees with overages, and credit-based pricing.

- [[raw/stripe-billing-subscriptions-usage-based-advanced-compare-2026-11-07]] — Billing subscriptions usage based advanced compare.

- [[source-stripe-billing-subscriptions-usage-based-analytics]] — Billing subscriptions usage based analytics.

- [[raw/stripe-billing-subscriptions-usage-based-billing-credits-implementation-guide-2026-11-07]] — Billing subscriptions usage based billing credits implementation guide.

- [[source-stripe-billing-subscriptions-usage-based-compare-metronome]] — Billing subscriptions usage based compare metronome.

- [[raw/stripe-billing-subscriptions-usage-based-migrate-to-metronome-2026-11-07]] — Billing subscriptions usage based migrate to metronome.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Billing subscriptions usage based migrate to metronome design your migration.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — Billing subscriptions usage based migrate to metronome migrate existing customers.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — Billing subscriptions usage based migrate to metronome scope your migration.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up]] — Set up Metronome.

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy]] — Test and deploy.

- [[source-stripe-billing-token-billing]] — Bill for LLM tokens.

- [[source-stripe-billing-token-billing-ai-prices]] — Tokens and pricing.

- [[raw/stripe-billing-usage-based-2026-11-07]] — Usage-based billing.

## Monitoring and Alerts

The November 7, 2026 usage-alert guide invites requests for Usage Analytics API preview and early access to spend and credit balance alerts. Those invitations do not establish account access or describe those alerts' API behavior. See [[source-stripe-usage-based-billing-alerts-setup]] and https://docs.stripe.com/billing/subscriptions/usage-based/alerts.

Two mechanisms:

- **Usage alerts** — notify when a customer meets the configured meter usage threshold (the example uses `gte=100`). Evaluation happens on usage reported **after** alert creation and includes prior reported usage; creation alone is not described as an immediate trigger. Max **25 per meter+customer**; alerts don't work with test clocks. Use cases: email users, deprovision access, upsell sales team. See [[source-stripe-usage-based-billing-alerts-setup]].
- **Billing thresholds** — trigger an invoice when a customer reaches a spend amount.

**Alert API example**: `stripe.billing.alerts.create({ title, alert_type: 'usage_threshold', usage_threshold: { filters: [{ type: 'customer', customer }], meter, gte: 100, recurrence: 'one_time' } })`. This is a **customer-filtered** example; the captured API examples do not establish the all-customer request shape. `One-time per-customer` fires once when the customer meets the configured threshold and does not retrigger for later usage. Webhook event: `billing.alert.triggered`. The Dashboard separately defaults to **Any customer** and offers **Specific customer**. See [[source-stripe-usage-based-billing-alerts-setup]].

**Billing thresholds — API**:

- Monetary (subscription): `billing_thresholds[amount_gte]=10000` (smallest currency unit, min 50); `reset_billing_cycle_anchor=true` to reset cycle at threshold. Dashboard supported.
- Usage (subscription item): `billing_thresholds[usage_gte]=2000`. **API only** — Dashboard not supported.

Tiers are maintained across threshold invoices (reset only at period end, unless `reset_billing_cycle_anchor=true`). Volume tiers + thresholds can produce negative line items when tier boundary is crossed after a threshold invoice — excess credit goes to customer balance.

**Billing threshold constraints.** Thresholds exclude trials. Stripe skips evaluation during the final 24 hours before the subscription ends. A monetary threshold must exceed the sum of flat rates on usage-based subscription items. Stripe excludes taxes and includes discounts and billing credits from credit grants when evaluating the amount. Each subscription can have one monetary threshold and each item one usage threshold. Thresholds exclude per-package tiered pricing. Invoiced amounts or usage can slightly exceed the threshold. The finalization grace period does not extend the reporting deadline for a threshold invoice.

The November 7, 2026 [Billing Alerts Activate API reference](https://docs.stripe.com/api/billing/alert/activate) documents reactivating an alert so it can trigger again through `POST /v1/billing/alerts/{id}/activate`. The response is the alert with its updated status. See [[source-stripe-usage-based-billing-alerts-setup]] for the dated API reference and sample.

The November 7, 2026 [Billing Alerts Archive API reference](https://docs.stripe.com/api/billing/alert/archive) says archiving an alert via `POST /v1/billing/alerts/{id}/archive` removes it from the list view and APIs and is irreversible. See [[source-stripe-usage-based-billing-alerts-setup]] for the example response.

The November 7, 2026 [Billing Alerts Create API reference](https://docs.stripe.com/api/billing/alert/create) also shows a usage-threshold request with a meter, `gte=10000` and `recurrence=one_time` that omits `usage_threshold.filters`. Its sample response is active. The API reference leaves the resulting customer scope unspecified. See [[source-stripe-usage-based-billing-alerts-setup]] for both example routes.

The November 7, 2026 [[source-stripe-api-billing-alert-notifications-object|Billing Alert Notification object reference]] distinguishes the notification record, its generating `alert` ID, and its delivered `notification_event` ID. Stripe describes limited Events API retrieval and recommends retaining the full event payload at webhook delivery time for long-term audit.

- [[source-stripe-billing-subscriptions-usage-based-legacy#Legacy billing thresholds]] — Legacy thresholds can invoice mid-cycle. The guide excludes anchor reset with `last_ever` and threshold evaluation during the final 24 hours before subscription end.

The [[source-stripe-billing-subscriptions-usage-based-analytics#December 29, 2026 · Analyze and query meter usage|December 29 Meter Usage Analytics guide]] describes a request-access public preview for customer usage over time, with dimension grouping and multiple-meter queries. Its separate per-account limit is 100 requests per second. Check `refreshed_at` for lag. The response and chart examples agree on `rows.data`, `starts_at` and `value`. The November 7 guide used `data_refreshed_at` in its freshness advice and its chart used different fields.

- [[raw/stripe-billing-subscriptions-usage-based-monitor-2026-11-07]] — Monitor usage with alerts.

- [[source-stripe-usage-based-billing-alerts-setup#September 2024 Acacia Billing Alert resource and operations|September 2024 Acacia Billing Alert resource and operations]] — Dated Billing Alert resource and REST operation launch.

- [[source-stripe-usage-based-billing-thresholds-setup#May 2025 Basil billing thresholds restoration|May 2025 Basil billing thresholds restoration]] — See the May 2025 Basil billing thresholds restoration for the dated subscription, item, and invoicing paths and the boundary with retired usage reporting.

- [[source-stripe-usage-based-billing-thresholds-setup#July 2025 Basil flexible-billing thresholds|July 2025 Basil flexible-billing thresholds]] — July 2025 Basil changelog for billing threshold compatibility on flexible Subscription Create and Update.
- [[source-stripe-billing-subscriptions-usage-based-analytics#September 2025 preview Meter Usage result fields|September 2025 preview Meter Usage result fields]] — The September 30, 2025 preview adds a paginated `rows` wrapper and changes Meter Usage Analytics request and response field names.

- [[source-stripe-billing-subscriptions-usage-based-analytics#November 2025 preview Meter Usage tenant and dimension filters|November 2025 preview Meter Usage tenant and dimension filters]] — The dated preview documents the string-array filter migration and distinguishes it from the later unversioned analytics fixtures.

## Invoice Finalization Grace Period

Default: **1 hour**. Configurable up to **72 hours (3 days)** via Dashboard → Invoice settings. Stripe advises against setting the grace period longer than the service period; for daily service, it says not to use a grace period of 24 hours or more.

**Subscription-cycle invoices** and **subscription-schedule phase-transition invoices that modify metered items** can include usage reported during the finalization grace period. Other invoices, including **threshold invoices**, use usage recorded before invoice creation. If you report a meter event after a threshold invoice is created and its timestamp falls in the period that invoice covers, Stripe excludes the usage from that invoice and every later invoice, even with an unchanged billing cycle anchor. See [[source-stripe-usage-based-billing-thresholds-setup#December 29, 2026 · Set up thresholds|December 29 billing thresholds]].

> [!warning] Contradiction
> The May capture and former summary named only cycling versus threshold invoices. The November guide adds qualifying phase transitions and warns that a mid-cycle subscription-item price change skips finalization recomputation: grace-period usage then appears on neither current nor subsequent invoices in classic or flexible subscriptions using billing meters. See [[source-stripe-usage-based-billing-configure-grace-period]].

Rules allow per-group overrides with conditions: "Invoice is from a subscription cycle", "Has a metered price", or both. When multiple rules match, the most conservative (longest) grace period wins. The first invoice of a subscription using `charge_automatically` finalizes immediately regardless of these rules; the captures do not extend this statement to first `send_invoice` invoices.

For ordinary eligible draft-invoice processing, usage timestamps must fall within that invoice's service period; a timestamp after draft creation routes usage to the next invoice. This does not override the November exceptions: usage reported beyond grace may appear in meter summaries but not the finalized or next invoice, and a mid-cycle subscription-item price change can omit grace-period usage from both current and subsequent invoices.

## Meter Event Error Handling

Stripe processes meter events asynchronously and emits **thin events** when errors occur:

| Event | Trigger |
| --- | --- |
| `v1.billing.meter.error_report_triggered` | Meter has invalid usage events |
| `v1.billing.meter.no_meter_found` | Events reference a missing/invalid meter ID |

Subscribe through a Workbench event destination with **Thin** payloads. Verify webhook signatures. The December Python example calls `event_notif.fetch_event()` and `event_notif.fetch_related_object()` to fetch the event and its meter only for `v1.billing.meter.error_report_triggered`. The `v1.billing.meter.no_meter_found` example has an empty related object. Correct and resend invalid events. See the [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Record usage for billing with the API|December 29 guide]].

Error codes (`data.reason.error_types[].code` in the full event payload. Both examples have a null top-level `reason`): `meter_event_customer_not_found`, `meter_event_no_customer_defined`, `meter_event_dimension_count_too_high`, `archived_meter`, `timestamp_too_far_in_past`, `timestamp_in_future`, `meter_event_value_not_found`, `meter_event_invalid_value`, `no_meter` (only for `v1.billing.meter.no_meter_found`).

- [[raw/stripe-api-v2-billing-meter-event-adjustments-2026-11-07]] — Meter Event Adjustments API family and operation map.

- [[raw/stripe-api-v2-billing-meter-event-adjustments-create-2026-11-07]] — Meter Event Adjustments Create reference.

- [[raw/stripe-api-v2-billing-meter-event-adjustments-object-2026-11-07]] — Meter Event Adjustments object reference.

## Sources

- [[source-stripe-usage-based-billing-how-it-works]] — dated basic Billing Meters lifecycle and six definitions, with Stripe's 2026-11-07 Metronome recommendation for new integrations and asynchronous summary qualification
- [[source-stripe-usage-based-billing-use-cases]] — pricing model navigator for pay as you go, flat fee plus overages, and credit-based pricing.
- [[source-stripe-usage-based-billing-payg]] — May and November 2026 pay-as-you-go Billing Meters guide; November recommends Metronome for new integrations while existing Billing Meters integrations need not migrate.
- [[source-stripe-usage-based-billing-flat-fee-overages]] — captured flat fee + overages example: Meter API, graduated metered and licensed prices, scoped Accounts v2/Customers v1 routes, contradictory rate wording, and qualified invoice timing
- [[source-stripe-usage-based-billing-credits]] — May and November 2026 basic Billing Meters credit-based pricing guide: invoice-time grants, scoped Accounts v2/Customers v1 routes, balance and funding examples, with Stripe's dated Metronome recommendation for new integrations
- [[source-stripe-usage-based-billing-recording-usage]] — May 2026 API, Dashboard CSV, and Amazon S3 recording routes and asynchronous processing; November 2026 adds Stripe's Metronome recommendation for new integrations while retaining the basic Billing Meters route for existing users
- [[source-stripe-usage-based-billing-meters-configure]] — meter config attributes table, Raw vs Pre-aggregated ingestion modes, immutability rule, Meter Event Adjustment API
- [[source-stripe-usage-based-billing-recording-usage-api]] — May and November 2026 API ingestion guide: meter event acceptance versus invoice inclusion, dimension and request limits, v2 streams, idempotency and thin error events
- [[source-stripe-usage-based-billing-recording-usage-dashboard]] — Dashboard ingestion: manual input + CSV upload (5 MB limit, field schema, error file workflow)
- [[source-stripe-usage-based-billing-recording-usage-s3]] — May and November 2026 Amazon S3 meter-event ingestion guide, including changed object-key guidance and dated limits
- [[source-stripe-usage-based-billing-configure-grace-period]] — May and November 2026 invoice-finalization guide: 1h default, up to 72h rules, eligible cycle/phase invoices, timestamp and price-change limits
- [[source-stripe-usage-based-billing-credits-overview]] — Billing Credits overview: May 2026 Public preview label; November 2026 capture adds a rendered relationship diagram and preserves eligibility, priority, ledger-balance cap, and void/Credit Note rules without proving GA
- [[source-stripe-usage-based-billing-credits-setup]] — billing credits setup guide: create grant (+ billable_items price-level scoping), apply to invoices, retrieve balance, list transactions, funding flow
- [[source-stripe-usage-based-billing-monitor-usage-alerts]] — Usage reported after alert creation triggers evaluation, including earlier reports. The limit is 25 alerts per meter and customer. Billing thresholds trigger invoices.
- [[source-stripe-usage-based-billing-alerts-setup]] — usage alert setup: create API, one-time per-customer type, billing.alert.triggered webhook, test clock limitation
- [[source-stripe-usage-based-billing-thresholds-setup]] — billing thresholds setup: monetary + usage APIs, reset_billing_cycle_anchor, tiers across invoices, volume tiers negative line item edge case
- [[source-stripe-usage-based-billing-manage-setup]] — UBB management: transform_quantity, mid-cycle price updates (flexible vs classic), backdated subscriptions, cancellation behavior
- [[source-github-ai]] — exact-SHA implementation evidence for Stripe LLM token metering, event payloads, and fire-and-forget delivery risk

## December 2026 documentation

- [[source-stripe-usage-based-billing-alerts-setup#December 29, 2026 · Archive a billing alert|Archive a billing alert]] — Stripe Billing Alerts Archive API reference, December 29, 2026 — irreversible archival, continued retrieval and the `2026-12-16.endive` request example.
- [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Create a Meter Event with synchronous validation|Create a Meter Event with synchronous validation]] — Stripe’s December 29, 2026 v2 Create Meter Event REST reference covers synchronous validation, numeric usage values and asynchronous processing.
- [[source-stripe-usage-based-billing-meters-configure#December 29, 2026 · Create and configure a meter|Create and configure a meter]] — December 29, 2026 Stripe Billing Meters guide to meter configuration, Sum usage offsets and Count event cancellation limits.
- [[source-stripe-usage-based-billing-monitor-usage-alerts#December 29, 2026 · Monitor usage with alerts|Monitor usage with alerts]] — December 29, 2026 Stripe guide to usage alert evaluation and billing threshold invoicing for usage-based subscriptions.
- [[source-stripe-usage-based-billing-thresholds-setup#December 29, 2026 · Set up thresholds|Set up thresholds]] — Stripe’s December 29, 2026 threshold setup guide covers subscription and item thresholds and when late meter events are permanently excluded from invoicing.
- [[source-stripe-billing-usage-based#December 29, 2026 · Usage-based billing|Usage-based billing]] — December 2026 Stripe usage-based billing overview covering Stripe secret key and token guidance for the Metronome API.

- [[source-stripe-usage-based-billing-alerts-setup#December 29, 2026 · Set up usage-based alerts|Set up usage-based alerts]] — December 29, 2026 Stripe guide to configuring one-time per-customer meter alerts and handling verified `billing.alert.triggered` webhooks.
- [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Record usage for billing with the API|Record usage for billing with the API]] — Stripe’s December 2026 API guide explains when to report metered usage for invoicing and how to batch live API v2 stream requests.
- [[source-stripe-billing-token-billing-ai-prices#December 29, 2026 · Tokens and pricing|Tokens and pricing]] — Stripe’s December 29, 2026 Metronome token pricing guide covers choosing listed models for a rate card, using `author/model` in API requests and checking cache-write rates.

- [[source-stripe-billing-subscriptions-usage-based-analytics#December 29, 2026 · Analyze and query meter usage|Analyze and query meter usage]] — Stripe Meter Usage Analytics public preview guide for updating field names and handling paginated customer usage when upgrading to `2025-09-30.preview`.

- [[source-stripe-api-billing-alert-notifications-object#December 29, 2026 · The Billing Alert Notification object|The Billing Alert Notification object]] — Stripe Billing Alert Notification object reference covering notification actions, grouping fields and delivered event IDs.

- [[source-stripe-billing-how-metronome-works-with-stripe#December 29, 2026 · How Metronome works with Stripe|How Metronome works with Stripe]] — December 2026 Stripe guide to choosing a Metronome billing pattern and linking usage invoices to Stripe payments.
- [[source-stripe-billing-metronome-invoice-payment-reference#December 29, 2026 · Metronome invoice and payment reference|Metronome invoice and payment reference]] — Stripe’s Metronome invoice and payment reference covers invoice ownership, collection failures and cross-system corrections.
- [[source-stripe-billing-set-up-metronome-with-stripe#December 29, 2026 · Set up Metronome with Stripe|Set up Metronome with Stripe]] — Setup checklist for Metronome billing with Stripe payment collection and customer linking for Stripe Subscriptions.
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration#December 29, 2026 · Scope your migration|Scope your migration]] — Stripe guide to scoping a basic usage-based billing migration to Metronome
- [[source-stripe-billing-subscriptions-usage-based-legacy#December 29, 2026 · Usage records|Usage records]] — December 2026 Stripe Usage Records guide on migration choices for legacy integrations and SDK upgrades using a pre-Basil API version pin.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide#December 29, 2026 · Migrate to billing meters|Migrate to billing meters]] — Stripe migration guide for legacy Usage Records users choosing basic Billing Meters, with Metronome recommendations and pre-Basil API requirements.
- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models#December 29, 2026 · Model usage-based pricing|Model usage-based pricing]] — Stripe’s December 2026 legacy usage-record pricing guide covers migration choices, graduated rates, combined prices and decimal amounts.
- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage#December 29, 2026 · Record usage for billing|Record usage for billing]] — Stripe’s December 2026 legacy usage-record guide covers subscription-item reporting and migration guidance for users who haven’t adopted Billing Meters.
- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade#December 29, 2026 · Upgrade your SDK without migrating from usage records|Upgrade your SDK without migrating from usage records]] — Stripe’s December 2026 guide to pre-Basil `RawRequest` pins for legacy usage records and migration choices.
- [[source-stripe-usage-based-billing-flat-fee-overages#December 29, 2026 · Set up a flat fee and overages pricing model|Set up a flat fee and overages pricing model]] — Stripe’s December 2026 flat fee and overages guide covers Billing Meters, invoice timing, conflicting rate units and Accounts v2 customer setup.
- [[source-stripe-usage-based-billing-credits-overview#December 29, 2026 · Billing credits|Billing credits]] — December 2026 Stripe Billing credits guide covering metered subscription eligibility and the differences between billing credits, customer invoice balances and cash balances.
- [[source-stripe-usage-based-billing-configure-grace-period#December 29, 2026 · Configure an invoice finalization grace period|Configure an invoice finalization grace period]] — December 2026 Stripe invoice finalization guide covering grace-period rules, draft threshold invoices and the omitted mid-cycle price-change warning
- [[source-stripe-usage-based-billing-how-it-works#December 29, 2026 · How usage-based billing works|How usage-based billing works]] — December 2026 guide to the basic Billing Meters lifecycle, asynchronous usage summaries and when Stripe recommends Metronome.
- [[source-stripe-usage-based-billing-recording-usage-s3#December 29, 2026 · Record usage for billing using Amazon S3|Record usage for billing using Amazon S3]] — December 29, 2026 Stripe guide to bulk Amazon S3 meter-event imports and Python webhook testing with the Stripe CLI.
- [[source-stripe-usage-based-billing-credits#December 29, 2026 · Set up a credit-based pricing model|Set up a credit-based pricing model]] — December 2026 Stripe guide to credit-based subscriptions with basic Billing Meters, invoice-time reconciliation and Accounts v2 customer setup.

- [[source-stripe-api-billing-meter-event-summary-object#December 29, 2026 · The Billing Meter Event Summary object|The Billing Meter Event Summary object]] — December 29, 2026 Billing Meter Event Summary object reference clarifying the inclusive start and exclusive end of the returned aggregation window.
