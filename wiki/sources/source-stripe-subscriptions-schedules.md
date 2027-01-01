---
title: "Stripe Subscription Schedules"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/billing/subscriptions/subscription-schedules"
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-subscription-schedules-2026-12-29.md"
  - "stripe-changelog-dahlia-2026-05-27-invoice-items-discount-eligibility-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-invoice-description-footer-and-custom-fields-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-07-29-subscription-schedule-phases-trial-property-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-add-invoice-items-metadata-and-period-2026-11-07.md"
  - "stripe-changelog-basil-2025-08-27-remove-schedule-phase-iterations-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-billing-cycle-anchor-resets-during-phase-computation-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-remove-iterations-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-add-schedule-phase-duration-2026-11-07.md"
  - "stripe-changelog-2019-10-17-updates-subscription-renewal-properties-2026-11-07.md"
  - "stripe-api-subscription-schedules-2026-11-07.md"
  - "stripe-api-subscription-schedules-cancel-2026-11-07.md"
  - "stripe-api-subscription-schedules-create-2026-11-07.md"
  - "stripe-api-subscription-schedules-list-2026-11-07.md"
  - "stripe-api-subscription-schedules-object-2026-11-07.md"
  - "stripe-api-subscription-schedules-release-2026-11-07.md"
  - "stripe-api-subscription-schedules-update-2026-11-07.md"
  - "stripe-billing-subscriptions-subscription-schedules-2026-11-07.md"
  - "stripe-subscriptions-schedules-2026.md"
tags: [stripe, billing, subscriptions, subscription-schedules, phases, proration, installments]
---

## December 29, 2026 · Subscription schedules

Use a Stripe subscription schedule to create a subscription or manage an existing one through sequential phases. Stripe applies each phase automatically when the preceding phase ends.

- API updates must include all current and future phases and resend settings you want to retain. Updating the active phase also changes the subscription. The limit is 10 current and future phases combined.
- Use top-level `proration_behavior` for current-phase billing changes and the incoming phase’s setting for transitions. Release a schedule to preserve an existing subscription. Canceling the schedule also cancels its associated subscription.

On 2026-11-07, the guide described Accounts v2 as generally available for Connect users and included worked use cases on the same page (lines 19, 243 and 513–989). On 2026-12-29, it also names Global Payouts under general availability and directs readers to a separate Use cases page (lines 19 and 243). Both captures require preview participants to specify a preview version and retain the same phase update rules and limit (lines 243, 318–320 and 433 in both).

Evidence — [[raw/stripe-billing-subscriptions-subscription-schedules-2026-12-29|Subscription schedules, December 29]] · Create subscription schedules, lines 233–293. Update subscription schedules, lines 312–320 and 367–375. Limitations and Dashboard limitations, lines 431–453.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's subscription schedules create a subscription or attach to an existing one, then apply sequential phases to automate changes over time. Only one phase is active at a time; a schedule can have up to 10 current and future phases. The November 2026 guide describes Dashboard and API workflows for creating, editing, previewing, and canceling schedules; it documents release through the API. The May 2026 capture said the Dashboard feature required the classic Subscription editor and that the editor choice persisted for 30 days. Treat that as dated UI guidance, not a current universal availability rule.

## Core concepts

- A phase supplies its configuration when it starts. After the final phase, `end_behavior` can release or cancel the schedule; consequences depend on whether a subscription exists.
- API release accepts a schedule ID in `not_started` or `active` state, removes the schedule and remaining phases, preserves an existing subscription, and creates none if the schedule has not started. API cancellation also accepts those states; with an active subscription, it cancels the associated subscription immediately. Dashboard deletion before the start cancels the schedule before a subscription is created.
- The first invoice for a schedule-created subscription with `collection_method=charge_automatically` behaves like a recurring invoice rather than immediately finalizing as in the guide's direct-creation comparison. In the `start_date=now` example, it begins as `draft`, remains editable for about an hour, then advances to `open` or `paid` depending on asynchronous payment outcome. The capture does not verify an actual payment or settlement.

