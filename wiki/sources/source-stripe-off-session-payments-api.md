---
title: "Stripe — Off-Session Payments API"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/off-session-payments"
raw_files:
  - "stripe-payments-off-session-payments-smart-retries-2026-12-29.md"
  - "stripe-payments-off-session-payments-migrate-from-payment-intents-2026-12-29.md"
  - "stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-12-29.md"
  - "stripe-payments-off-session-payments-2026-12-29.md"
  - "stripe-payments-off-session-payments-smart-retries-2026-11-07.md"
  - "stripe-payments-off-session-payments-migrate-from-payment-intents-2026-11-07.md"
  - "stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07.md"
  - "stripe-payments-off-session-payments-2026-11-07.md"
  - "stripe-off-session-payments-api-2026.md"
tags: [stripe, off-session, recurring, smart-retries, multi-processor, v2-api, payment-method]
---

## December 29, 2026 · Smart Retries on Off-Session Payments

The December 29, 2026 guide directs merchants to configure Payment retries in the Dashboard and set `retries.enabled=true` when creating an Off-Session Payment so Stripe can retry eligible failures. Set it to `false` to disable retries. The recurring card example uses `2026-12-16.preview`.

- Smart Retries uses AI to schedule attempts. Choose a window of 1, 2 or 3 weeks or 1 or 2 months. Stripe recommends 8 tries within 2 weeks as the default. A custom schedule opts out of AI scheduling and allows up to 3 retries per payment with up to 9 days between attempts. Set `retries.enabled=true` to use that schedule. (L25–39, L69–75)
- For rule-based Direct Debit retries, turn on retries for the payment methods you use in the Dashboard and supply a Direct Debit `PaymentMethod` with `retries.enabled=true`. (L77–83)
- For Smart Retries and custom schedules, subscribe to `v2.payments.off_session_payment.attempt_started`. Set up event destinations for the required events, including `created`, `attempt_failed`, `succeeded`, `failed`, `paused` and `resumed` under the same prefix. Read `retries.attempts` for the authorization count. Retrieve the `PaymentRecord` identified by `payment_record` using a preview API version and inspect `failure_details` for an attempt failure. (L85–89, L102–109)
- A payment awaiting retries has status `pending_retry` and can be paused manually. If Stripe won’t retry a failed payment, `v2.payments.off_session_payment.failed` can arrive on the first attempt when retries are disabled or the failure is non-retryable. Retrieve the `OffSessionPayment` for `failure_reason`. Reasons include exhausted retries, window expiry while paused, an unavailable method or card, an inactive mandate, a missing customer, unsupported currency, partner rejection or an unrecoverable processing error. (L91–100)
- By default, Stripe skips automatic retries for the listed issuer hard declines, including `authentication_required`. The guide links to sandbox test clocks and decline test cards. Its private-preview interest form does not establish account eligibility. (L11–21, L33, L111–124)

On November 7, 2026, the guide told integrators to request `retry_details.retry_strategy=best_available` and read the applied strategy as `smart`, `scheduled` or `heuristic`. The example used `2026-04-22.preview`. On December 29, 2026, it instructs integrators to set `retries.enabled` to `true` or `false` and illustrates `2026-12-16.preview`. It no longer describes those response values. These edits do not establish field removal, an omission default or a mandatory version migration. (November L29–45, L53–61, December L41–67, L75–83)

November’s Revenue Recovery instructions referred to subscriptions and an ACH Direct Debit toggle. December names Payment retries at the same Dashboard URL, refers to payment recovery generally and directs users to enable retries for the Direct Debit methods they use. It retains heuristic retries but drops the explicit statement that AI retries are unavailable for Direct Debit. This does not establish AI support or expanded method eligibility. The policy windows, recommended default and custom limits remain unchanged. December adds a private-preview interest form and testing links without confirming access. (November L9–25, L47–61, December L9–39, L69–83, L124)

November used `retry_details.attempts` and `last_authorization_attempt_error` and described `failed` after retry exhaustion. December uses `retries.attempts` and preview retrieval of `PaymentRecord.failure_details`, explicitly covers first-attempt terminal failure and adds `customer_invalid`, `payment_method_currency_invalid` and `rejected_by_partner`. The required event list and pause option remain unchanged. December qualifies the hard-decline rule as the default and omits `transaction_not_allowed`, without establishing that Stripe now retries that code. (November L63–98, December L85–124)

Evidence — [[raw/stripe-payments-off-session-payments-smart-retries-2026-12-29|Smart Retries on Off-Session Payments, December 29]] · Payment retries and preview interest L9–21, Smart Retries L23–33, Enable Smart Retries in the Dashboard L35–39, Change your API integration to use retries L41–67, Custom retry schedules L69–75, Direct Debit payments L77–83, Webhook events L85–109, Hard decline codes L111–124

