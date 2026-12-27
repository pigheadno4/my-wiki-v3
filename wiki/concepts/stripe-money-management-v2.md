---
title: "Stripe Money Management API v2"
type: concept
category: technology
tags: [stripe, money-management, treasury, api-v2]
---

## Overview

- [[source-stripe-treasury-connect-moving-money-fund-a-financial-account]] — November 2026 Treasury for platforms funding guide covering v1 payouts and Balance Settings, v2 bank funding, Bacs mandates, check capture and received credits.
- [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments]] — November 2026 Treasury for platforms v2 guide to Payout Intents and Outbound Payments, sender ownership, scheduling, failure recovery and regional verification.

> [!warning] Contradiction
> The guide lists `card` in the US USD table but requests `cards` in the push-to-card setup example (L263, L399–L413). See [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments]].

> [!warning] Contradiction
> For US ACH payroll, the [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments|mixed-version guide]] uses `transaction_purpose` for v2 OutboundPayments on legacy v1 integrations. The [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments|v2 guide]] uses `transaction_purpose` for Payout Intents and `purpose` for Outbound Payments. The November 7, 2026 captures leave the applicable OutboundPayment field unresolved.


- [[source-stripe-treasury-connect-moving-money-out-of-outbound-transfers]] — November 2026 Treasury for platforms v2 guide to same-owner outbound transfers, financial address provisioning, regional payee verification and delivery options.

> [!warning] Contradiction
> The UK and EU examples showed credentials on pending non-live addresses despite instructions to retrieve and share credentials when active (L112–L162). The USD wire table estimated one business day, while the wire instructions described typical same-business-day completion (L39, L440–L442). See [[source-stripe-treasury-connect-moving-money-out-of-outbound-transfers]].

- [[source-stripe-treasury-connect-moving-money-received-debits]] — November 2026 Treasury for platforms v2 preview guide to connected-account received debits, GB mandates, disputes and sandbox simulations.

- [[source-stripe-money-management]] — Related navigation for the November 2026 Treasury product overview, covering account funding, transfers, third-party payments and embedded finance for Connect platforms.