- [[source-stripe-api-subscriptions-create]] — The November direct Create API describes finalization during automatic-collection creation and routes draft-first creation to schedules. The May lifecycle and November Schedule guides describe different initial states.

### November 2026 Subscription Schedule API events

The [November 7 API family](https://docs.stripe.com/api/subscription_schedules) describes a schedule as a way to predefine subscription changes. Its operation map links Create and Update, Retrieve and List, and the separate Cancel and Release actions (raw lines 7–31 and 56–58).

`subscription_schedule.aborted` occurs when the schedule is canceled because the underlying subscription was canceled for delinquency. `subscription_schedule.expiring` occurs seven days before schedule expiry. The family also lists `subscription_schedule.canceled`, `.completed`, `.created`, `.released` and `.updated` for their corresponding schedule lifecycle events. The seven-day description concerns event occurrence. Delivery timing is unspecified (raw lines 33–54).

- [[raw/stripe-api-subscription-schedules-retrieve-2026-11-07]] — Retrieve a Subscription Schedule by schedule ID.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Cancel API]] — Schedule Cancel API eligibility, active-subscription effects and separately scoped invoice options.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Create API]] — Create Schedule API configuration and first-invoice scope.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule List API]] — List filters with test-clock scope and the `canceled_at` wording caveat.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Object]] — Schedule status, linked Subscription and documented end-behavior fields.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Release API]] — Schedule Release eligibility, retained Subscription and optional preservation of its cancellation date.

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule Update API]] — Rules for updating schedules and separate proration behavior.

### November 2026 Subscription Schedule Cancel API

