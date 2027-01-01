---
title: "November 2026 Public Stripe Thin Event Types"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/event-types"
raw_files:
  - "stripe-api-v2-core-events-event-types-2026-12-29.md"
  - "stripe-changelog-endive-2026-09-30-thin-events-for-api-v1-resources-generally-available-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-treasury-transaction-property-for-money-management-transaction-update-events-2026-11-07.md"
  - "stripe-changelog-clover-2025-11-17-event-generation-failure-alert-2026-11-07.md"
  - "stripe-changelog-clover-2025-12-15-payout-method-created-event-2026-11-07.md"
  - "stripe-changelog-basil-2025-07-30-payout-method-updated-webhook-event-2026-11-07.md"
  - "stripe-api-v2-core-events-event-types-2026-11-07.md"
tags: [stripe, api-v2, thin-events, webhooks, event-types]
---

## December 29, 2026 · Types of events

Stripe’s public thin event catalog maps `v1.*` and `v2.*` event names to their triggers. The December capture adds 151 event types, including PaymentIntent capture and reauthorization, Account connections, claimable sandboxes and account evaluation signals.

- For thin notifications, fetch the versioned event from the API or the resource’s current state during processing. The payload is unversioned. Stripe sends `v1.account.application.authorized` and `v1.account.application.deauthorized` only to the related application (lines 7, 11–12).
- Distinguish `v1.payment_intent.requires_capture` from `v1.payment_intent.requires_reauthorization`. The former indicates an authorization ready for capture. The latter requires renewal before capture. Only `v1.payment_intent.succeeded` among these three indicates completed payment (lines 296–298).

On 2026-11-07 the catalog listed 269 `v1.*` and 57 `v2.*` types (lines 11–279, 280–336). On 2026-12-29 it retained those types and added 141 `v1.*` and 10 `v2.*` types (lines 11–420, 421–487). The additions include payment attempt capture and refund stages, Account connection and disconnection, claimable sandbox events and Signals. The processing requirement stayed the same (both captures, line 7). These dates establish documentation changes only.

Evidence — [[raw/stripe-api-v2-core-events-event-types-2026-12-29|Types of events, December 29]] · Types of events, line 7. API event types, lines 11–26, 50–93, 107–155, 220–321, 346–382, 392–402, 419–420, 425–449 and 485–487.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Thin events for v1 and v2 resources

The November catalog lists public thin events for both v1 and v2 resources. The list evolves. Thin notification payloads are unversioned. During processing, Stripe says to fetch the versioned event from the API or fetch the resource's current state. Use the event for event-specific details and the resource lookup for its current state. (Catalog raw line 7.)

