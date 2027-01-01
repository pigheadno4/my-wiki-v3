---
title: "Stripe Treasury Money Movement"
type: concept
category: technology
tags: [stripe, treasury, financial-accounts, transfers, api-v1]
---

## Overview

Stripe Treasury for platforms v1 moves money into and out of a [[stripe-treasury-financial-accounts|FinancialAccount]]. The dated v1 families for [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers]], [[source-stripe-api-treasury-outbound-payments|Outbound Payments]], and [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers]] each point new integrations to a separate v2 family. The sections below describe the November v1 operations and their test helpers.

[[stripe-treasury-transactions|Treasury Transactions]] covers balance changes and the separate records for their component effects.

## Inbound Transfers

- Treasury for platforms v1 InboundTransfers add funds to a FinancialAccount from a PaymentMethod the user owns via ACH debit. The [[source-stripe-api-treasury-inbound-transfers|Inbound Transfers family reference]] directs new builds to v2 Inbound Transfers.
- [[source-stripe-api-treasury-inbound-transfers-cancel|Cancel a Treasury InboundTransfer]] returns the InboundTransfer on success and errors if already canceled or ineligible for cancellation.
- [[source-stripe-api-treasury-inbound-transfers-create|Create a Treasury InboundTransfer]] identifies the FinancialAccount receiving funds and the origin PaymentMethod to debit. A successfully created object starts in `processing`.
- The [[source-stripe-api-treasury-inbound-transfers-object#InboundTransfer lifecycle and returns|InboundTransfer Object]] describes success when confirmed funds lead to a created and posted Transaction. A return after success is tracked separately by `returned`. Failure details are set when `status=failed` or `returned=true`.

> [!warning] Contradiction
> The Object description says returned transfers have failure details (raw lines 36–37). The non-live Return fixture shows `returned=true` with `failure_details: null` (Return raw lines 28, 34 and 61). The captures leave the cause unresolved. See [[source-stripe-api-treasury-inbound-transfers-test-mode-return#Simulate return after success]].

- [[raw/stripe-api-treasury-inbound-transfers-list-2026-11-07]] — List Inbound Transfers with the required Financial Account and optional status filter. The List introduction and v1 family describe different movement directions.

- [[raw/stripe-api-treasury-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve endpoint.

- [[source-stripe-api-v2-money-management-inbound-transfers-create]] — Money Management v2. Creation inputs and version-scoped prerequisites.

- [[source-stripe-api-v2-money-management-inbound-transfers-object]] — Money Management v2. Object state fields and Money Management v2 scope.

- [[source-stripe-api-treasury-inbound-transfers-object#November 2024 Acacia InboundTransfer origin payment method|November 2024 Acacia InboundTransfer origin payment method]] — 2024-11-20.acacia changelog for the nullable response field and retained ACH rule.

- [[source-stripe-api-treasury-inbound-transfers-object#September 2026 Endive Treasury ACH return codes|September 2026 Endive Treasury ACH return codes]] — September 2026 Endive Treasury v1 ACH diagnostics with separate inbound and outbound states and paths

## Outbound Payments

- In Treasury for platforms v1, an OutboundPayment sends funds to another party’s external bank account or FinancialAccount. An OutboundTransfer serves a same-user account. The [[source-stripe-api-treasury-outbound-payments|Outbound Payments family reference]] directs new integrations to v2 Outbound Payments.
- [[source-stripe-api-treasury-outbound-payments-cancel|Cancel a Treasury OutboundPayment]] documents the cancellation route and errors for already canceled or otherwise ineligible payments.
- [[source-stripe-api-treasury-outbound-payments-create|Create a Treasury OutboundPayment]] documents the funding account, alternate destination-instrument fields, Customer matching, and network-specific descriptor limits.
- The [[source-stripe-api-treasury-outbound-payments-object#OutboundPayment lifecycle and destination arrival|OutboundPayment Object]] describes `posted` as confirmation that funds left the funding account. `expected_arrival_date` is an estimate, and failure to arrive is recorded as `returned`.

- [[raw/stripe-api-treasury-outbound-payments-list-2026-11-07]] — Outbound Payments List endpoint.

- [[raw/stripe-api-treasury-outbound-payments-retrieve-2026-11-07]] — Outbound Payments Retrieve endpoint.

- [[source-stripe-api-v2-money-management-outbound-payments-create]] — Money Management v2. Creation inputs and version-scoped prerequisites.

- [[source-stripe-api-v2-money-management-outbound-payments-object]] — Money Management v2. Object state fields and Money Management v2 scope.

- [[source-stripe-api-v2-money-management-outbound-payments-cancel#Cancel a processing Outbound Payment]] — Separate v2 Outbound Payment cancellation and its documented lifecycle.

- [[source-stripe-api-treasury-outbound-payments-object#September 2024 CHIPS wire tracking and nullable IMAD|September 2024 CHIPS wire tracking and nullable IMAD]] — Dated Treasury v1 CHIPS wire tracking on OutboundPayment and OutboundTransfer plus test helpers.

## Outbound Transfers

- A Treasury for platforms v1 OutboundTransfer uses a PaymentMethod belonging to the same entity. The [[source-stripe-api-treasury-outbound-transfers|Outbound Transfers family reference]] lists ACH and domestic wire to the user's own external bank account and directs new integrations to the linked v2 preview reference.
- [[source-stripe-api-treasury-outbound-transfers-cancel|Cancel a Treasury OutboundTransfer]] documents the pre-payout cancellation boundary and errors for already canceled or otherwise ineligible transfers.
- [[source-stripe-api-treasury-outbound-transfers-create|Create a Treasury OutboundTransfer]] documents the funding FinancialAccount, mutually exclusive destination-instrument fields, and initial `processing` status.
- The [[source-stripe-api-treasury-outbound-transfers-object#OutboundTransfer lifecycle and destination arrival|OutboundTransfer Object]] describes `posted` as confirmation that funds left the funding FinancialAccount. The expected arrival is an estimate. Failure to arrive is recorded as `returned` with separate return details.

- [[raw/stripe-api-treasury-outbound-transfers-list-2026-11-07]] — Outbound Transfers List endpoint.

- [[raw/stripe-api-treasury-outbound-transfers-retrieve-2026-11-07]] — Outbound Transfers Retrieve endpoint.

## Received Credits and Debits

- A Treasury for platforms v1 ReceivedCredit represents funds sent to a FinancialAccount through a movement initiated outside it. The [[source-stripe-api-treasury-received-credits|Received Credits family reference]] lists a test-mode Create helper and directs new integrations to the linked v2 preview reference.
- The [[source-stripe-api-treasury-received-credits-object|ReceivedCredit Object]] starts in `succeeded` on approval or `failed` on decline. A declined credit has a failure reason in `failure_code` and creates no Transaction. `reversal_details` is nullable.
- A Treasury for platforms v1 ReceivedDebit represents funds pulled from a FinancialAccount through a movement initiated outside it. The [[source-stripe-api-treasury-received-debits|Received Debits family reference]] lists a test-mode Create helper and directs new integrations to the linked v2 preview reference.
- The [[source-stripe-api-treasury-received-debits-object|ReceivedDebit Object]] starts in `succeeded` on approval or `failed` on decline. A declined debit exposes a reason in `failure_code` and has no Transaction. The field lists insufficient funds among the reasons.

- [[raw/stripe-api-treasury-received-credits-list-2026-11-07]] — List Received Credits using the documented Financial Account, linked flow, and status filters.

- [[raw/stripe-api-treasury-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve endpoint.

- [[raw/stripe-api-treasury-received-debits-list-2026-11-07]] — List Treasury Received Debits through the scoped Financial Account route.

- [[raw/stripe-api-treasury-received-debits-retrieve-2026-11-07]] — Received Debits Retrieve endpoint.

- [[source-stripe-api-v2-money-management-received-credits-object]] — Money Management v2. Object state fields and Money Management v2 scope.

- [[source-stripe-api-treasury-received-debits-object#January 2026 Clover ReceivedDebit top-up linkage|January 2026 Clover ReceivedDebit top-up linkage]] — January 2026 Clover changelog for identifying a top-up-origin Treasury ReceivedDebit by `linked_flows.topup`.

## Credit and Debit Reversals

- Treasury for platforms v1 can reverse some ReceivedCredits based on network and source flow. Reversing one creates a separate `CreditReversal`. The [[source-stripe-api-treasury-credit-reversals|Credit Reversals family reference]] directs new integrations to v2 Received Credits with a preview link.
- The [[source-stripe-api-treasury-credit-reversals-object|CreditReversal Object]] describes `processing` funds held by a pending Transaction while still in current balance. At `posted`, funds leave with the Transaction posting. The November reference lists `canceled` as currently unsupported.
- Treasury for platforms v1 can reverse some ReceivedDebits based on network and source flow. Reversing one creates a separate `DebitReversal`. Start with the [[source-stripe-api-treasury-debit-reversals|Debit Reversals family reference]].
- [[source-stripe-api-treasury-debit-reversals-create|Create a Treasury DebitReversal]] takes the original ReceivedDebit ID. Its non-live example returns a reversal still in `processing`.
- [[source-stripe-api-treasury-debit-reversals-list|List Treasury DebitReversals]] documents required FinancialAccount scope and separate resolution and status filters. It records the List-versus-Object enum difference.
- The [[source-stripe-api-treasury-debit-reversals-object|DebitReversal Object]] starts in `processing`. An adverse network resolution is `failed`; a favorable resolution is `succeeded` and creates a crediting Transaction.

- [[raw/stripe-api-treasury-credit-reversals-create-2026-11-07]] — Credit Reversals Create endpoint.

- [[raw/stripe-api-treasury-credit-reversals-list-2026-11-07]] — List Credit Reversals in the scoped Treasury family and inspect the documented filters and status example.

- [[raw/stripe-api-treasury-credit-reversals-retrieve-2026-11-07]] — Credit Reversals Retrieve endpoint.

- [[raw/stripe-api-treasury-debit-reversals-retrieve-2026-11-07]] — Debit Reversals Retrieve endpoint.

## Test helpers

- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail|Test-mode InboundTransfer Fail]] describes the `processing`-to-`failed` transition and records the discrepancy with the Returns wording.
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return|Test-mode InboundTransfer Return]] requires `succeeded` and marks the return separately while linking a ReceivedDebit. Its example leaves `failure_details` null, which differs from the object description.
- [[source-stripe-api-treasury-outbound-payments-test-mode-post|Test-mode OutboundPayment Post]] simulates the `processing`-to-`posted` transition and documents already-posted and ineligible errors.
- [[source-stripe-api-treasury-outbound-payments-test-mode-return|Test-mode OutboundPayment Return]] documents a `processing` prerequisite, an optional return code, and errors for already returned or ineligible payments.
- [[source-stripe-api-treasury-outbound-payments-test-mode-update|Test-mode OutboundPayment Update]] sets tracking details on an eligible noncancelable test payment. It errors if tracking details were already set.
- [[source-stripe-api-treasury-outbound-transfers-test-mode-post|Test-mode OutboundTransfer Post]] simulates `processing` to `posted` and documents already-posted and ineligible errors.
- [[source-stripe-api-treasury-outbound-transfers-test-mode-return|Test-mode OutboundTransfer Return]] requires `processing` and returns the object in `returned`. The example retains both posting and return timestamps.
- [[source-stripe-api-treasury-outbound-transfers-test-mode-update|Test-mode OutboundTransfer Update]] sets tracking details on an eligible noncancelable test transfer. The helper errors if tracking details were already set.
- [[source-stripe-api-treasury-received-credits-test-mode-create|Create a test-mode ReceivedCredit]] simulates a third-party initiated credit. The reference marks `network` required while describing a fallback, leaving omission behavior unresolved.
- [[source-stripe-api-treasury-received-debits-test-mode-create|Create a test-mode ReceivedDebit]] simulates a third-party initiated debit. The reference marks `network` required while describing a fallback, leaving omission behavior unresolved.

- [[raw/stripe-api-treasury-inbound-transfers-test-mode-succeed-2026-11-07]] — Test helper for Inbound Transfers, succeed operation.

- [[raw/stripe-api-treasury-outbound-payments-test-mode-fail-2026-11-07]] — Test helper for Outbound Payments, fail operation.

- [[raw/stripe-api-treasury-outbound-transfers-test-mode-fail-2026-11-07]] — Test helper for Outbound Transfers, fail operation.

## Related routes

- [[source-stripe-treasury-connect-legacy-v1-examples-moving-money]] — November 2026 Treasury for platforms legacy v1 guide to bank account ownership, PaymentMethod attachment, verification and vendor payment examples.

> [!warning] Contradiction
> The legacy v1 guide’s verification instructions and examples disagree on `instant` versus `automatic`, the bank collection method name, whether acceptance completes verification, and microdeposit amounts versus a descriptor code. See [[source-stripe-treasury-connect-legacy-v1-examples-moving-money]].

- [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines]] — November 2026 legacy Treasury for platforms v1 guide to network timing, partner cutoffs, payout eligibility and same-day ACH limits.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-credit-reversals]] — November 2026 legacy Treasury for platforms v1 guide to connected-account credit reversal eligibility, creation, lookup, testing and webhooks.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers]] — November 2026 Treasury for platforms legacy v1 implementation guide covering inbound ACH review, availability holds, same-day risk, return reconciliation and testing.

> [!warning] Contradiction
> The retrieval example requests financial account expansion but shows an expanded transaction. The general processing-at-creation description omits the requires_confirmation exception for accounts with platform review enabled. See [[source-stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers]].

- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits]] — November 2026 legacy Treasury for platforms v1 guide to connected-account ReceivedCredits, RTP settlement and finality, testing and webhooks.

> [!warning] Contradiction
> The v1 guide’s ACH test example mixed external-bank and same-platform origins, leaving the simulated source unclear (L156–L168). See [[source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits]].

- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-into-financial-accounts]] — November 2026 legacy Treasury for platforms v1 guide to financial account funding, conditional credit reversals and testing incoming money flows.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-out]] — November 2026 legacy Treasury for platforms v1 guide to outbound flows, bank account attachment, returns and network-specific tracking.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-noc-sec-handling]] — Legacy Treasury for platforms v1 guide to ACH account corrections, webhook and email notifications, and SEC codes by account ownership.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals]] — November 2026 legacy Treasury for platforms v1 guide to debit reversal eligibility, ACH return deadlines, connected-account requests, testing and webhooks.

> [!warning] Contradiction
> The guide’s examples list processing, canceled and completed as status values, while the concept’s DebitReversal Object entry describes failed and succeeded as network outcomes. The difference remains unresolved (L93–L101, L120–L125). See [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals]].

- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-payments]] — November 2026 legacy Treasury for platforms v1 implementation guide for third-party outbound payments, network prerequisites, balance changes and test workflows.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers]] — November 2026 legacy Treasury for platforms v1 OutboundTransfer guide covering same-owner destinations, ACH and wire requirements, cancellation, balance effects and sandbox testing.