This page covers the Money Management v2 references for Financial Addresses, Inbound Transfers, Outbound Payments and Received Credits. The [[stripe-treasury-money-movement|Treasury v1]] families and [[stripe-treasury-transactions|Treasury v1 transaction records]] have separate contracts. The [[source-stripe-api-v2-core-events-event-types#Trigger and family locators|public thin-event catalog]] identifies the v2 money-management triggers.

- [[source-stripe-api-changelog#April 2025 Global Payouts preview launch|April 2025 Global Payouts preview launch]] — April 2025 preview launch in the US and UK, resource directions and historical API scope.
- [[source-stripe-api-changelog#June 2025 Money Management v2 preview migration|June 2025 Money Management v2 preview migration]] — See the June 2025 Money Management v2 preview migration for the Financial Account opening state, Received Credit balance-transfer fields and outbound Create error mappings.

- [[source-stripe-api-treasury-financial-accounts#August 2025 preview Money Management FinancialAccount display name|August 2025 preview Money Management FinancialAccount display name]] — August 2025 preview changelog for naming a FinancialAccount in the Create request and object.

- [[source-stripe-api-treasury-financial-accounts#October 2025 preview Money Management Financial Account update|October 2025 preview Money Management Financial Account update]] — October 2025 preview Update for `metadata` and `display_name` on a Money Management v2 Financial Account.
- [[source-stripe-api-changelog#January 2026 preview card Payout Method fingerprint|January 2026 preview card Payout Method fingerprint]] — The dated preview documents a merchant-scoped card fingerprint on Payout Method retrieval.

- [[source-stripe-api-changelog#February 2026 preview Money Management Transaction flow nullability|February 2026 preview Money Management Transaction flow nullability]] — February 2026 preview replaces the prior `flow.type=other` fallback with a nullable Transaction flow and marks both flow schema paths optional.
- [[source-stripe-api-changelog#April 2026 preview Money Management transaction categories|April 2026 preview Money Management transaction categories]] — The April 2026 Dahlia preview dates the replacement of generic `return` for new transactions with five flow-specific reversal categories and adds `stripe_fee_tax` on v2 Transaction and TransactionEntry.

- [[source-stripe-api-treasury-financial-accounts#June 2026 preview Financial Accounts status filter|June 2026 preview Financial Accounts status filter]] — June preview v2 Financial Accounts List replaces singular `status` with the `statuses` array.

## Financial address credit simulation

For external-bank funding, the Financial Addresses overview gives a default of one active or pending address per currency per Financial Account. The list of operations includes a distinct Credit test helper. See [[source-stripe-api-v2-money-management-financial-addresses#External-bank funding address limit]].

The v2 Sandbox-only Financial Address helper returns a Simulation object. A ReceivedCredit is the eventual result, which can carry a supplied statement descriptor. The sample has an `accepted` status and a conflicting `livemode` flag. See [[source-stripe-api-v2-money-management-financial-addresses-credit#Simulate a Sandbox credit]].

- [[raw/stripe-api-v2-money-management-financial-addresses-credit-simulation-object-2026-11-07]] — Financial Addresses Credit simulation object reference.

- [[source-stripe-api-v2-money-management-financial-addresses#June 2026 preview Financial Address SWIFT to BIC migration|June 2026 preview Financial Address SWIFT to BIC migration]] — Breaking preview BIC field rename for Financial Address US bank credentials and the separately stated request warning.

- [[source-stripe-api-v2-money-management-financial-addresses#September 2026 preview Financial Address and Received Credit shapes|September 2026 preview Financial Address and Received Credit shapes]] — The September 2026 Money Management v2 preview changes Financial Address Create, object, List and Retrieve. Test helpers have their own routes.
- [[source-stripe-api-v2-money-management-financial-addresses-credit#September 2026 preview Financial Address test-helper namespace migration|September 2026 preview Financial Address test-helper namespace migration]] — The September 2026 preview moves the two Financial Address test helpers to the Money Management namespace and changes returned object-type names.

## Inbound Transfers

A v2 InboundTransfer moves funds from a user-owned PaymentMethod to a Financial Account owned by that same user. See [[source-stripe-api-v2-money-management-inbound-transfers#Same-user transfer direction]].

v2 Inbound Transfer creation requires a verified bank credential and an active InboundTransferMandate when the scheme requires one, such as UK Bacs. Limits vary by account and rail, and the endpoint documents a managed-account creation error. See [[source-stripe-api-v2-money-management-inbound-transfers-create#Eligibility and errors]].

The v2 Inbound Transfer List exposes a creation-time filter and a page token, with nullable next and previous page URLs in the response schema. See [[source-stripe-api-v2-money-management-inbound-transfers-list#Response example and qualifications]] for the opaque example values and mode discrepancy.

For the v2 Inbound Transfer object, the most recent `transfer_history` entry's type indicates current status. See [[source-stripe-api-v2-money-management-inbound-transfers-object#Determine current status from history]].

- [[raw/stripe-api-v2-money-management-inbound-transfers-retrieve-2026-11-07]] — Inbound Transfers Retrieve reference.

- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — November 2026 consumer prepaid platform funding through an ACH pull to the platform FinancialAccount.

## Outbound Payments

Only processing v2 Outbound Payments can be canceled. The API distinguishes already canceled from ineligible for cancellation. See [[source-stripe-api-v2-money-management-outbound-payments-cancel#Cancel a processing Outbound Payment]].

v2 Create requires RecipientVerification where recipient-name verification is mandated. Separate destination-default errors cover a missing payout method with no default and missing currency plus missing payout method when the recipient has multiple currency default pairs. See [[source-stripe-api-v2-money-management-outbound-payments-create#Required request objects and destination defaults]].

v2 Outbound Payments List supports a recipient filter and an array of statuses. See [[source-stripe-api-v2-money-management-outbound-payments-list#Filters and page navigation]]. Its status descriptions distinguish a pending hold from funds that have left and a later returned payment recorded by a second posted Transaction. See [[source-stripe-api-v2-money-management-outbound-payments-list#Transaction effects by status]].

The v2 Outbound Payment `posted` state means that funds left the source and the underlying Transaction posted. `returned` means the payment failed to arrive and a second posted Transaction returned funds on the same flow. See [[source-stripe-api-v2-money-management-outbound-payments-object#Payment state and Transaction effects]].

- [[raw/stripe-api-v2-money-management-outbound-payments-2026-11-07]] — Outbound Payments API family and operation map.

- [[raw/stripe-api-v2-money-management-outbound-payments-retrieve-2026-11-07]] — Outbound Payments Retrieve reference.

- [[source-stripe-api-changelog#July 2025 Money Management v2 financial address requirement preview|July 2025 Money Management v2 financial address requirement preview]] — See the July 2025 Money Management v2 financial address requirement preview for the missing-active-address HTTP 400 and the documented creation remedy.

- [[raw/stripe-changelog-clover-2025-09-30-outbound-setup-intents-2026-11-07]] — 2025-09-30.preview reference. Dated preview Outbound SetupIntents for payment credential setup.

- [[source-stripe-api-changelog#October 2025 preview Outbound Setup Intent crypto wallet errors|October 2025 preview Outbound Setup Intent crypto wallet errors]] — October 2025 preview error mapping for `crypto_wallet` on Outbound Setup Intent Create.
- [[source-stripe-api-changelog#January 2026 preview Outbound Setup Intent errors|January 2026 preview Outbound Setup Intent errors]] — January 2026 preview Outbound Setup Intent error-code migration, including the conflicting invalid-code descriptions.
- [[source-stripe-api-changelog#December 2025 Money Management v2 cross-border payout preview|December 2025 Money Management v2 cross-border payout preview]] — The dated Global Payouts preview links thirteen recipient markets to read-only default destination types and separates bank setup from payout creation.
- [[source-stripe-api-changelog#December 2025 preview Payout Method errors|December 2025 preview Payout Method errors]] — This preview documents generic Payout Method action codes and the separate alternate-resource error type.
- [[source-stripe-api-changelog#January 2026 Money Management v2 external credential references preview|January 2026 Money Management v2 external credential references preview]] — The dated preview adds a read-only reference from eligible Vault and Payout Method credential objects to their originating External Account.
- [[source-stripe-api-v2-core-accounts-object#January 2026 preview cross-border payout country expansion|January 2026 preview cross-border payout country expansion]] — The dated January preview documents 15 new recipient markets and their read-only default destination type mappings.

- [[source-stripe-api-v2-core-accounts-object#February 2026 preview Global Payouts recipient expansion|February 2026 preview Global Payouts recipient expansion]] — February 2026 preview lists 12 additional Global Payouts recipient markets and their read-only default destination types.
- [[source-stripe-api-v2-money-management-outbound-payments-create#February 2026 preview Outbound Payment purpose|February 2026 preview Outbound Payment purpose]] — February 2026 preview introduces optional payment purpose on v2 Outbound Payment Create and object readback.
- [[source-stripe-api-changelog#February 2026 preview Payout Method bank account identification|February 2026 preview Payout Method bank account identification]] — February 2026 preview documents nullable SWIFT/BIC and branch ID readback on bank-account Payout Methods.
- [[source-stripe-api-changelog#March 2026 preview Transaction context|March 2026 preview Transaction context]] — March 2026 preview documents optional Transaction descriptions and counterparty names, including the Outbound Payment recipient example.
- [[source-stripe-api-changelog#March 2026 preview Money Management v2 multicurrency credentials|March 2026 preview Money Management v2 multicurrency credentials]] — The March 25, 2026 preview separates foreign-currency payout credential support from the named local-currency-only Outbound Payments, Outbound Transfers, and Inbound Transfers flows.
- [[source-stripe-accounts-v2-use-accounts-as-customers#April 2026 preview Accounts v2 payment credential reuse|April 2026 preview Accounts v2 payment credential reuse]] — The April 22, 2026 public preview documents reuse of an eligible PaymentMethod to create a PayoutMethod for the same Accounts v2 recipient, with US debit cards and US bank accounts named as initial examples.

- [[source-stripe-api-changelog#March 2026 preview Payout Method restricted property]] — 2026-03-25.preview reference. Dated Payout Method restricted response property.

- [[source-stripe-api-v2-core-accounts-object#April 2026 preview Global Payouts recipient expansion]] — 2026-04-22.preview reference. Dated recipient expansion and Japan bank-account enum compatibility.

- [[source-stripe-api-v2-core-accounts-object#May 2026 preview Global Payouts recipient expansion|May 2026 preview Global Payouts recipient expansion]] — The May 2026 preview lists 20 additional Global Payouts recipient destinations and their read-only Accounts v2 default destination types.

- [[source-stripe-api-changelog#August 2026 preview Payout Method disable and re-enable|August 2026 preview Payout Method disable and re-enable]] — Dated preview Disable and re-enable paths, disabled usage and List filters, and the default-method error.
- [[source-stripe-api-changelog#August 2026 preview Payout Method and Vault bank credentials|August 2026 preview Payout Method and Vault bank credentials]] — The August 2026 preview renames the Payout Method bank-account delivery scheme field and adds a separate restriction flag to US and GB Core Vault bank-account objects.
- [[source-stripe-api-changelog#September 2026 preview Global Payouts estimated network fee details|September 2026 preview Global Payouts estimated network fee details]] — The September 2026 preview adds a network fee estimate type and optional network details to Outbound Payment Quotes.
- [[source-stripe-api-changelog#September 2026 preview Payout Method usage eligibility and Vault errors|September 2026 preview Payout Method usage eligibility and Vault errors]] — The September 2026 preview adds Payout Method usage ineligibility and moves archival state. Its GB Confirmation of Payee change is scoped to payment eligibility.

- [[source-stripe-accounts-v2-use-accounts-as-customers#November 2026 Global Payouts credential reuse]] — November 2026 preview guide for eligible credentials, asynchronous payout method projection and setup before payout.
- [[source-stripe-global-payouts-manage-payouts#November 2026 managing Stripe Global Payouts]] — November 2026 guide to Intent and attempt states, review, tracing, cancellation, conditional reversal and reporting.
- [[source-stripe-global-payouts-payout-methods#November 2026 sender rails and capabilities]] — Dated Global Payouts capability and arrival tables, plus the sending and receiving amount checks.
- [[source-stripe-global-payouts-recipient-countries#November 2026 recipient countries and currencies]] — Dated recipient country and currency lookup for US and UK senders, including API private-preview currencies.
- [[source-stripe-global-payouts-recipient-creation#November 2026 Global Payouts recipient creation]] — Dated recipient onboarding, Account Link lifetime and capability readiness guide.
- [[source-stripe-global-payouts-recipient-requirements#November 2026 Global Payouts recipient requirements]] — Dated sender and recipient intake matrix by business type, currency and method.
- [[source-stripe-global-payouts-send-money#November 2026 sending Stripe Global Payouts]] — Dated PayoutIntent review, UK Confirmation of Payee, scheduling and retry workflow.
- [[source-stripe-global-payouts-send-money-stablecoins#API prerequisites and payout states]] — Dated wallet-payout requirements, single-attempt OutboundPayment behavior and on-chain submission scope. See the same guide’s separate [[source-stripe-global-payouts-send-money-stablecoins#Private preview stablecoin-funded bank payouts|private-preview bank payout flow]].

- [[raw/stripe-global-payouts-send-money-apple-pay-2026-11-07]] — Dated Global Payouts Apple Pay platform selector.

- [[source-stripe-global-payouts-send-money-stablecoins#Public preview crypto wallet payouts]] — External wallet payouts and separate private-preview stablecoin-funded bank route.

- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — November 2026 consumer prepaid funding from a platform FinancialAccount to a connected consumer FinancialAccount and the effect of insufficient funds on authorizations.

## March 2026 preview Transaction context

- [[source-stripe-api-changelog#March 2026 preview Transaction context]] — March 2026 preview Transaction fields include optional descriptions that typically describe the related flow and optional counterparty names. The release illustrates the name with an Outbound Payment recipient.

- [[source-stripe-api-changelog#September 2026 preview Adjustment flow and Money Management date filters|September 2026 preview Adjustment flow and Money Management date filters]] — The September 2026 preview opens the Adjustment flow type and changes creation-time filters on three List endpoints.

## Received Credits

The v2 Received Credits List documents creation-time filtering and page-token navigation with nullable page URLs. Its only listed error is generic HTTP 404 `not_found`. See [[source-stripe-api-v2-money-management-received-credits-list#Creation-time filtering and page navigation]].

A v2 Received Credit can succeed and update the balance before funds are available. A failed credit leaves the existing balance unchanged, while a return deducts the original credit amount and sends it back to the originator bank. See [[source-stripe-api-v2-money-management-received-credits-object#Balance and availability by status]].

- [[raw/stripe-api-v2-money-management-received-credits-2026-11-07]] — Received Credits API family and operation map.

- [[raw/stripe-api-v2-money-management-received-credits-retrieve-2026-11-07]] — Received Credits Retrieve reference.

- [[source-stripe-api-v2-money-management-received-credits-object#December 2025 preview connected-account Transfer reconciliation|December 2025 preview connected-account Transfer reconciliation]] — The dated preview identifies the nested balance-transfer type and Transfer ID for connected-account-to-platform reconciliation.

- [[source-stripe-api-v2-money-management-received-credits-object#June 2026 preview Received Credit bank account holder name|June 2026 preview Received Credit bank account holder name]] — Conditional originating-bank account holder name on the June preview US bank-transfer branch.

- [[source-stripe-api-v2-money-management-received-credits-object#July 2026 preview Received Credit payout field deprecation|July 2026 preview Received Credit payout field deprecation]] — Dated preview readback for payout-origin balance transfers and the `payout_v1` migration.

- [[source-stripe-api-v2-money-management-financial-addresses#September 2026 preview Financial Address and Received Credit shapes|September 2026 Received Credit shape changes]] — The preview adds `amount_received` and moves bank-transfer origin type to the originating bank account branch.

## Received Debits

- [[source-stripe-api-changelog#July 2026 preview Received Debit bank transfer credential compatibility|July 2026 preview Received Debit bank transfer credential compatibility]] — Money Management v2 response readers must check optional `bank_transfer.us_bank_account` before accessing it. The changelog warns of null for another payment method type and leaves omission and supported transfer types unspecified.

- [[source-stripe-api-changelog#June 2026 preview Received Debit inactive capability]] — 2026-06-24.preview reference. Dated Money Management v2 Received Debit failure reason and separate Treasury v1 scope.

## Events and states

- [[raw/stripe-api-v2-money-management-inbound-transfers-event-types-2026-11-07]] — Inbound Transfers event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-outbound-payments-event-types-2026-11-07]] — Outbound Payments event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-money-management-received-credits-event-types-2026-11-07]] — Received Credits event identifiers and trigger descriptions.

- [[source-stripe-api-v2-core-events-event-types#Trigger and family locators]] — Public thin-event catalogue and the scoped v2 Money Management state and availability triggers.

- [[source-stripe-api-v2-core-events-event-types#July 2025 preview Global Payouts payout method update event|July 2025 preview Global Payouts payout method update event]] — July 2025 preview Global Payouts changelog for the Payout Method update event and bank account type readback.

- [[source-stripe-api-v2-core-events-event-types#December 2025 preview Payout Method created event|December 2025 preview Payout Method created event]] — The dated event trigger covers Payout Method creation or availability across credential collection paths.

- [[source-stripe-api-changelog#June 2026 preview Received Debit inactive capability|June 2026 preview Received Debit inactive capability]] — June preview `ReceivedDebit.status_details.failed.reason=capability_inactive` when the debit fails because its associated capability is inactive.
- [[source-stripe-api-changelog#June 2026 preview outbound internal review|June 2026 preview outbound internal review]] — Processing hold reasons, under-review triggers and failed-after-review reasons for preview Outbound Payments and Outbound Transfers.

- [[source-stripe-api-v2-core-events-event-types#September 2026 preview Treasury transaction pointer on Money Management events|September 2026 preview Treasury transaction pointer on Money Management events]] — September 2026 preview optional Treasury Transaction ID on the Money Management v2 transaction update event