> [!warning] Contradiction
> The [November API v2 overview](https://docs.stripe.com/api-v2-overview) says some v1 APIs generate thin events in its namespace comparison, then says in Limitations that Stripe generates thin events only with v2 endpoints and resources. This catalog explicitly covers both resource namespaces and lists named `v1.*` thin events. It establishes dated coverage of those entries. The broader overview wording remains inconsistent. The separate public v1 snapshot catalog describes another payload format. (Catalog raw line 7 and lines 11–279. Overview raw lines 25–27 and 212–215.)

### September 2026 Endive thin events for v1 resources

The September 30, 2026 Endive release makes thin events generally available for supported API v1 resources. To migrate a destination, select **Thin** when creating or updating it and subscribe to supported `v1.*` event types. For example, use `v1.customer.created` in place of the snapshot event `customer.created`. Update the handler to retrieve the complete event or the related resource’s latest state (Endive changelog raw lines 5–23).

The notification’s `related_object` identifies the affected resource and API path. Fetch that resource for current state and the complete event for event-specific information. The v2 Event’s `snapshot_event` identifies the corresponding v1 snapshot event when present. When available, `changes` captures before and after values, which the release compares with v1 `previous_attributes`. See [[source-stripe-api-v2-core-events-object#Event envelope and references|Event envelope and references]] and [[stripe-thin-events#Payload and retrieval|thin event payload and retrieval]] (Endive changelog raw lines 9–21).

The REST table adds `snapshot_event` to the v2 Event object and `customer` and `subscription` to `EventsV1InvoiceUpcomingEvent`. Use changelog raw lines 34–97 for the exact added event-class inventory and the November catalog below for its own dotted event types and triggers. Direct REST uses `Stripe-Version: 2026-09-30.endive` for the upgrade. The release establishes coverage for supported events and leaves overall snapshot parity, event-specific field presence, delivery order and retries unspecified. The November overview discrepancy above remains a separately dated documentation issue (Endive changelog raw lines 27–97 and 603–612).

## Trigger and family locators

| Family | Examples and raw locations |
| --- | --- |
| Connect and Billing on v1 resources | `v1.account.application.authorized` and `v1.account.application.deauthorized` route only to the related application, lines 11–12. `v1.billing.meter.error_report_triggered` and `v1.billing.meter.no_meter_found` distinguish invalid from missing-meter async usage cases, lines 26–31. |
| Payments, subscriptions, and invoices on v1 resources | Delayed payment success/failure appear as separate Checkout entries, lines 37–53. Subscription item, status and trial events are in lines 73–93. Invoice and InvoicePayment entries are in lines 131–156. Payout expected availability and possible later failure are in lines 199–204. |
| Other v1 resources | Financial Connections and Identity, lines 103–130. Issuing and PaymentIntents, lines 162–192. Refunds, Test Clocks, Top-ups and Transfers, lines 234–236 and 267–279. |
| Commerce and Core on v2 resources | Commerce import outcomes distinguish outright failure and processing with some row errors, lines 280–283. Core account configurations, Account Link, Person, and `v2.core.event_destination.ping` are in lines 284–301. |
| Money Management on v2 resources | Financial address activation/failure in lines 305–306. InboundTransfer availability and bank-debit states in lines 307–312, OutboundPayment events are in lines 313–319, PayoutIntent events in lines 320–326, and PayoutMethod creation and update in lines 327–328. `v2.money_management.received_credit.available` and `v2.money_management.received_credit.succeeded` have separate entries. `v2.money_management.received_credit.returned` covers reversal, return to originator and balance deduction, lines 329–332. |

Use the exact event row for the trigger. The taxonomy supplies no delivery ordering, enrollment or settlement guarantees.

- [[raw/stripe-api-v2-money-management-outbound-payments-event-types-2026-11-07]] — Money Management v2 Outbound Payments event identifiers and triggers.

- [[raw/stripe-api-v2-money-management-inbound-transfers-event-types-2026-11-07]] — Money Management v2 Inbound Transfers event identifiers and triggers.

- [[raw/stripe-api-v2-money-management-received-credits-event-types-2026-11-07]] — Money Management v2 Received Credits event identifiers and triggers.

- [[source-stripe-api-v2-core-events-object#November 2025 preview thin event envelope changes]] — 2025-11-17.preview reference. Dated thin event envelope and reference changes.

- [[source-stripe-usage-based-billing-recording-usage-api#April 2026 preview Billing Meter event value precision]] — 2026-04-22.preview reference. Dated meter event precision and validation error scopes.

### September 2026 preview Treasury transaction pointer on Money Management events

The September 30, 2026 preview adds optional `data.treasury_transaction` on `v2.money_management.transaction.updated`. When present, this value is the corresponding [[stripe-treasury-transactions#Transactions|Treasury Transaction]] ID. Stripe says integrations can use it to correlate the Money Management v2 update with its Treasury counterpart for reconciliation without a separate lookup to establish that link. The REST row names `EventsV2MoneyManagementTransactionUpdatedEvent` (preview raw lines 9–21).

The release leaves the presence rule, full notification payload, current Treasury object contents, delivery behavior, settlement, and effects on other events or API versions unspecified. Direct REST uses `Stripe-Version: 2026-09-30.preview` for the upgrade and the instructions separately address webhook endpoint versions. See [[stripe-money-management-v2#Events and states|Money Management v2 events and states]] and [[stripe-index#Core Events API (v2)|Core Events API v2 navigation]] (preview raw lines 65–74).

### July 2025 preview Global Payouts payout method update event

The July 30, 2025 changelog adds `v2.money_management.payout_method.updated` for Global Payouts. It triggers when a v2 Payout Method changes. Stripe gives updates to credentials such as a bank account as a notification use case. The prose describes visibility into defaults-hash field changes. The REST row separately adds `bank_account_type` to `PayoutMethod.bank_account`, with `checking` and `savings` as examples in the prose. The note gives no notification payload, changed-field diff structure or delivery guarantee. (Changelog raw lines 9–31.)

The REST event table uses the label `V2MoneyManagementPayoutMethodUpdatedEvent`, and the direct upgrade header is `Stripe-Version: 2025-07-30.preview`. PHP lists the event class only, while the other SDK tables also show the bank account type field. See the [[source-stripe-api-changelog#April 2025 Global Payouts preview launch|separate Global Payouts launch]] for its dated access scope. (Changelog raw lines 29–97 and 101–108.)

### November 2025 preview event generation failure alert

The November 17, 2025 public preview documents the subscribable thin event `v2.core.health.event_generation_failure.resolved`. It reports that Stripe failed to generate events for webhook endpoints and subsequently resolved the generation issue. A resolution notification supplies no evidence that a failed delivery attempt was retried, a missed event was replayed, or delivery recovered. The note gives no complete sample payload, ordering guarantee, or automatic subscription setup. (November changelog lines 9–25.)

The public preview changes the private-preview payload. It replaces `related_object_id` with `related_object` containing `id`, `type` and `url`, removes `missing_delivery_attempts`, moves consumers from `impact.livemode` to the existing top-level Event `livemode`, and replaces `account` with `context`. The REST and seven SDK tables list `V2CoreHealthEventGenerationFailureResolvedEvent` in their first column and leave the Event type column empty. The subscribable dotted type comes from the prose. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview` and separately addresses webhook endpoint versioning. (Lines 13–21 and 29–86.)

See [[stripe-event-destinations#Testing and events|Event Destinations testing and events]], [[source-stripe-api-v2-core-events-object|Core Events v2 object]], and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]].

### December 2025 preview Payout Method created event

The December 15, 2025 preview documents `v2.money_management.payout_method.created` for a Payout Method that is created or becomes available. Stripe says integrations can listen for it regardless of how payout credentials were collected. The release does not enumerate qualifying availability transitions, say whether creation and availability lead to separate events, give a payload or delivery contract, or establish a successful payout. The earlier July update event has its own trigger. (December changelog lines 9–13.)

The REST and SDK tables list `V2MoneyManagementPayoutMethodCreatedEvent` alongside Payout Method resource labels. The dotted event name comes from the prose. The direct REST upgrade uses `Stripe-Version: 2025-12-15.preview` and separately addresses the version used for webhook endpoints. See [[stripe-money-management-v2#Events and states|Money Management v2 events and states]], [[source-stripe-api-changelog#December 2025 preview Payout Method errors|separately scoped Payout Method errors]] and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 17–74 and 155–158.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-thin-events#Event API and taxonomy|Thin event API and taxonomy]]
- [[source-stripe-api-v2-core-events|Core Events API v2]]
- [[source-stripe-api-events-types|Public v1 snapshot event types]]
- [[source-stripe-api-v2-overview#Events, testing, and logs|API v2 overview and v1-coverage discrepancy]]
- [[source-stripe-api-v2-core-accounts-event-types|Accounts v2 thin event types]]
- [[stripe-money-management-v2#Events and states|Money Management v2 events and states]]

## Raw Sources

- [[raw/stripe-api-v2-core-events-event-types-2026-12-29|December 29, 2026 · Types of events]]

- [[raw/stripe-changelog-endive-2026-09-30-thin-events-for-api-v1-resources-generally-available-2026-11-07|September 30, 2026 Endive API v1 thin event general availability changelog]]
- [[raw/stripe-changelog-endive-2026-09-30-treasury-transaction-property-for-money-management-transaction-update-events-2026-11-07|September 30, 2026 preview Treasury transaction reference on Money Management events changelog]]
- [[raw/stripe-changelog-clover-2025-11-17-event-generation-failure-alert-2026-11-07|November 17, 2025 preview event generation failure alert changelog]]
- [[raw/stripe-changelog-clover-2025-12-15-payout-method-created-event-2026-11-07|December 15, 2025 preview Payout Method created event changelog]]
- [[raw/stripe-changelog-basil-2025-07-30-payout-method-updated-webhook-event-2026-11-07|July 30, 2025 preview Global Payouts payout method update event changelog]]
- [[raw/stripe-api-v2-core-events-event-types-2026-11-07|November 2026 public thin event type catalog]]
