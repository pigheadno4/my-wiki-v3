---
title: "Stripe — Public v1 snapshot event types"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/events/types"
raw_files:
  - "stripe-api-events-types-2026-12-29.md"
  - "stripe-changelog-clover-2026-02-25-reserve-holds-releases-plans-events-2026-11-07.md"
  - "stripe-changelog-clover-2025-10-29-balance-settings-updated-webhook-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-billing-credit-webhooks-2026-11-07.md"
  - "stripe-api-events-types-2026-11-07.md"
tags: [stripe, api-v1, events, snapshot-events, webhooks, event-types]
---

## December 29, 2026 · Types of events

Stripe’s public `/v1` snapshot event catalog maps event names to possible `data.object` types and triggers. The December capture adds five Terminal event types that distinguish device asset version review from asset deployment on a reader.

- Stripe creates **Selection required** events only when at least one webhook explicitly selects the type. An all-events subscription is insufficient. The marked types are `identity.verification_session.redacted`, `issuing_authorization.request` and `reporting.report_type.updated`.
- Use `terminal.device_asset_version.app_review_approved` and `terminal.device_asset_version.app_review_rejected` for review outcomes. Use `terminal.reader.deployment_deferred`, `terminal.reader.deployment_failed` and `terminal.reader.deployment_succeeded` for reader asset deployment outcomes.

On November 7, 2026, the Terminal entries covered reader action failure, success and updates (lines 1130–1143). On December 29, 2026, those entries remained unchanged (lines 1140–1153). The catalog also listed two device asset version review events (lines 1130–1138) and three reader asset deployment events (lines 1155–1168). The captures establish when these entries appeared in the documentation, without establishing rollout dates.

Evidence — [[raw/stripe-api-events-types-2026-12-29|Types of events, December 29]] · Lines 7–11, 505–508, 620–633, 965–968 and 1130–1168.

Related — [[stripe]] · [[stripe-event-destinations]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] capture lists public snapshot events for v1 resources, with event names, possible `data.object` types and trigger descriptions. The catalog evolves over time. Names follow `resource.event`. A subresource event such as `customer.subscription.updated` does not also trigger the corresponding parent event `customer.updated` (raw lines 5–13).

## Selection and preview scope

Stripe creates events marked **Selection required** only when at least one webhook explicitly listens for the type. A webhook configured to receive all events does not satisfy that condition. The catalog marks `identity.verification_session.redacted`, the synchronous `issuing_authorization.request`, and `reporting.report_type.updated` as requiring explicit opt-in (raw lines 9–11, 505–508, 625–628 and 965–968). The `issuing_authorization.created` and `issuing_authorization.updated` rows separately limit events for **verification authorizations** to private preview (raw lines 620–633).