> [!warning] Contradiction
> The guide says the sandbox return helper starts from `posted` (L372–L374), while the concept’s test-mode Return reference requires `processing`. The prerequisite remains unresolved. See [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers]].

- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits]] — November 2026 Treasury for platforms legacy v1 ReceivedDebit guide covering withdrawal webhooks, late InboundTransfer returns and sandbox simulation.

> [!warning] Contradiction
> The legacy v1 guide used different linked-flow fields for the original InboundTransfer (L91–L96, L149) and omitted the success filter from a list example described as returning the last successful debit (L124–L133). See [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits]].

- [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts]] — November 2026 legacy Treasury for platforms v1 guide to payout destinations, speeds, sandbox testing and platform top-ups.

> [!warning] Contradiction
> In the November 7, 2026 captures, the [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts|legacy v1 payouts guide]] says standard manual payouts generally arrive within two hours and instant manual payouts within 30 minutes for platforms with faster payouts enabled. The [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines|legacy v1 timing guide]] and the [[source-stripe-treasury-connect-money-movement-timelines|current timing guide]] give one business day for standard and within an hour for eligible instant payouts. The standard estimates disagree. The instant windows overlap. These guides do not establish a single delivery time.

- [[source-stripe-treasury-connect-legacy-v1-moving-money-regulatory-receipts]] — November 2026 legacy Treasury for platforms v1 guide to regulatory disclosures, connected-account receipt access and hosted receipt URLs across seven money movement resources.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-working-with-bankaccount-objects]] — Legacy Treasury for platforms v1 guide to US bank account attachment, verification and mandates across inbound transfers, outbound transfers and outbound payments.
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments]] — November 2026 guide to preview v2 OutboundPayments for existing Treasury for platforms v1 integrations, including recipient setup, payout limits, private-preview checks and sandbox testing.

