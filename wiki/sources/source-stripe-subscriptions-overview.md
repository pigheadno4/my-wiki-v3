---
title: "Stripe — How Subscriptions Work"
type: source
date_ingested: 2026-11-08
date_updated: 2026-12-29
canonical_url: "https://docs.stripe.com/billing/subscriptions/overview"
original_format: webpage
raw_files:
  - "stripe-billing-subscriptions-overview-2026-12-29.md"
  - "stripe-billing-subscriptions-overview-2026-11-07.md"
  - "stripe-subscriptions-overview-2026.md"
tags: [stripe, subscriptions, billing, invoice, payment-intent, statuses, lifecycle, entitlements]
---

## December 29, 2026 · How subscriptions work

A delayed-confirmation payment can fail after Stripe activates a subscription. The 2026-12-29 guide says the invoice then remains `open` and the subscription becomes `past_due`, so access and recovery logic must account for failure after activation.

- For `charge_automatically`, a failed renewal triggers `past_due`. Stripe continues generating invoices and attempts payment according to retry settings. After retries end, the configured outcome is `past_due`, `unpaid` or `canceled`. For `send_invoice`, an invoice unpaid by its due date triggers `past_due`.
- `past_due` does not guarantee another attempt. In `unpaid`, Stripe stops attempting payment and continues generating draft invoices. Revoke access at that point. Reactivation depends on settling the most recent non-voided invoice by default or all applicable outstanding invoices under the alternative setting.
- For an immediate automatic first payment that leaves the subscription `incomplete`, the integration must collect payment within 23 hours. Smart Retries and custom retry rules exclude that payment. On expiry, Stripe voids the invoice and a returning customer needs a new subscription.

On 2026-11-07, line 124 said a later failure after delayed-confirmation activation voided the invoice and left the subscription `active`. On 2026-12-29, line 124 says the invoice remains `open` and the subscription becomes `past_due`. Both captures describe activation while payment is `processing` (lines 124 and 137). The 2026-11-07 overview broadly described collection stopping and draft invoices continuing after nonpayment (line 61), although its `past_due` row allowed retries (line 83). The 2026-12-29 overview resolves that ambiguity by distinguishing automatic renewal failure, an overdue emailed invoice and the `unpaid` state (lines 61–65 and 85–87). The captures establish revised documentation without establishing a runtime rollout date.

Evidence — [[raw/stripe-billing-subscriptions-overview-2026-12-29|How subscriptions work, December 29]] · https://docs.stripe.com/billing/subscriptions/overview — 2026-12-29, Handle unpaid subscriptions, lines 61–67. Subscription statuses and Configure subscription status resolution, lines 81–108. Payment methods with delayed payment confirmation and Initial payment succeeded, lines 122–139. Initial collection and recovery, lines 29–43 and 141–164.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe subscription lifecycle guide covering creation, initial and recurring invoices, eight statuses, payment recovery, status resolution, cancellation and access provisioning. The 2026-11-07 capture distinguishes automatic collection from invoicing, makes activation depend on the configured governing invoices, and separates initial payment recovery from recurring retries.

## Collection Method and Initial State

For an immediate payment with `collection_method=charge_automatically`, the first invoice is `open` and the subscription is `incomplete` for a 23-hour payment window. After nonpayment, it becomes `incomplete_expired`, the invoice is void, and a returning customer needs a new subscription. The initial billing period starts when Stripe creates the first invoice; delayed payment does not move that start. By contrast, `send_invoice` without a trial can start `active` while the first invoice is unpaid. A trial starts `trialing`; this capture describes transition to `active` when the trial ends and payment succeeds, and its status table says product access can safely be provisioned during `trialing`. These are the captured guide's descriptions, not a universal state guarantee for every collection method or configuration. Delayed-confirmation payment methods may follow a different initial status path.

The 2026-05-12 capture describes `default_incomplete` for collecting and confirming a required first payment after creation, `allow_incomplete` as attempting collection immediately and becoming incomplete on failure, and `error_if_incomplete` as failing creation on payment failure. These are dated payment-behavior descriptions. The 2026-11-07 overview says collection and failure defaults depend on payment method and `payment_behavior` can override the default; its omission of those names is no evidence of deprecation or of a universal default.

- [[source-stripe-api-subscriptions-create]] — Create Subscription REST contract and initial invoice behavior.

## Status Resolution and Payment Outcomes

The eight status labels are `trialing`, `active`, `incomplete`, `incomplete_expired`, `past_due`, `canceled`, `unpaid`, and `paused`. The status table explicitly permits provisioning during `trialing`; the paid initial-payment recovery gate below applies to `incomplete` recovery, not trial access. Failed-payment settings determine whether later failure leaves a subscription `past_due` or moves it to `unpaid` or `canceled`; `unpaid` continues invoice generation without payment attempts. The overview's `paused` trial-end row describes a missing default payment method with `trial_settings.end_behavior.missing_payment_method=pause`; consult version-specific pause evidence for other pause paths. Checkout sessions with an `incomplete` subscription cannot update that subscription or invoice until session completion; expiring the session is another documented path.