> [!warning] Contradiction
> The November 2026 processor-only integration guide prints `issuing_authorization.create`. This API reference lists `issuing_authorization.created` (processor-only guide raw line 69 and API reference raw line 620). See [[source-stripe-issuing-processor-only-integration-guide#Authorization, holds, and clearing]].

- [[source-stripe-api-issuing-authorizations-object]] — Issuing Authorization object fields and separate transaction outcome.

- [[source-stripe-api-issuing-authorizations-approve]] — Legacy approval action and documented real-time webhook response migration.

- [[source-stripe-api-reporting-report-type#Report Type updates]] — Report Type updates belong to a separate reporting event route.

- [[source-stripe-api-webhook-endpoints-update]] — Update enabled events through the separate v1 webhook endpoint API.

- [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization JSON response]] — 2025-03-31.basil reference. Issuing authorization request webhook JSON negotiation and scoped 406 behavior.

- [[source-stripe-issuing-consumer-issuing-webhooks]] — November 2026 Stripe guide — Consumer Credit Issuing webhook events.

- [[source-stripe-issuing-controls-real-time-authentications]] — November 2026 Stripe guide — Issuing real-time authentications.

## Trigger distinctions

- **Checkout:** `checkout.session.completed` signals session completion. `checkout.session.async_payment_succeeded` and `checkout.session.async_payment_failed` name separate delayed-payment outcomes (raw lines 215–233).
- **Subscriptions:** `customer.subscription.paused` and `customer.subscription.resumed` track entering and leaving `status=paused`. Pausing or resuming payment collection does not produce those events. `customer.subscription.trial_will_end` normally occurs three days before the trial ends. Ending a trial early or shortening it to fewer than three days can trigger it immediately, including in the payment transaction. Before sending a reminder from this webhook, check the subscription status and latest invoice to see whether payment was already collected (raw lines 355–378).

- [[raw/stripe-api-subscriptions-2026-11-07]] — The Subscriptions family documents pause, resume, trial and pending-update event triggers (raw lines 45–69).

- **Invoices:** `invoice.paid` follows a successful invoice payment attempt or an out-of-band paid marking. `invoice.payment_succeeded` is tied to a successful attempt. `invoice_payment.paid` concerns an InvoicePayment object (raw lines 555–578 and 605–608). See [[source-stripe-api-invoices-send]] for the documented test-mode `invoice.sent` event without an email.
- **Payouts:** `payout.paid` signals expected availability at the destination. A later `payout.failed` can follow. Automatic payout reconciliation has its own event (raw lines 815–828).

- [[source-stripe-connect-manage-connected-account-payouts#November 2026 managing connected-account payouts]] — The separate Connect guide describes payout.paid as reaching the destination. The API event reference above describes expected availability.

- **Disputes and refunds:** The charge dispute catalog separates closure from funds withdrawal and reinstatement. `charge.refunded` includes partial refunds, and `charge.refund.updated` applies to selected payment methods. See `refund.created` and `refund.updated` for refund-object creation and updates (raw lines 155–203 and 940–953). See [[source-stripe-api-issuing-disputes]] for Issuing dispute submission, closure and funds events.

- [[source-stripe-api-issuing-personalization-designs]] — Issuing Personalization Design event triggers and separate test-mode lifecycle helpers.

> [!warning] Contradiction
> The November 2026 v1 catalog lists `issuing_cardholder.updated` for the `issuing.cardholder` object. The Connect guide labels review and late invalid-address updates `cardholder.updated` (Event Types raw lines 650–653 and Connect guide raw lines 24 and 60). See [[source-stripe-issuing-connect-cardholders-controls#Review and additional information]].

- [[source-stripe-payment-methods#PaymentMethod REST routes and events]] — PaymentMethod instrument attachment, detachment and update events. PaymentIntent outcome events have their own contracts.

- [[source-stripe-api-quotes#Events]] — Billing Quote events and the Automations-determined timing of `quote.will_expire`.

- [[source-stripe-api-reporting-report-run#Routes and events]] — Requested Report Run success and failure events.

- [[source-stripe-api-reserve-release-object#Related Pages]] — Reserve Release resource and family context for `reserve.release.created` (family raw lines 25–28).

- [[source-stripe-subscriptions-schedules#November 2026 Subscription Schedule API events]] — Subscription Schedule event occurrence timing and delinquency cancellation scope.

- [[source-stripe-api-sigma-scheduled-queries#Completion event]] — The documented `sigma.scheduled_query_run.created` trigger is the end of a scheduled run. The run object carries its status and result fields.

- [[source-stripe-api-test-clocks#Operations and events]] — Test Clock events distinguish start of advancement, readiness and internal failure.

- [[source-stripe-api-topups]] — Balance Top-up operation and event family.

- [[source-stripe-subscriptions-trial-compliance#November 2026 trial compliance guidance]] — November trial reminder and descriptor guidance alongside the separate event-trigger reference.

- [[raw/stripe-changelog-acacia-2024-09-30-api-v2-thin-events-2026-11-07]] — 2024-09-30.acacia reference. Acacia API v2 thin-event retrieval; current envelope and delivery authorities remain separate.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-due-date-webhooks-2026-11-07]] — 2024-09-30.acacia reference. Acacia invoice due and overdue event types.

- [[raw/stripe-changelog-acacia-2024-09-30-billing-alert-trigger-event-2026-11-07]] — Acacia billing.alert.triggered event envelope, distinct from listener registration.

- [[source-stripe-refunds#October 2024 Acacia refund webhook coverage]] — 2024-10-28.acacia reference. Historical expansion of refund.created, refund.updated and refund.failed.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations]] — 2024-12-18.acacia reference. Issuing Authorization network fallback outcomes and webhook distinctions.

- [[source-stripe-refunds#March 2025 Basil partial capture and cancellation refund changes]] — 2025-03-31.basil reference. Partial capture and cancellation Refund, Charge, balance and event changes.

- [[source-stripe-api-financial-connections-accounts-object#November 2025 Clover tokenized account number lifecycle]] — 2025-11-17.clover reference. Financial Connections account-number change and upcoming expiry events and the separate blocking and payout-status notifications.

- [[source-stripe-api-financial-connections-sessions-create#July 2026 Dahlia Financial Connections advanced session configuration]] — 2026-07-29.dahlia reference. Dated explicit Session configuration switches and associated readback routes.

- [[source-stripe-api-financial-connections-accounts#July 2026 Dahlia Financial Connections deactivation notifications]] — 2026-07-29.dahlia reference. Dated Financial Connections deactivation and event scope.

- [[source-stripe-connect-account-emails-config#November 2026 Connect account emails]] — Dated Connect platform configuration for Stripe account emails.

### March 2025 Basil Billing Credit webhook types

The `2025-03-31.basil` changelog introduces three Billing Credit webhook types. Use the object and action named in each event to distinguish a grant change from the creation of a ledger transaction. (Changelog raw lines 5–13 and 27–34.)

| Event type | Published trigger |
| --- | --- |
| `billing.credit_grant.created` | A Credit Grant is created. |
| `billing.credit_grant.updated` | A Credit Grant is updated. |
| `billing.credit_balance_transaction.created` | A Credit Balance Transaction is created. |

The impact paragraph names grant, void, expiry, application and reinstatement as monitoring use cases. It does not assign a distinct event type or one-to-one trigger mapping to each action. See [[source-stripe-usage-based-billing-credits-overview#Ledger, available balance, and unused-grant cap|Billing Credits ledger and balances]] for the related object context and the [[source-stripe-api-changelog#Named release families and preview companions|Stripe API Changelog]] for release navigation. (Changelog raw lines 15–23.)

### October 2025 Clover Balance Settings update event

The October 29, 2025 Clover release adds `balance_settings.updated`, which Stripe says it sends when a connected account’s Balance Settings change. An integration can retrieve or listen for it. The REST tables add it to `Event.type`, associate it with the Balance Settings resource, and list it in `enabled_events` for [[source-stripe-api-webhook-endpoints-create|Webhook Endpoint Create]] and [[source-stripe-api-webhook-endpoints-update|Update]]. Both published endpoint links in that row point to Update, including the Create label. SDK enum and event bindings vary, with Ruby marked unaffected in Changes. The direct API upgrade uses `Stripe-Version: 2025-10-29.clover`.

The changelog supplies no event payload fixture, exact changed-field list, selection requirement, delivery guarantee, or payout outcome. The event tracks settings changes. See [[source-stripe-payouts-minimum-balance#Platforms and connected accounts|connected-account payout settings]] for the configuration workflow.

### February 2026 Clover reserve hold release and plan events

The February 25, 2026 Clover changelog adds seven event types for monitoring holds, releases and plans associated with reserved funds on accounts (changelog raw lines 9–21).

| Event type | Published trigger |
| --- | --- |
| `reserve.hold.created` | A ReserveHold is created. |
| `reserve.hold.updated` | A ReserveHold is updated. |
| `reserve.release.created` | A ReserveRelease is created. |
| `reserve.plan.created` | A ReservePlan is created. |
| `reserve.plan.updated` | A ReservePlan is updated. |
| `reserve.plan.expired` | A ReservePlan expires. |
| `reserve.plan.disabled` | A ReservePlan is disabled. |

The REST table lists the Hold, Release and Plan resources and adds the types to `Event.type` and the `enabled_events` enums labeled Webhook Endpoint Create and Update. Both labels link to the Update anchor. The direct REST upgrade uses `Stripe-Version: 2026-02-25.clover`. The release documents the event triggers and leaves payload details and delivery timing open. See [[stripe-reserves#Related routes|Stripe Reserves]], [[source-stripe-api-reserve-plan#Operations and events|Reserve Plans operations and events]], and the [[source-stripe-api-changelog#Named release families and preview companions|API changelog]] (changelog raw lines 25–39 and 141–148).

## Related

- [[source-stripe-api-events]] and [[source-stripe-api-events-object]] — v1 Events access and snapshot data.
- [[source-stripe-api-versions#Request and event versions]] — event data version versus configured webhook endpoint version. The taxonomy capture date is not a payload version.
- [[source-github-stripe-node#Webhooks and Event Notifications]] — Node SDK's separate v1 verification and v2 notification parsing routes.
- [[source-stripe-subscriptions-webhooks]] and [[stripe-subscriptions#Free Trials]] — subscription workflow and trial context.
- [[stripe-checkout]], [[stripe-payouts]] and [[stripe-refunds]] — product-level workflow. The taxonomy alone does not specify webhook delivery ordering, merchant receipt of funds, or settlement for an individual event.

- [[source-stripe-api-v2-core-events-event-types]] — Separate public thin-event catalog for v1 and v2 resources and its follow-up fetch rule.

## Raw Sources

- [[raw/stripe-api-events-types-2026-12-29|December 29, 2026 · Types of events]]

- [[raw/stripe-changelog-clover-2026-02-25-reserve-holds-releases-plans-events-2026-11-07|February 25, 2026 Clover reserve hold, release and plan events changelog]]
- [[raw/stripe-changelog-clover-2025-10-29-balance-settings-updated-webhook-2026-11-07|October 29, 2025 Clover Balance Settings update event changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-billing-credit-webhooks-2026-11-07|March 2025 Basil Billing Credit webhook types changelog]]
- [[raw/stripe-api-events-types-2026-11-07|Types of events, captured 2026-11-07]]