## December 29, 2026 · Migrate from Payment Intents to the Off-Session Payments API

The December 29, 2026 guide moves recurring and unscheduled business-initiated payments from direct `PaymentIntent` requests with `off_session=true` to asynchronous `POST /v2/payments/off_session_payments` using `2026-12-16.preview` or later. It excludes Stripe Billing subscriptions and invoices. For delayed capture, keep using `Payment Intents` with `capture_method=manual`.

- Collect and save the customer’s payment method on-session with `Checkout Sessions` or, for directly managed flows, `Setup Intents` with `usage=off_session` to save without charging or `Payment Intents` with `setup_future_usage=off_session` to charge and save. Issuers can still decline later payments or require further authentication. (L17–23)
- Send JSON with the customer and saved payment method IDs. Supply `raw_amount.amount.value` in the smallest currency unit and `raw_amount.amount.currency`, or use `items` for Stripe Prices. Both `on_behalf_of` and `transfer_data` require separate Off-Session Payments private preview access and are unsupported with `items`. No confirmation step is needed. (L43–45, L99–122, L177–189)
- For saved cards, set `payment_method_options.card.stored_credential_usage` to `recurring` for regular payments or `unscheduled` for payments without a fixed schedule. `installment` is unsupported. Omit the field for non-card payments. Set the required `retries.enabled` to `true` for eligible failures or `false` to disable retries. (L126–128, L190–191)
- Before migration, configure a separate v2 thin-event destination and verify signatures with its own secret. Creation returns `pending_initial_attempt`. Under `v2.payments.off_session_payment.*`, `succeeded` confirms payment success, `attempt_failed` reports one failed authorization that Stripe might retry, and `failed` is terminal when retries are exhausted or impossible. Fetch the payment using the ID in `related_object`. (L47–75, L124, L132–165)
- When available, `payment_record` identifies the `PaymentRecord` containing outcome data. Charge-based workflows continue for Stripe-processed attempts that create a `Charge`. Reading `processor_details.stripe.charge` on the `PaymentAttemptRecord` also requires account access to that property. Orchestration attempts routed to other processors use `PaymentRecord` and `PaymentAttemptRecord` instead. (L25–29, L167–169)
- Send `Idempotency-Key` on creation. For the same operation within 30 days, reuse the key, API and account or sandbox. After a successful operation Stripe avoids a duplicate and can return an updated response. Keys do not deduplicate across APIs. (L130, L208)
- Test signatures, event processing and both failure paths in the sandbox. At cutover, record which integration owns each obligation. Let existing `PaymentIntent` retries finish with their handlers and reconciliation active. Exclude new v2 obligations from old creation and retry jobs. Track IDs and reconcile before replacing a payment. On rollback, redirect future obligations and keep processing existing v2 payments and retries. Before moving an unresolved obligation back, cancel its v2 payment if eligible and confirm the outcome. Never replace it while the outcome is uncertain. (L193–209)

On November 7, 2026, the migration guide required `2026-04-22.preview` for payment requests and illustrated `2026-10-28.preview` for event destination creation. On December 29, 2026, it specifies `2026-12-16.preview` or later for payments and illustrates that version for both operations. SDK guidance switches from the private to the public preview release channel without establishing account access or rollout. December adds `Checkout Sessions` alongside the retained direct collection options and explicitly rules out manual capture. (November L9–23, L33–43, L52–54, L98–100, December L9–23, L33–45, L54–56, L100–102)

November mapped value and currency under `amount`, required `cadence`, defaulted omitted `retry_details` to `none` and used `best_available` to enable retries. December maps raw amounts under `raw_amount.amount` or accepts `items`, gives card-only usage instructions and requires an explicit `retries.enabled` boolean. The example’s `false` is an opt-out. December adds private preview and itemization restrictions to `on_behalf_of` and `transfer_data`. The immediate status changes from `pending` to `pending_initial_attempt`. Both guides deliver authorization results asynchronously and distinguish a failed attempt from terminal failure. (November L43–47, L113–119, L144–146, L166–180, December L45–49, L113–130, L155–157, L177–191)

November described a `Charge` for every attempt and placed outcome data directly in `payment_record`. December limits Charge-based workflows to Stripe attempts creating a `Charge`, qualifies Charge ID access, distinguishes other processors and identifies `payment_record` as an optional link to outcome data. The dispute handler example changes from `charge.disputed` to `charge.dispute.created`. December expands November’s duplicate-prevention advice and sandbox checks with 30-day key reuse conditions and explicit cutover and rollback steps to prevent double collection across APIs. (November L25–29, L119, L156–158, L182–190, December L25–29, L130, L167–169, L193–209)

