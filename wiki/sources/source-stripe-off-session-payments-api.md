---
title: "Stripe — Off-Session Payments API"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/off-session-payments"
raw_files:
  - "stripe-payments-off-session-payments-smart-retries-2026-11-07.md"
  - "stripe-payments-off-session-payments-migrate-from-payment-intents-2026-11-07.md"
  - "stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07.md"
  - "stripe-payments-off-session-payments-2026-11-07.md"
  - "stripe-off-session-payments-api-2026.md"
tags: [stripe, off-session, recurring, smart-retries, multi-processor, v2-api, payment-method]
---

## November 2026 · payments/off-session-payments/smart-retries

The November 7, 2026 guide described how to configure automatic retries for eligible failed Off-Session Payments, request a retry strategy through the v2 API and monitor authorization attempts and terminal failures.

- In Dashboard Revenue Recovery, the guide directed users to select a Smart Retry policy for subscriptions. The available windows were 1, 2 or 3 weeks, or 1 or 2 months. Stripe recommended 8 tries within 2 weeks as the default. AI scheduling considered payment method usage, time of day and card network processing patterns. (L13–25)
- The `POST /v2/payments/off_session_payments` example used `2026-04-22.preview` and set `retry_details.retry_strategy` to `best_available` in the JSON body to request retry eligibility. The response identified the applied strategy, with `smart` indicating AI-based retries. (L29–45)
- Selecting **Custom retry schedule** in Revenue Recovery opted out of AI scheduling and allowed up to 3 retries per payment with up to 9 days between attempts. The request still used `best_available`, and the response showed `scheduled` for a custom schedule. (L47–53)
- Direct Debit used rule-based heuristic retries because AI-based retries were unavailable. The Dashboard instructions specifically named the ACH Direct Debit retries toggle. The creation request used a Direct Debit `PaymentMethod` and `best_available`, with `heuristic` identifying the applied strategy. (L55–61)
- For Smart Retries and custom schedules, the guide directed users to subscribe to `v2.payments.off_session_payment.attempt_started` to track attempts. It also required event destinations for events including `created`, `attempt_failed`, `succeeded`, `failed`, `paused` and `resumed` under the same event prefix. (L65, L77–84)
- `retry_details.attempts` counted authorization attempts so far, and `last_authorization_attempt_error` supplied the specific decline reason. A payment awaiting retries had status `pending_retry` and could be paused manually to halt retries temporarily. The guide linked elsewhere for pause and resume procedures. (L67–75)
- After retry exhaustion, Stripe described a `v2.payments.off_session_payment.failed` event and `failed` status. The listed `failure_reason` values were `retries_exhausted` for unsuccessful completion of all scheduled retries, `exceeded_retry_window` when the window elapsed before a paused payment resumed, and `no_valid_payment_method` when the method was detached from the customer, the underlying card was deleted or the attached mandate was deactivated. (L69–73)
- Issuer hard declines prevented automatic retries for `incorrect_number`, `lost_card`, `pickup_card`, `stolen_card`, `revocation_of_authorization`, `revocation_of_all_authorizations`, `authentication_required`, `highest_risk_level` and `transaction_not_allowed`. (L88–98)

## November 2026 · payments/off-session-payments/migrate-from-payment-intents

The November 7, 2026 migration guide covered direct Payments integrations using `off_session=true` for recurring and unscheduled business-initiated payments. It excluded Stripe Billing subscriptions and invoices. The migration moved authorization to an asynchronous v2 flow while retaining on-session payment method collection and Charge-based workflows.

- The guide retained Setup Intents with `usage=off_session` for saving without charging and Payment Intents with `setup_future_usage=off_session` for charging and saving together. Issuers could still decline later payments or require further authentication. (L15–23)
- The guide replaced `POST /v1/payment_intents` with `POST /v2/payments/off_session_payments`. It required JSON and an explicit preview version header. The create response returned `pending`, with authorization results delivered by webhook. (L33–43, L77–113)

> [!warning] Contradiction
> The migration guide required `2026-04-22.preview` for payment requests and showed it for creation and retrieval (L13, L41, L98–100, L151–153). The November integration guide specified `2026-08-26.preview` for payment requests. The captures do not reconcile these instructions. The migration guide’s `2026-10-28.preview` example was for creating an event destination (L52–54).