Subscription settings determine which invoices govern reactivation. **Most recent invoice** is the captured default: the most recent non-voided invoice must be paid or manually marked uncollectible; other outstanding invoices need not block `active`. **All invoices** requires settlement of all applicable outstanding invoices, so paying a new invoice can leave an existing subscription `past_due` or `unpaid`. An applicable invoice is finalized, due and unsettled within the previous 37 months. Payment, voiding or manually marking uncollectible settles it; a Stripe-uncollectible invoice with reason `max_payment_attempts` or `payment_not_received` remains outstanding, while `user_forgiven` does not block activation. Changing the setting waits until the next status evaluation and does not change retry timing or final actions. `active` does not prove every invoice is paid.

| Payment outcome | PaymentIntent | Invoice | Subscription |
| --- | --- | --- | --- |
| Successful initial or later payment | `succeeded` | `paid` | An initial payment can activate its subscription when the required first invoice settles; for an existing `past_due` or `unpaid` subscription, `active` depends on all invoices governing its status being settled |
| Initial card error | `requires_payment_method` | `open` | `incomplete` |
| Initial authentication needed | `requires_action` | `open` | `incomplete` |

Delayed-confirmation methods such as ACH can bypass `incomplete` and become `active` while the PaymentIntent is still `processing`. A later failure can void the invoice while the subscription remains `active`. This is a possible path, not a universal async outcome or final payment guarantee.

- [[source-stripe-api-subscriptions-object]] — Subscription object status, identity and invoice fields.

- [[source-stripe-api-subscriptions-list]] — List Subscriptions filters and pagination, including the query-only `all` and `ended` selectors.

- [[raw/stripe-api-subscriptions-retrieve-2026-11-07]] — Retrieve a subscription by its Subscription ID. See the lifecycle guidance for its returned status.

- [[source-stripe-billing-subscriptions-manage-fraud]] — November subscription risk guidance for applicable invoices and access restoration.

- [[source-stripe-api-invoices-object#September 2026 Endive Invoice uncollectible status detail]] — 2026-09-30.endive reference. Dated Invoice uncollectible response detail.

## Recovery, Authentication and Access

For an initial card failure while `incomplete`, handle `invoice.payment_failed`, verify the webhook signature, collect a new payment method, confirm the open invoice's PaymentIntent, and update the subscription default payment method for future invoices. Listen for `invoice.paid` and confirm that the subscription is `active` before provisioning. Smart Retries and custom retry rules do **not** retry that initial payment while `incomplete`; the integration must collect it. For later recurring failures, monitor `invoice.payment_failed` and subscription status, notify the customer, and configure Smart Retries or custom rules and the final failed-payment outcome. `past_due` alone does not guarantee another retry.

For authentication, the 2026-11-07 capture directs the client to `stripe.handleNextAction` with the PaymentIntent client secret, then to monitor `invoice.paid` and confirm subscription `active` or active entitlements before provisioning. The 2026-05-12 capture used a Stripe.js `stripe.ConfirmCardPayment` example; this comparison does not prove SDK-wide removal or exclusivity. The newer overview says active entitlements for subscribed product features are created when a subscription becomes `active`; for paid initial-payment recovery, confirm active status or active entitlements before provisioning. Its status table separately says a `trialing` subscription can safely receive product access. Subscription creation, Checkout completion, or an isolated webhook name does not alone establish paid activation or final settlement.

- [[raw/stripe-billing-revenue-recovery-2026-11-07]] — November overview of recoverability and failed-payment tools for Stripe Billing.

## Earlier First-Invoice Constraints

The 2026-05-12 capture says a `send_invoice` first invoice can be edited for one hour before finalization and sending; a `charge_automatically` first invoice is finalized and charged immediately; and a schedule's first invoice is always open and cannot be edited. These constraints are retained as dated May evidence. Their omission from the November overview does not establish that they stopped applying; verify against a dedicated current invoice or schedule guide before operational use.

- [[source-stripe-api-subscriptions-create]] — The November direct Create API describes finalization during automatic-collection creation and routes draft-first creation to schedules. The May lifecycle and November Schedule guides describe different initial states.

> [!warning] Contradiction
> The May overview says subscription creation creates active entitlements and presents invoice payment as an unconditional move to `active`; the November overview ties active entitlements to activation and conditions reactivation on the configured governing invoices. The older generic Smart Retry advice also must not be applied to an initial `incomplete` payment: the November overview expressly excludes automatic retries there. Use the newer lifecycle distinctions for this captured overview while retaining the May statements as dated historical evidence.

## Related Pages

- [[stripe]] — company page
- [[stripe-subscriptions]] — concept page

- [[raw/stripe-api-subscriptions-search-2026-11-07]] — Search Subscriptions API, with strict read-after-write and India availability qualifications.

- [[raw/stripe-api-subscription-items-2026-11-07]] — Subscription Items v1 operation map.

- [[raw/stripe-api-subscriptions-2026-11-07]] — Subscriptions v1 family and related lifecycle event descriptions.

## Raw Sources

- [[raw/stripe-billing-subscriptions-overview-2026-12-29|December 29, 2026 · How subscriptions work]]

- [[raw/stripe-billing-subscriptions-overview-2026-11-07]] — 2026-11-07 lifecycle and status-resolution capture (186 lines)
- [[raw/stripe-subscriptions-overview-2026]] — 2026-05-12 lifecycle guide with payment-behavior and first-invoice examples (180 lines)

## Related raw API references

- [[raw/stripe-subscriptions-2026-11-07|subscriptions · 2026-11-07]] — Stripe Billing subscription guides for recurring payments, a Checkout quickstart with test data, no-code setup, and Connect platform SaaS fees and direct customer payments to businesses.