Evidence — [[raw/stripe-payments-off-session-payments-migrate-from-payment-intents-2026-12-29|Migrate from Payment Intents to the Off-Session Payments API, December 29]] · What stays the same L15–29, What changes L31–45, Set up event destinations L47–77, request replacement L79–130, Update your webhook handling L132–169, Parameter mapping L171–191, Test before migrating L193–199, Cut over production traffic L201–209

## December 29, 2026 · How Off-Session Payments work

Stripe’s December 29, 2026 integration guide explains how a server can charge a customer’s saved payment method using JSON API v2 `2026-12-16.preview` or later. Authorization runs asynchronously, so the integration must track payment outcomes through a separate v2 event destination.

- Obtain consent for future off-session payments and attach the saved method to the customer being charged. For an Accounts v2 customer, use `customer_account` instead of `customer` and a method attached to that account. Supported methods include saved cards, including those saved through Apple Pay or Google Pay, and ACH, SEPA, Bacs, Australia BECS and New Zealand BECS direct debits. Connect supports direct charges only. (L11–18, L168)
- Send `POST /v2/payments/off_session_payments` with either `raw_amount` for the final amount and currency or `items` for one-time Stripe Prices without custom unit amounts. Recurring Prices are excluded. For cards, set `payment_method_options.card.stored_credential_usage` to `recurring` or `unscheduled` according to the schedule. This classifies usage without scheduling payments. Omit it for non-card methods. (L63–91, L124–126)
- For itemized payments directly on a connected account, use `Stripe-Context`. Itemized payments exclude application fees, destination transfers and `on_behalf_of`. Before enabling `automatic_tax.enabled`, configure Stripe Tax with the business address and ensure Stripe can determine the customer’s tax location, product tax codes and price tax behavior. Read subtotal and tax in `total_details`. (L126–166)
- Optional `target_date` must be 3–15 calendar days ahead inclusive in `YYYY-MM-DD` format. Stripe schedules initial card authorization for that date. Bank debits can start earlier, and funds availability is unguaranteed. (L170)
- Use HTTPS and verify signatures with the separate v2 destination’s signing secret before processing events. A successful create request produces `created`. Wait for `v2.payments.off_session_payment.succeeded` before fulfillment. ACH and SEPA debits can move from `pending_initial_attempt` to `processing` on network submission. Bank-debit success follows the guarantee, and subsequent returns or disputes remain possible. (L20–61, L174–180, L239–241)
- Use the event’s `related_object.id` to retrieve the payment. The illustrated GET path uses `osp_test_12345abc`, while the event and response identify `osp_test_123456abcedf`. Retrieve the `PaymentRecord` referenced by `payment_record` using a preview API version and inspect `failure_details` for an attempt failure. (L180–211, L239, L245–285)
- Smart Retries requires `retries.enabled=true` at creation. Dashboard Payment retries allows 4–8 retries over 1 week to 2 months. Track eligible attempts through events because there is no next-retry timestamp. `attempt_failed` indicates retries remain. Pause only from `pending_retry` and explicitly resume before the window expires or the payment fails with `exceeded_retry_window`. (L56–58, L287, L343–359, L443–449)
- `failed` signals exhausted retries or a non-retryable failure. Inspect `failure_reason`. A missing customer is `customer_invalid`, distinct from `no_valid_payment_method` for a missing method or card or an inactive mandate. Terminal payments allow retrieval and metadata or description updates but no further authorization attempts. Use Payment Intents or Checkout Sessions for on-session recovery. (L58, L291, L330–339, L403–414)
- Cancellation is possible only in `pending_initial_attempt`, `pending_retry` or `paused` and can fail if authorization starts or finishes first. Processing and terminal payments cannot be canceled. Refund successful payments separately. Use a unique `Idempotency-Key` per operation and reuse it for the same request. After an uncertain pause, resume or cancel response, retrieve the current status before retrying because even the same key cannot ensure the operation remains valid. (L363, L427–433)
- Use a sandbox secret key for testing. An explicit `test_clock` overrides a clock inherited from the customer at creation. Later customer clock changes do not attach a clock to existing payments. After `pending_retry`, advance a separate clock by the configured retry period, wait for `ready`, then check payment status and increased `retries.attempts`. The guide supplies card and US bank account failure-then-success test methods. (L451–470, L528–533)

On November 7, 2026, the guide specified `2026-08-26.preview` for payment requests and illustrated `2026-10-28.preview` for event destination creation. On December 29, 2026, it requires `2026-12-16.preview` or later and illustrates that version for both operations. It adds explicit consent, attachment, Connect direct-charge and HTTPS signature-verification instructions and expands the named debit methods. Both captures require separate v2 event setup. (November L11–37, December L11–45)