- The JSON body mapped `amount` and `currency` to `amount.value` and `amount.currency`. Customer and saved PaymentMethod IDs carried over. The endpoint replaced `off_session=true`, authorization needed no confirmation step, and the saved method determined its type. Required `cadence` classified regular payments as `recurring` and merchant-initiated payments without a fixed schedule as `unscheduled` for network compliance. (L115, L160–179)
- Omitting `retry_details` defaulted to `none`, disabling automatic retries. Setting `retry_details.retry_strategy=best_available` let Stripe choose a retry schedule for the payment method. The guide advised sending an idempotency key to avoid duplicate payment objects when retrying creation or encountering network failures. (L117–119, L180)
- Before migration, the guide required a separate v2 destination for thin events and signature verification with that destination’s own signing secret. The example also subscribed to `canceled`, `paused` and `resumed` without defining those transitions. (L45–73)
- The guide replaced off-session PaymentIntent success and failure handlers with `v2.payments.off_session_payment.*` handlers. `succeeded` indicated success, `attempt_failed` identified one failed authorization that might be retried, and `failed` indicated terminal failure when retries were exhausted or impossible. (L121–146)
- The thin event’s `related_object` supplied the ID for fetching the full payment. `payment_record` held outcome data. For each attempt, the guide located the Charge ID at `processor_details.stripe.charge` on the Payment Attempt Record. Existing Charge-based refund, dispute, reconciliation and balance reporting workflows could continue. (L25–29, L148–158)
- Before moving production traffic, the guide called for sandbox verification of destination signatures, event receipt and processing, and both `attempt_failed` and terminal `failed` handling. (L182–190)

## November 2026 · payments/off-session-payments/integrate-with-off-session-payments

The November 7, 2026 integration guide described the server-side v2 preview flow for charging saved payment methods, tracking asynchronous authorization outcomes, managing retries and testing recovery in a sandbox.

- The guide listed cards, Apple Pay, Google Pay, SEPA Direct Debit and ACH Direct Debit. It required JSON requests and responses under API v2 and specified `2026-08-26.preview` for payment requests. Its separate v2 event destination example used `2026-10-28.preview`. Existing v1 webhooks required separate v2 setup. (L11–35)
- The server supplied the saved Customer and PaymentMethod IDs, amount and currency. The create examples showed `retry_details.retry_strategy` set to `best_available` or an optional explicit `retry_details.retry_policy` ID in the JSON body. Authorization began after the create response. (L55–75, L110–135)
- The event table placed `succeeded` immediately after successful authorization for automatic capture or immediately after the capture endpoint call for manual capture. The guide allowed fulfillment after receiving the success event. (L49, L201–203)
- The subscription, table and example payload used `v2.payments.off_session_payment.succeeded`, while the success prose used plural `off_session_payments`. The example's top-level `evt_` ID identified the event. `related_object.id` and `related_object.url` identified payment `osp_test_123456abcedf`. The illustrated GET URL instead used `osp_test_12345abc`, while its response returned `osp_test_123456abcedf`. (L25–32, L49, L139–171)
- The payment's `payment_record` linked to authorization and failure information across all attempts and outcomes. For `attempt_failed` with Smart Retries remaining, the guide advised continuing to listen while Stripe retried automatically. The example showed `pending_retry`. (L48, L183–201, L205–251, L366–368)
- A server could pause a `pending_retry` payment and explicitly resume scheduled retries. The retry window continued while paused. Expiry caused terminal failure with `exceeded_retry_window`. The cancel endpoint terminated the payment or subsequent retries. The event table also listed `paused`, `resumed` and `canceled`. (L51–53, L304–330, L360)
- The guide described `failed` after retry exhaustion or a non-retryable decline. Other documented failure details included `retries_exhausted` and `no_valid_payment_method` following payment method detachment, card deletion or mandate deactivation. Terminal failure precluded further operations on that payment. Collecting payment back on-session required another API such as PaymentIntents or CheckoutSessions. (L50, L253–255, L296–302)
- Dashboard Revenue Recovery settings allowed 4–8 Smart Retries over 1 week to 2 months. Stripe selected retry times within those settings. (L372–376)
- Testing without moving real money required a sandbox and its secret key. Advancing a supplied `test_clock` triggered scheduled retries. `pm_osp_decline_then_succeed` simulated a card decline followed by success. `pm_osp_usBankAccount_decline_then_succeed` simulated insufficient funds followed by a successful retry. The test debit remained pending until network submission and succeeded only after the guarantee event. (L378–402, L436–441)

## Summary

Stripe's November 7, 2026 overview calls the v2 Off-Session Payments API a private preview for initiating recurring or unscheduled payments against saved payment methods. It adds an email access request and registration example. Stripe describes follow-up contact after a request. May 11 linked the preview API reference without the request form.

## Create an off-session payment