The [November 7 Cancel reference](https://docs.stripe.com/api/subscription_schedules/cancel) documents `POST /v1/subscription_schedules/{id}/cancel` with a required schedule ID. Only `not_started` and `active` schedules are eligible. Canceling also immediately cancels the associated Subscription if the schedule has an active Subscription. The returned schedule is `canceled` and `canceled_at` records the current time (raw lines 5–7, 22–26 and 101–114).

For an `active` schedule, `invoice_now` controls whether to generate a final invoice containing any un-invoiced metered usage and new or pending proration invoice items, and `prorate` controls cancellation proration. Both default to `true` (raw lines 106–110). The `2026-10-28.endive` request illustrates test-mode cancellation with `subscription=null`. It supplies no active-schedule invoice or collection outcome (raw lines 22–26, 59–60 and 92–99).

See [[stripe-subscriptions-schedules#Release vs cancel]] for the schedule action distinction and [[source-stripe-subscriptions-cancel#Cancellation paths]] for the separate direct Subscription workflow.

### November 2026 Subscription Schedule List API

The [November 7 List reference](https://docs.stripe.com/api/subscription_schedules/list) documents `GET /v1/subscription_schedules`. It lists separate optional `customer` and `customer_account` selectors. Omitting `customer` excludes schedules for Customers with an attached test clock. The capture does not say whether supplying `customer_account` alters this rule (raw lines 99–114).

The optional date filters include `created`, `completed_at` and `released_at`. The `canceled_at` description says “created canceled the given date interval”, leaving the precise date filter wording unresolved. `scheduled` filters for schedules that have not started. For pagination, `ending_before` moves to the preceding page and `starting_after` moves to the next. `limit` accepts 1–100 and defaults to 10. The returned `data` array is empty when no more schedules are available (raw lines 101–108 and 116–133).

The `2026-10-28.endive` secret-key fixture sets `limit=3` and shows one non-live `not_started` schedule with `subscription=null` and `test_clock=null`. It does not exercise either identity selector (raw lines 11–16, 20–25, 54–56 and 88–97).

### November 2026 Subscription Schedule Object

The [November 7 object reference](https://docs.stripe.com/api/subscription_schedules/object) defines `subscription_schedule` with statuses `not_started`, `active`, `completed`, `released` and `canceled`. For an active schedule, `current_phase` gives the current phase start and end. `billing_mode` applies to future operations on the schedule, and the object exposes separate Customer and Account owner fields (raw lines 18–43 and 78–85).

When the schedule is released, `released_at` records the time and `released_subscription` identifies the formerly managed Subscription. The separate nullable, expandable `subscription` identifies the Subscription currently managed by the schedule (raw lines 72–88).

For `end_behavior`, the prose defines `release` as the default that keeps the underlying Subscription running and `cancel` as ending it. The enum also lists `none` and `renew` without defining their effects. The empty JSON fixture provides no example populated object or evidence of accepting either value on writes (raw lines 5–11 and 48–58).

- [[source-stripe-subscriptions-schedules#October 2019 Subscription Schedule renewal behavior]] — Separate October 2019 readback and renewal behavior for legacy schedules.

- [[source-stripe-api-invoices-object#December 2024 Acacia automatic tax disabled reason]] — 2024-12-18.acacia reference. Invoice, Subscription and Subscription Schedule automatic-tax disabled_reason fields.

### October 2019 Subscription Schedule renewal behavior

The [October 17, 2019 changelog note](https://docs.stripe.com/changelog/2019-10-17/updates-subscription-renewal-properties), captured November 7, 2026, renames `renewal_behavior` to `end_behavior` and removes `renewal_interval` (raw lines 9–12). Reading under the described version returns `end_behavior=cancel` for a schedule previously written with `renewal_behavior=none`. A schedule previously set to `renewal_behavior=renew` still reads back `end_behavior=renew` under that version. This legacy `renew` state is read-only. The note says callers can no longer set `end_behavior=renew` or update `renewal_interval` (raw lines 14–18).

The REST matrix links later `2024-06-20` references and separately shows a type comparison under the old `SubscriptionSchedule.renewal_behavior` name. The REST upgrade header uses `Stripe-Version: 2019-10-17` (raw lines 22–32 and 101–108). The dated readback rule addresses historical schedules. See the [[#November 2026 Subscription Schedule Object|November Schedule Object]], [[#November 2026 Subscription Schedule Create API|Create]] and [[#November 2026 Subscription Schedule Update API|Update]] passages for their enum and write-evidence scope. See [[stripe-subscriptions-schedules#Key behaviors|Subscription Schedule behaviors]] and the [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive]] for related navigation.

### November 2026 Subscription Schedule Release API

The [November 7 Release reference](https://docs.stripe.com/api/subscription_schedules/release) documents `POST /v1/subscription_schedules/{id}/release` for `not_started` or `active` schedules. Release stops scheduling phases immediately and keeps an existing Subscription in place. If there is a managed Subscription, the schedule's `subscription` property is removed and its ID is set on `released_subscription` (raw lines 5–7 and 20–26).

The schedule ID is required. Optional `preserve_cancel_date` keeps a cancellation set on the Subscription by the schedule. The reference gives no default on omission. It returns a `released` schedule with the current time in `released_at`. The `2026-10-28.endive` secret-key fixture shows a test-mode schedule with both Subscription pointers null, so it does not illustrate transfer of an existing Subscription ID (raw lines 59–60, 92–99 and 101–111). See [[stripe-subscriptions-schedules#Release vs cancel]] for the separate actions.

## Phase attributes

- `duration.interval` plus `duration.interval_count` is recommended over manually setting `start_date` and `end_date`.
- `iterations` counts billing periods, including for installment examples.
  The `iterations` request pattern here is historical for the three operations in [[#September 2025 Clover schedule iterations removal]].

- [[source-stripe-subscriptions-schedules#July 2025 Basil schedule phase duration]] — July Basil duration replacement and the historical iterations scope.

- `trial_end` can end before the phase end or at the phase end.
- A phase can configure items, discounts, quantities, billing cycle anchor, taxes, and metadata, subject to the particular API or Dashboard path.

- [[raw/stripe-changelog-2019-11-05-nests-subscription-schedule-settings-2026-11-07]] — 2019-11-05 archived Stripe API reference. Subscription Schedule settings nesting.

- [[raw/stripe-changelog-2020-08-27-renames-phases-attributes-subscription-schedules-2026-11-07]] — 2020-08-27 archived Stripe API reference. Subscription Schedule phase attribute renames.

- [[source-stripe-subscriptions-trial-offers#March 2026 preview subscription item trial offers]] — 2026-03-25.preview reference. Dated trial offer fields across named subscription, invoice and schedule operations.

- [[source-stripe-billing-subscriptions-quantities#August 2026 Dahlia flexible subscription item limits]] — 2026-08-26.dahlia reference. Dated subscription item limits and conflicting earlier guidance.

### July 2025 Basil schedule phase duration

The `2025-07-30.basil` changelog adds time-based phase `duration` for mixed-interval subscription schedules. A duration specifies a length and an interval of `day`, `week`, `month`, or `year`. Stripe marks the older `iterations` parameter deprecated and directs mixed-interval schedule Create and Update callers to use `duration`. The note gives no removal date or validation rules for supplying both. (July raw lines 7–21.)

The REST row adds `duration` to request `phases[]` on Subscription Schedule Create and Update, and to `schedule_details.phases[]` on [[source-stripe-api-invoices-create-preview#Overview|Invoice Create Preview]]. Preview is a prospective request. The row does not describe a response change or confirm a live phase transition. PHP lists no SDK change; Go and .NET list phase bindings without a separate Update binding in their rows. The direct REST upgrade used `Stripe-Version: 2025-07-30.basil`. (July raw lines 25–29 and 43–80.)

### September 2025 Clover schedule iterations removal

The September 30, 2025 Clover release removes `iterations` on [[#November 2026 Subscription Schedule Create API|Subscription Schedule Create]] and [[#November 2026 Subscription Schedule Update API|Update]] at `phases[]`, and from [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]] at `schedule_details.phases[]`. Stripe requires `duration` for phase length on these requests and says sending `iterations` returns an error. The note supplies no error code or response body and describes no response-field removal or migration of stored Schedules.

The before example pins `2025-08-27.basil` and sends `phases[0][iterations]=3`. Its after example supplies `duration.interval=month` and `duration.interval_count=3` for that scenario and omits an explicit API header. It illustrates a three-month phase rather than a general conversion formula. The direct upgrade specifies `Stripe-Version: 2025-09-30.clover`. The Go and .NET change rows list Invoice Preview and a Schedule phase binding linked to Create. The named REST removal includes Schedule Update as well.

### August 2025 Basil schedule invoice item metadata and period

The August 27, 2025 Basil changelog lets integrations attach `metadata` to a one-off item when configuring `add_invoice_items`. Set its `period.start` and `period.end` to override default subscription billing-cycle dates for revenue recognition. Examples of timestamp selectors include `max_item_period_start` and `min_item_period_end` on subscriptions and `phase_start` and `phase_end` on schedules. This is invoice-item metadata. Parent phase metadata follows the separate merge rules below. The release gives no exhaustive selector list, validation rules or example recognition result. (Changelog raw lines 9–13.)

The REST row adds `metadata` and `period` to `add_invoice_items[]` on Subscription Create and Update, to `phases[].add_invoice_items[]` on Schedule Create, Update and the Schedule object, and to `schedule_details.phases[].add_invoice_items[]` in [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]]. That last entry is a prospective input. The direct header is `Stripe-Version: 2025-08-27.basil`. Go and .NET list preview, object and Create-linked bindings without dedicated Update rows. PHP lists no binding change. (Changelog raw lines 17–29 and 31–80.)

### May 2026 Dahlia add-on invoice item discount eligibility

The May 27, 2026 Dahlia release adds optional `discountable` to each named add-on invoice item. Omitting it keeps the item eligible for discounts. Set `discountable=false` to exclude that item. The REST table lists the input at these locations:

- Subscription Create and Update: `add_invoice_items[].discountable`.
- Subscription Schedule Create and Update: `phases[].add_invoice_items[].discountable`.
- [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]]: `schedule_details.phases[].add_invoice_items[].discountable`.

The Subscription Schedule object separately returns `phases[].add_invoice_items[].discountable`. The preview entry concerns a prospective request. The changelog leaves proration treatment, discount allocation and invoice issuance unspecified. The direct REST upgrade uses `Stripe-Version: 2026-05-27.dahlia`. See [[source-stripe-subscriptions-invoices#Adding items to invoices|adding items to invoices]] for the related item routes.

### August 2025 preview schedule iterations removal

The August 27, 2025 preview changelog removes `iterations` as a phase-length request parameter from [[#November 2026 Subscription Schedule Create API|Schedule Create]] and [[#November 2026 Subscription Schedule Update API|Schedule Update]] at `phases[]`, and from [[source-stripe-api-invoices-create-preview#Next invoice or recurring estimate|Invoice Create Preview]] at `schedule_details.phases[]`. Stripe directs Create and Update callers to use `duration`. The direct API upgrade uses `Stripe-Version: 2025-08-27.preview`. This follows the separate July Basil addition and deprecation described above.

The Ruby, Python, Java, and Node.js tables show all three bindings. The Go and .NET tables each list an Invoice Preview phase binding and a Schedule phase binding, and the PHP SDK is marked unaffected. The preview note gives no rejection status or code, conversion rule for existing schedules, or response-field change. Invoice preview is a prospective calculation.

### September 2025 Clover schedule phase end computation

Beginning with the September 30, 2025 Clover change, [[#November 2026 Subscription Schedule Create API|creating a Schedule]] without an explicit phase `end_date` takes changes to `billing_cycle_anchor` into account when computing that date. The previous calculation used only `interval`, `interval_count`, and the previous phase’s `end_date`. An integration relying on computed dates can therefore see different values for a newly created schedule when the end date is omitted. Existing schedules are outside the change’s stated scope.

The direct API upgrade uses `Stripe-Version: 2025-09-30.clover`. The note supplies no exact revised formula, rounding rule, worked phase dates, or error behavior. See [[source-stripe-subscriptions-billing-cycle|the billing-cycle guide]] for the separate Subscription anchor rules.

### July 2026 Dahlia subscription schedule phase trial

The July 29, 2026 Dahlia changelog adds `SubscriptionSchedule.phases[].trial` in the REST response. The Boolean indicates a full trial phase, during which the customer is not charged. Separately, the prose says [[source-stripe-subscriptions-schedules#Updating schedules|Schedule Update]] now accepts `trial=true` with `trial_end` when `trial_end` equals the phase’s end date. Previously the pair was treated as mutually exclusive and caused an error. The new condition lets integrations read and write back these fields together in that case. (Changelog raw lines 9–23.)

Direct REST uses `Stripe-Version: 2026-07-29.dahlia`. The note gives no specific mismatch error, behavior for `trial=false`, separate Create allowance or observed invoice or payment outcome. See [[stripe-subscriptions-schedules#Phase configuration|Phase configuration]]. (Changelog raw lines 9–23 and 69–78.)

## Two proration behavior settings

| Setting | Scope | Values |
|---|---|---|
| Top-level `proration_behavior` | A schedule update affecting the current phase | `create_prorations` (default), `none`, `always_invoice` |
| Per-phase `proration_behavior` | Proration when entering that phase | Same three values |

- [[raw/stripe-changelog-2020-08-27-deprecates-prorate-parameters-subscriptions-2026-11-07]] — 2020-08-27 archived Stripe API reference. Subscription and schedule proration-parameter migration.

## Phase attribute inheritance and tax

Five attributes can be set at both `default_settings` and phase level: `automatic_tax`, `billing_thresholds`, `collection_method`, `default_payment_method`, and `invoice_settings`. A phase value overrides the schedule default; absent both, customer or account defaults apply.

To use manual `default_tax_rates` for a phase, set its `automatic_tax.enabled=false`, including when the schedule default might later enable automatic tax. Manual tax rates and enabled automatic tax cannot apply to the same phase; remove manual rates to enable automatic tax. Enabling automatic tax directly on a subscription with an attached schedule updates its current phase and the schedule default. Future phases with no explicit setting inherit that changed default. Retained manual rates on such a phase do not become a fallback if automatic tax calculation fails.

- [[source-stripe-usage-based-billing-thresholds-setup#May 2025 Basil billing thresholds restoration]] — 2025-05-28.basil reference. Billing threshold restoration and distinct legacy usage retirement.

### July 2026 Dahlia invoice customization and schedule phases

The July 29, 2026 Dahlia changelog adds `description`, `footer` and `custom_fields` for generated invoices. Stripe says these settings apply automatically to invoices generated by the schedule or quote. Purchase order numbers and project codes are examples. The change concerns the resulting invoice’s presentation. See [[source-stripe-api-quotes-create#Overview|Quote Create]] for the Quote’s separately documented template and [[stripe-billing-quotes#Resulting billing objects|resulting billing objects]] for the Quote flow (changelog raw lines 9–15).

| Resource | Create and Update inputs and returned object branches |
| --- | --- |
| Quote | `invoice_settings` |
| Subscription Schedule | `default_settings.invoice_settings` and `phases[].invoice_settings` |

The REST and seven SDK tables list those inputs and readback branches. Direct REST upgrade uses `Stripe-Version: 2026-07-29.dahlia`. The changelog leaves field-by-field merging between Schedule defaults and phases, clearing, previously generated invoices and rendering limits unspecified. The [[source-stripe-subscriptions-invoices#June 2026 Dahlia subscription invoice descriptions, footers and custom fields|June Subscription release]] covers the separate Subscription resource. See [[source-stripe-api-changelog#Named release families and preview companions|API changelog navigation]] (changelog raw lines 19–76).

## Phase metadata rules

- A non-empty phase metadata value adds or updates the key on the subscription when that phase begins.
- An empty value unsets that key on the subscription.
- Direct edits to subscription metadata do not update the current phase metadata.

## Updating schedules

- [[source-stripe-subscriptions-schedules#July 2026 Dahlia subscription schedule phase trial]] — Dated Schedule Update condition for combining `trial=true` and `trial_end`.

Pass all current and future phases on an update; past phases are response-only. Re-send previously configured parameters that must remain: omitted values are unset for the existing phase. An active-phase update also updates the underlying subscription. The 10-phase limit counts current and future phases, not past phases.

- [[source-stripe-billing-subscriptions-pause-schedules]] — Billing subscriptions pause schedules.

- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — November Usage Records-to-Meters transition example with Subscription Schedules.

### November 2026 Subscription Schedule Update API

The [November 7 Update reference](https://docs.stripe.com/api/subscription_schedules/update) documents `POST /v1/subscription_schedules/{id}` with a required schedule ID and returns the updated schedule on success. Adjacent phases share their end and start boundaries. The endpoint says past phases can be omitted (raw lines 5–7, 22–27, 101–105 and 125–142).

`pause_schedules` accepts one entry for pause and optional resume behavior. Provide its `key` to update an existing pause schedule. Omit `pause_schedules` to keep that schedule, or send an empty string to clear it (raw lines 122–123). See the [[stripe-subscriptions#Server SDK 23.0.0 Pause and Billing Contracts|versioned server SDK contract]] and [[source-stripe-subscriptions-pause#Three pause-like behaviors compared|separate pause and collection controls]].

For billing changes to the current phase, top-level `proration_behavior` defaults to `create_prorations`, leaving applicable items for the next invoice. `always_invoice` creates an invoice immediately for any prorations, and `none` creates no prorations. The phase-entry setting has a separate scope (raw lines 128–138). See [[#Two proration behavior settings]].

`end_behavior` prose defines default `release` as preserving the underlying Subscription and `cancel` as ending it. The enum also lists `none` and `renew` without explaining them. Both the fixture's prerequisite Create and its `2026-10-28.endive` secret-key Update request supply `end_behavior=release`. The non-live response shows a `not_started` schedule with no associated Subscription, leaving a change in end behavior and actual release unverified (raw lines 17–18, 22–27, 60–99 and 107–117).

- [[source-stripe-billing-subscriptions-pause-schedules#Action statuses and resumption invoices]] — Exact November schedule-based immediate resume guide and outcome boundaries.

- [[source-stripe-subscriptions-schedules#October 2019 Subscription Schedule renewal behavior]] — Separate October 2019 readback and renewal behavior for legacy schedules.

- [[raw/stripe-changelog-endive-2026-09-30-pause-subscription-2026-11-07]] — 2026-09-30.endive reference. Dated subscription Pause release and separate Resume and Schedule Update routes.

## Direct subscription updates on schedule-attached subscriptions

A direct subscription edit can be overwritten when a later schedule phase begins. Stripe recommends the Subscription Schedule API for scheduled changes and keeping schedule IDs with subscription IDs; a released schedule ID can be discarded after the `subscription_schedule.released` event. Dashboard edits, where available, update the attached schedule.

Direct edits to `items`, `discounts`, `tax_rates`, `trial_end`, `trial_settings`, `trial_start`, `application_fee_percent`, `add_invoice_items`, or `automatic_tax` **might** automatically create a new phase. The guide's concrete item-deletion example splits the active phase into an ended two-item phase and a new one-item phase. Subscription metadata edits do not propagate to the schedule.

## Creation and use cases

1. **Future start** — `start_date` in the future creates the subscription when that date arrives.
2. **Backdate** — a past `start_date` creates the subscription immediately and bills elapsed time; the application controls access to digital content. Backdating alone is not an access grant.
3. **Attach to an existing subscription** — `from_subscription` creates one phase based on the current billing period and configuration, without proration invoice items from the migration.
4. **Upgrade, downgrade, change price or quantity** — configure successive phases; the guide's single-item downgrade is an example, not a general template.
5. **Coupons and tax changes** — configure phase-specific discounts or tax settings while observing automatic/manual tax exclusions.
6. **Reset billing cycle anchor** — use `billing_cycle_anchor: phase_start` in the illustrated transition.
7. **Installments** — use `iterations` and a suitable `end_behavior`; the May and November guides illustrate one-off `price_data` amounts.
   The installment examples’ `iterations` request is historical for the Clover removal routes above. Use that section for the documented replacement.
8. **Keep billing after a final phase** — the Dashboard examples set the last phase to **Forever**. A finite Dashboard final end date cancels the subscription at that date. For fixed-duration release without canceling the subscription, the November guide uses the API with `end_behavior=release`.

- [[source-stripe-billing-subscriptions-sales-led-billing#Quote, negotiate and deploy a deal]] — November sales-led workflow with an adjusted schedule after agreement.

### November 2026 Subscription Schedule Create API

The [November 7 Create reference](https://docs.stripe.com/api/subscription_schedules/create) documents `POST /v1/subscription_schedules` and returns a schedule on success. Each customer can have up to 500 active or scheduled subscriptions. The reference lists optional `customer` and `customer_account` identifiers. `start_date` accepts `now` or a Unix timestamp for a past or future start. Adjacent phases share a boundary, and `pause_schedules` supports one entry for pause and optional resume settings (raw lines 5–7, 20–31, 107–119 and 139–150).

`from_subscription` puts an existing Subscription under schedule management using its items and renewal interval. When supplying it, omit other parameters, including phase values. The reference recommends two calls if the new schedule also needs modifications (raw lines 133–134).

For `end_behavior`, the prose defines `release` as the default that preserves the Subscription, and `cancel` as ending the Subscription. The enum also lists `none` and `renew` without definitions. Refer to the endpoint's own wording when interpreting those enum entries (raw lines 121–131).

The `2026-10-28.endive` fixture requests a one-month phase. The test-mode `not_started` response instead shows phase boundaries `1787130418` and `1818666418`, 365 days apart, and no Subscription. This example does not establish the resulting duration for the request (raw lines 20–31, 64–78 and 90–105).

- [[source-stripe-subscriptions-schedules#October 2019 Subscription Schedule renewal behavior]] — Separate October 2019 readback and renewal behavior for legacy schedules.

- [[source-stripe-subscriptions-schedules#September 2025 Clover schedule phase end computation]] — 2025-09-30.clover reference. Dated schedule phase end calculation for omitted end dates.

## Preview and Dashboard boundaries

The API can preview an existing schedule with an invoice preview using its schedule ID, or preview proposed phases through `schedule_details.phases`. Preview is prospective and does not establish invoice finalization or payment. Dashboard paths in the November capture include create, edit, preview, and cancel; release is shown through the API. Dashboard availability for every account or editor variant is not established by this capture.

The May capture's Node.js snippets remain dated examples; the November capture mainly uses curl and includes a Ruby downgrade example. The sample-language change does not establish SDK deprecation.

- [[source-stripe-billing-subscriptions-pause-schedules#Replace, edit, preview or remove]] — Exact schedule pause update and preview workflow.

## Related pages

- [[stripe-subscriptions-schedules]] — concept page
- [[stripe-subscriptions]] — concept page
- [[stripe-subscriptions-prorations]] — proration behavior
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-billing-subscriptions-subscription-schedules-2026-12-29|December 29, 2026 · Subscription schedules]]

- [[raw/stripe-changelog-dahlia-2026-05-27-invoice-items-discount-eligibility-2026-11-07|May 2026 add-on invoice item discount eligibility changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-invoice-description-footer-and-custom-fields-2026-11-07|July 2026 Dahlia Subscription Schedule and Quote invoice customization changelog]]
- [[raw/stripe-changelog-dahlia-2026-07-29-subscription-schedule-phases-trial-property-2026-11-07|July 29, 2026 Dahlia subscription schedule phase trial changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-add-invoice-items-metadata-and-period-2026-11-07|August 27, 2025 Basil schedule invoice item metadata and period changelog]]
- [[raw/stripe-changelog-basil-2025-08-27-remove-schedule-phase-iterations-2026-11-07|August 27, 2025 preview schedule iterations removal changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-billing-cycle-anchor-resets-during-phase-computation-2026-11-07|September 30, 2025 Clover schedule phase end computation changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-remove-iterations-2026-11-07|September 30, 2025 Clover schedule iterations removal changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-add-schedule-phase-duration-2026-11-07|July 30, 2025 Basil schedule phase duration changelog]]
- [[raw/stripe-changelog-2019-10-17-updates-subscription-renewal-properties-2026-11-07|October 17, 2019 Subscription Schedule renewal change, captured November 7, 2026]]
- [[raw/stripe-api-subscription-schedules-2026-11-07|Subscription Schedules API family, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-cancel-2026-11-07|Cancel a Subscription Schedule API, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-create-2026-11-07|Create a Subscription Schedule API, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-list-2026-11-07|List Subscription Schedules API, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-object-2026-11-07|Subscription Schedule object API, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-release-2026-11-07|Release a Subscription Schedule API, captured 2026-11-07]]
- [[raw/stripe-api-subscription-schedules-update-2026-11-07|Update a Subscription Schedule API, captured 2026-11-07]]
- [[stripe-billing-subscriptions-subscription-schedules-2026-11-07]] — Stripe guide captured 2026-11-07 (989 lines)
- [[stripe-subscriptions-schedules-2026]] — Stripe guide captured 2026-05-13 (1170 lines)