> [!warning] Contradiction
> The November 7 guide’s US sandbox example used `pending` where the general table started at `processing`. The [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments#December 29, 2026 · Moving money using OutboundPayment v2 objects|December 29 guide]] shows `processing` for OutboundPayments and OutboundTransfers to test account `000666666662`. The conflicting financial-account request formats remain unresolved (November lines 541–601 and December lines 611–671).

> [!warning] Contradiction
> For US ACH payroll, the [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments|mixed-version guide]] uses `transaction_purpose` for v2 OutboundPayments on legacy v1 integrations. The [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments|v2 guide]] uses `transaction_purpose` for Payout Intents and `purpose` for Outbound Payments. The November 7, 2026 captures leave the applicable OutboundPayment field unresolved.


- [[source-stripe-treasury-connect-money-movement-timelines]] — November 2026 Treasury for platforms guide to network and partner cutoffs, Direct FedACH private preview, inbound arrival conditions, payout eligibility and same-day ACH limits.

> [!warning] Contradiction
> The guide defined tracking receipt as settlement confirmation, but Direct FedACH tables showed tracking before Federal Reserve settlement (L34–L35, L71–L83). See [[source-stripe-treasury-connect-money-movement-timelines]].

- [[stripe-bank-transfers]] — Customer Balance funding and bank-transfer payment guidance have their own scope.