The November overview shows a server-side, secret-key-authenticated JSON `POST /v2/payments/off_session_payments`. Its example sends amount value and currency, Customer and saved PaymentMethod IDs, recurring cadence, metadata and `retry_details.retry_strategy` set to `best_available`. The May Node example uses `stripe.v2.payments.offSessionPayments.create` with the same example fields and links the [preview object reference](https://docs.stripe.com/api/v2/payments/off-session-payments/object.md?api-version=preview).

The November overview example uses `2026-04-22.preview`. The separate November integration guide specifies `2026-08-26.preview` for v2 payment requests and uses `2026-10-28.preview` to create a v2 event destination. These are operation-specific instructions and example headers. Compatible versions for a given account require their own evidence. [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07|November integration guide]]

## Retry strategy

The `best_available` request value asks Stripe to use an eligible strategy. The companion guide documents three applied response values:

| Response | Strategy |
| --- | --- |
| `smart` | Smart Retries chooses retry times using AI inference |
| `scheduled` | Configured custom retry schedule |
| `heuristic` | Rule-based retries for Direct Debit, where AI-based retries are unavailable |

An OffSessionPayment can enter `pending_retry`. A hard decline such as `authentication_required` prevents automatic retries. A scheduled attempt leaves the future authorization outcome open. [[raw/stripe-payments-off-session-payments-smart-retries-2026-11-07|November Smart Retries guide]]

## Separate Orchestration path

The May overview described multi-processor routing across supported processors. The November overview omits that paragraph. The separate November routing guide documents Off-Session Payments with [[stripe-orchestration|Stripe Orchestration]] and explicitly excludes Smart Retries. This card-only path excludes Connect and requests containing raw card data.

The routing companion requires access to both private previews, an onboarded processor and an active routing configuration. Opt in per payment with `payments_orchestration.enabled`. Active rules choose the processor and may specify a separate retry processor. The optional routing-rule retry processor is distinct from Smart Retries. [[raw/stripe-payments-off-session-payments-orchestration-2026-11-07|November off-session Orchestration guide]]

## Asynchronous attempts and outcomes

Stripe attempts authorization after returning the create response. A server-side v2 event destination, configured separately from existing v1 webhooks, receives payment-state notifications. The subscription, event table and example payload use `v2.payments.off_session_payment.*`. The integration guide's success prose uses the plural `off_session_payments`, while the subscribed and illustrated event is singular.

| Event suffix | Documented state |
| --- | --- |
| `created` | Create request succeeded |
| `attempt_started` | Initial authorization or retry began |
| `attempt_failed` | Authorization attempt failed with retries remaining |
| `failed` | Terminal failure due to exhausted retries or a non-retryable decline |
| `succeeded` | Successful authorization for automatic capture, or the capture endpoint was called for manual capture |

The result of a create request, retry scheduling and setup success are distinct from the authorization and capture events. Settlement and payout are separate from these events. [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07|November integration guide]]

## Compatible Payment Collection APIs

| API | Use case |
| --- | --- |
| Checkout Sessions | Prebuilt checkout that can collect and save a payment method with or without an initial payment |
| Payment Intents | Handle the payment step with the final amount supplied by the integration |
| Setup Intents | Save payment details without charging initially, for recurring payments or a later-priced one-time payment |

Passing a saved PaymentMethod to Off-Session Payments initiates a separate payment flow from saving or setting up the instrument.

## Consent and terms

Both captures assign compliance with applicable laws, regulations and network rules to the merchant. The merchant collects explicit opt-in for the stated future use and retains a record of the customer's written agreement. The terms cover permission for the specified payment or series, timing and frequency, how the amount is determined, and a cancellation policy for subscriptions. A checkbox is the guide's example of collecting opt-in.

## Related Pages

- [[stripe-off-session-payments]] — Off-Session Payments concept and documented limits
- [[stripe-saved-payment-methods]] — Saving a payment method for later use
- [[stripe-orchestration]] — Separate processor routing path
- [[stripe]] — Stripe company page

- [[source-stripe-billing-revenue-recovery-smart-retries]] — Billing revenue recovery smart retries.

## Raw Sources

- [[raw/stripe-payments-off-session-payments-smart-retries-2026-11-07|payments/off-session-payments/smart-retries · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-migrate-from-payment-intents-2026-11-07|payments/off-session-payments/migrate-from-payment-intents · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07|payments/off-session-payments/integrate-with-off-session-payments · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-2026-11-07]] — 2026-11-07 full webpage capture (73 lines)
- [[raw/stripe-off-session-payments-api-2026]] — 2026-05-11 full webpage capture (63 lines)

## Related raw API references

- [[raw/stripe-payments-off-session-payments-orchestration-2026-11-07|payments/off-session-payments/orchestration · 2026-11-07]] — Stripe Orchestration for off-session card payments with the Off-Session Payments API