November illustrated `amount`, `cadence`, `retry_details.retry_strategy=best_available` or an explicit retry policy, and initial status `pending`. December documents `raw_amount` or `items`, card-only usage classification, `retries.enabled=true` for Smart Retries and an example initial status of `pending_initial_attempt`. It adds itemization and tax restrictions, Accounts v2 customer selection and deferred-payment timing. The examples alone do not establish removal of earlier fields, a retry default or a mandatory migration for existing integrations. (November L55–135, December L63–176, L449)

November’s success prose used a plural event name despite the singular subscription, table and payload. December consistently uses `v2.payments.off_session_payment.succeeded` and replaces the capture-specific table wording with payment success. It explains bank-debit guarantees and possible later returns or disputes. Both captures retain the mismatched example GET ID. November’s blanket prohibition on further terminal operations gives way to explicit retrieval and metadata or description updates, with no further authorization attempts. December also adds cancellation limits, request retry safeguards, listing and expanded sandbox clock instructions. Smart Retry limits and the paused-window expiry consequence remain unchanged. (November L25–53, L135–171, L296–330, L374–382, L440–441, December L33–61, L174–211, L330–363, L403–470, L532–533)

Evidence — [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-12-29|How Off-Session Payments work, December 29]] · Before you begin L9–18, Register an event destination L20–61, Create an off-session payment L63–170, Listen for events L172–287, Handle terminal states L289–339, pause and cancellation L341–401, updates and listing L403–425, Handle idempotency L427–433, Payment Records and Smart Retries L435–449, sandbox and test methods L451–533

## December 29, 2026 · The Off-Session Payments API

A merchant can initiate a recurring or unscheduled payment against a saved payment method in one request and let Stripe handle retries. The December 29, 2026 overview illustrates a recurring card request using `2026-12-16.preview` without establishing authorization success or account eligibility.

- Obtain explicit consent for both saving the payment method and charging it off-session. Use it only as agreed, retain the written agreement and comply with applicable laws, regulations and network rules. Cover the specified transactions, timing, frequency, amount calculation and, for subscriptions, cancellation policy. (L49–62)
- Checkout Sessions can save a method with or without an initial payment and requires line item details. Payment Intents lets you calculate and supply the final amount using your own checkout logic. Setup Intents saves details without an initial charge for recurring payments or a one-time payment priced later. (L39–47)

On November 7, 2026, the `2026-04-22.preview` example used `amount`, `cadence=recurring` and `retry_details.retry_strategy=best_available` (L15–32). On December 29, 2026, the same POST example used `2026-12-16.preview`, `raw_amount.amount`, `payment_method_options.card.stored_credential_usage=recurring` and `retries.enabled=true` (L13–35). These are example changes without a stated migration requirement. December omits November’s private-preview notice and access form, which leaves availability unresolved (November L9, L61–73, December L5–11, L37, L62). December explicitly names Stripe Checkout and clarifies consent for both saving and off-session charging. The collection choices, use restrictions and written agreement obligations remain consistent (November L36–59, December L39–62).

Evidence — [[raw/stripe-payments-off-session-payments-2026-12-29|The Off-Session Payments API, December 29]] · How it works L9–37, Compatible APIs L39–47, Compliance L49–62

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-off-session-payments-smart-retries-2026-12-29|December 29, 2026 · Smart Retries on Off-Session Payments]]

- [[raw/stripe-payments-off-session-payments-migrate-from-payment-intents-2026-12-29|December 29, 2026 · Migrate from Payment Intents to the Off-Session Payments API]]

- [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-12-29|December 29, 2026 · How Off-Session Payments work]]

- [[raw/stripe-payments-off-session-payments-2026-12-29|December 29, 2026 · The Off-Session Payments API]]

- [[raw/stripe-payments-off-session-payments-smart-retries-2026-11-07|payments/off-session-payments/smart-retries · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-migrate-from-payment-intents-2026-11-07|payments/off-session-payments/migrate-from-payment-intents · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-integrate-with-off-session-payments-2026-11-07|payments/off-session-payments/integrate-with-off-session-payments · 2026-11-07]]

- [[raw/stripe-payments-off-session-payments-2026-11-07]] — 2026-11-07 full webpage capture (73 lines)
- [[raw/stripe-off-session-payments-api-2026]] — 2026-05-11 full webpage capture (63 lines)

## Related raw API references

- [[raw/stripe-payments-off-session-payments-orchestration-2026-11-07|payments/off-session-payments/orchestration · 2026-11-07]] — Stripe Orchestration for off-session card payments with the Off-Session Payments API