- [[stripe-balance-debit-agreements]] — Separate balance-debit agreement, payment method and mandate workflow.

- [[source-stripe-global-payouts#November 2026 Stripe Global Payouts overview]] — November 2026 product guide for Treasury setup, sender availability and private-preview access requests.

- [[source-stripe-issuing-customer-support]] — November 2026 Treasury support lookup covering features, cancellation checks, and conditional ACH return windows.

## December 2026 documentation

- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments#December 29, 2026 · Moving money using OutboundPayment v2 objects|Moving money using OutboundPayment v2 objects]] — Stripe Treasury for platforms legacy v1 guide to `2026-12-16.preview` v2 OutboundPayments, domestic US RTP and private-preview paper checks.

- [[source-stripe-treasury-connect-money-movement-timelines#December 29, 2026 · Money movement timelines|Money movement timelines]] — Stripe Treasury for platforms timing guide covering network cutoffs, SEPA Instant limits and manual payouts to financial accounts through `POST /v1/payouts`.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits#December 29, 2026 · Moving money using ReceivedCredit objects|Moving money using ReceivedCredit objects]] — December 2026 legacy Stripe Treasury for platforms v1 guide to connected-account `ReceivedCredit` retrieval, RTP finality, testing and webhooks.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits#December 29, 2026 · Moving money using ReceivedDebit objects|Moving money using ReceivedDebit objects]] — Stripe Treasury for platforms legacy v1 guide to tracking `ReceivedDebit` withdrawals, identifying late `InboundTransfer` returns and simulating debits in sandboxes.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals#December 29, 2026 · Moving money using DebitReversal objects|Moving money using DebitReversal objects]] — December 2026 Stripe Treasury for platforms legacy v1 guide to reversing eligible received debits, ACH deadlines and conflicting retrieval and list status examples.
- [[source-stripe-global-payouts#December 29, 2026 · Global Payouts|Global Payouts]] — December 2026 Stripe Global Payouts guide to Treasury setup, destination coverage, sender access and the Connect option for unsupported regions.
