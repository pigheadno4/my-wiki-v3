---
title: "Stripe Issuing"
type: concept
category: technology
tags: [stripe, issuing, cards, cardholders, authorizations, transactions, disputes]
---

## Overview

- [[source-stripe-managed-support]] — Related November 2026 guide to Managed Support for Issuing and Treasury platforms, covering eligibility, service models, escalation responsibilities and email setup.


Stripe Issuing provides physical and virtual cards for cardholders. The API has separate resources for the issued card, authorization decisions, transactions and Issuing disputes. See [[stripe]] and the dated API references below.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia reference. Four Issuing and Treasury Account Session Create component controls.

- [[source-stripe-issuing-commercial-compliance]] — November 2026 Stripe guidance for US commercial Issuing launch, notices, disclosure, marketing, and recordkeeping.
- [[source-stripe-issuing-connect]] — November 2026 Accounts v1 Connect setup for Issuing capability, onboarding, and connected-account status.
- [[source-stripe-issuing-connect-v2]] — November 2026 Accounts v2 Issuing Connect guide for card creator capability, programs, onboarding and capability status.
- [[source-stripe-issuing-connect-inactive-accounts-management]] — November 2026 Issuing inactivity guide for account-level criteria, regional advance warnings, and reactivation.
- [[source-stripe-connect-api-onboarding#November 2026 connected-account Issuing terms acceptance]] — November 2026 connected-account Issuing terms guide for pre-submission representative confirmation and sponsor or regional disclosures.
- [[source-stripe-issuing-consumer-compliance]] — November 2026 Consumer Credit, Debit and Prepaid Card Issuing guide covering onboarding, servicing, disclosures, and US marketing and launch requirements.
- [[source-stripe-issuing-consumer-issuing]] — November 2026 Consumer Credit Issuing overview covering managed bank-sponsored program services, real-time decision factors, and US private-preview access.
- [[source-stripe-issuing-consumer-issuing-email-configuration]] — November 2026 Consumer Credit Issuing email sender roles and distinct regulated-notice and support domain setup.
- [[source-stripe-issuing-consumer-issuing-integrate]] — November 2026 Consumer Credit Issuing integration covering hosted and bring-your-own underwriting, credit policy, platform obligations, statements, and ACH repayments.
- [[source-stripe-issuing-consumer-issuing-webhooks]] — November 2026 Consumer Credit event guide covering account readback, card and authorization notifications, and statements.
- [[source-stripe-issuing-credit-report-credit-decisions-and-manage-aans]] — November 2026 Charge Card underwriting records, application and proactive decisions, corrections, and adverse action notice templates.
- [[source-stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions]] — November 2026 qualifying-platform regulatory JSON upload, File ID handoff to underwriting decisions, and correction requirements.
- [[source-stripe-issuing-customer-support]] — November 2026 program support responsibilities, Issuing resolution examples, and operational and executive complaint timelines.
- [[source-stripe-issuing-customize-your-program]] — November 2026 Issuing program choices for shared and dedicated BIN arrangements, card product data, network options, and benefit and reward enrollment.
- [[source-stripe-issuing-for-your-business]] — November 2026 own-business Issuing use cases, Standard limits, Custom program scope, and sandbox versus live access.
- [[source-stripe-issuing-global]] — November 2026 local commercial coverage, multinational eligibility and stablecoin-backed card public preview.
- [[source-stripe-issuing-how-issuing-works]] — November 2026 program setup, eligibility, preview labels and integration options.
- [[source-stripe-issuing-marketing-guidance-europe-uk]] — November 2026 capture of the dated UK and European commercial prepaid program messaging, approvals, disclosures and records requirements.
- [[source-stripe-issuing-migration-from-beta]] — Historical US beta API migration through March 1, 2021, with compatibility rules and Authorization, Transaction, Cardholder, Card and Dispute field changes.
- [[source-stripe-issuing-program-management]] — November 2026 operating-model responsibilities, approval paths and selection guidance for managed and processor-only Issuing.

- [[raw/stripe-issuing-2026-11-07]] — November 2026 raw reference — Issuing.

- [[raw/stripe-issuing-commercial-compliance-issuing-regulated-customer-notices-2026-11-07]] — November 2026 raw reference — Issuing regulated customer notices.

- [[source-stripe-issuing-consumer-issuing-how-it-works]] — November 2026 Stripe guide — How Consumer Credit Issuing works.

- [[source-stripe-issuing-credit-test-credit]] — November 2026 Stripe guide — Test your integration.

- [[raw/stripe-issuing-integration-guides-2026-11-07]] — November 2026 raw reference — Integration guides.

- [[source-stripe-issuing-issuing-watchlist]] — November 2026 Stripe guide — Issuing watchlist.

- [[raw/stripe-issuing-onboarding-overview-2026-11-07]] — Dated onboarding index with separate program variants.

- [[source-stripe-issuing-purchases-atm-usage]] — November 2026 Stripe guide — Use cards at automated teller machines (ATMs).

- [[source-stripe-issuing-stablecoin-cards-manage]] — November 2026 stablecoin card servicing, monthly Bridge statements, complaint reporting and dashboard responsibilities.
- [[source-stripe-issuing-stablecoin-cards-onboarding]] — November 2026 stablecoin card program approvals, internal production testing and external launch requirements.

- [[raw/stripe-issuing-sample-app-2026-11-07]] — November 2026 raw reference — Issuing and Treasury for platforms sample app.

- [[source-stripe-issuing-bridge-stablecoin-cards#November 2026 stablecoin card roles and purchase lifecycle]] — November 2026 Stripe guide — How Stripe, Bridge, and Privy work together.

## Cardholders and cards

- [[source-stripe-api-issuing-cardholders-create]] — November 2026 API reference for Cardholder creation, program-dependent type and review requirements.

- [[source-stripe-api-issuing-cardholders-object]] — November 2026 API object reference for Cardholder authorization status, verification and spending controls.

Cardholder status governs authorizations across attached cards. An active Cardholder’s attached-card authorizations can still be blocked pending identity verification. The separate `blocked` Cardholder status is irreversible.

- [[source-stripe-api-issuing-cards]] — November 2026 API family for card operations and lifecycle events.

- [[source-stripe-api-issuing-cards-create]] — November 2026 API reference for creating a physical or virtual Card, activation limits and replacements.

- [[raw/stripe-issuing-cards-virtual-issue-cards-2026-11-07]] — Dated virtual-card creation route selector for Cardholder Create and Card Create.

- [[source-stripe-api-issuing-cards-object]] — November 2026 Card schema, permanent cancellation, replacement and virtual credential scope.

Card status is separate from Cardholder status. A Card can be prevented from activating by past-due Cardholder requirements, and Card cancellation is permanent.

- [[raw/stripe-api-issuing-cardholders-list-2026-11-07]] — List Issuing Cardholders and follow the Cardholder object status reference.

- [[raw/stripe-api-issuing-cards-list-2026-11-07]] — List issued cards under the Issuing Card API.

- [[raw/stripe-api-issuing-cardholders-2026-11-07]] — Issuing Cardholders operation and event map.

- [[source-stripe-api-issuing-cards-create#September 2024 Acacia Issuing shipping validation|September 2024 Acacia Issuing shipping validation]] — Dated physical Card shipping address validation default and `submitted` response enum addition.

- [[source-stripe-api-account-sessions#January 2025 Acacia Issuing and Treasury embedded components|January 2025 Acacia Issuing and Treasury embedded components]] — 2025-01-27.acacia changelog for the Issuing and Treasury embedded component Create inputs.

- [[source-stripe-api-issuing-cards-create#August 2025 Basil Issuing virtual card expiration|August 2025 Basil Issuing virtual card expiration]] — August 2025 Basil changelog for the two virtual Card expiration inputs and date bounds.

- [[source-stripe-api-issuing-cards-object#November 2025 Clover Issuing fraud warnings|November 2025 Clover Issuing fraud warnings]] — The dated note distinguishes Card compromise signals from cardholder reports and Radar detection and scopes the webhook guidance to cardholder reports.

- [[source-stripe-api-issuing-cards-object#April 2026 Dahlia Issuing card presence spending controls|April 2026 Dahlia Issuing card presence spending controls]] — The April 22, 2026 Dahlia release documents Card and Cardholder spending controls based on card presence and distinct Authorization readback.

- [[source-stripe-api-issuing-cardholders-update#July 2026 preview Issuing Cardholder name updates|July 2026 preview Issuing Cardholder name updates]] — July preview Cardholder Update name input for legal name changes or corrections.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded issuing card]] — Embedded issuing card details, Account Session scope and scoped ephemeral keys.

- [[source-stripe-connect-supported-embedded-components-issuing-cards-list#November 2026 Connect embedded Issuing cards list]] — Embedded Issuing list responsibilities and Account Session scope.

- [[raw/stripe-issuing-connect-embedded-components-2026-11-07]] — November 2026 raw reference — Embed Issuing card management into your website.

- [[source-stripe-issuing-3d-secure]] — November 2026 Issuing 3DS guide for region-specific enrollment, cardholder contact, exemptions and verification readback.
- [[source-stripe-issuing-agents-mcp]] — November 2026 hosted MCP guide for eligible Cardholder and Card create methods, write permissions, and scoped session management.
- [[source-stripe-issuing-bridge-stablecoin-cards]] — November 2026 Bridge stablecoin-backed card guide for distinct consumer and commercial setup and ownership.
- [[source-stripe-issuing-cards-create-payment-method]] — November 2026 private-preview PaymentMethod Create guide for same-account Issuing Cards.
- [[source-stripe-issuing-cards-pin-management]] — November 2026 PIN guide for encrypted Create/Update, hosted display, verification timing and online/offline unblock.
- [[source-stripe-api-issuing-cards-create#November 2026 Issuing card replacements]] — November 2026 replacement guide for credential continuity, activation, cancellation, and card-on-file behavior.
- [[source-stripe-issuing-cards-virtual]] — November 2026 virtual card guide for display options, API credential expansion and the separately stated physical sandbox exception.
- [[source-stripe-issuing-connect-cardholders-and-cards]] — November 2026 Connect guide for account-scoped Cardholder and Card operations, different defaults, and already-open versus new authorizations.
- [[source-stripe-issuing-connect-cardholders-controls]] — November 2026 Connect Cardholder validation guide for pending review, requested details, and billing/name corrections.
- [[source-stripe-issuing-consumer-issuing-how-it-works]] — November 2026 Consumer Credit workflow covering US private-preview sponsorship, capital, underwriting, consumer onboarding, and staged card issuance.
- [[source-stripe-issuing-consumer-issuing-onboarding]] — November 2026 Consumer Credit onboarding exceptions, separate hosted and bring-your-own timers, fraud alert and offer handling, and later Cardholder watchlist screening.
- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — November 2026 Consumer prepaid debit guide covering capability readiness, v1 Cardholder and Card creation, consumer FinancialAccount attachment, and separate activation.
- [[source-stripe-issuing-controls-contact-info-change-alerts]] — November 2026 phone-number change alerts, recipient and GB/US delivery scope, shared fraud-challenge SMS opt-out, and platform-level Connect setting.
- [[source-stripe-api-issuing-cards-object#November 2026 Issuing payment-count lifecycle controls]] — November 2026 virtual card lifecycle controls, payment-count rules, USD 1 capture treatment and the force-post example after cancellation.
- [[source-stripe-issuing-controls-spending-controls]] — November 2026 Card and Cardholder spending controls, replacement aggregation, defaults and stablecoin program limits.
- [[source-stripe-issuing-elements]] — November 2026 Stripe.js Issuing Elements, per-card authorization and ephemeral-key scope, iframe display, and sandbox and live availability.
- [[source-stripe-issuing-integration-guides-b2b-payments]] — November 2026 US B2B walkthrough for company Cardholder and USD virtual Card creation and activation.
- [[source-stripe-issuing-integration-guides-embedded-finance]] — November 2026 US embedded finance sandbox for connected-account cards and Financial Account-backed authorization and capture.
- [[source-stripe-issuing-integration-guides-fleet]] — November 2026 Commercial Fleet sandbox for US operator accounts, individual drivers and embedded or API card creation.
- [[source-stripe-issuing-issuing-watchlist]] — November 2026 watchlist screening, Cardholder review and rejection states, physical shipment boundary, and sandbox simulation.
- [[source-stripe-issuing-processor-only-integration-guide]] — November 2026 processor-only integration with cardholder KYC and supported Cardholder-to-Card sequence.

- [[raw/stripe-issuing-choose-cards-2026-11-07]] — Dated selector for physical and virtual cards, including simultaneous use and price comparison.

- [[source-stripe-api-issuing-cardholders-create#November 2026 choosing an Issuing cardholder]] — November 2026 Stripe guide — Choose a cardholder type.

## Authorizations and transactions

- [[source-stripe-api-issuing-authorizations-approve]] — November 2026 deprecated authorization approval API and its direct webhook-response replacement route.

- [[source-stripe-api-issuing-authorizations-decline]] — November 2026 deprecated authorization decline API and its direct webhook-response replacement route.

- [[source-stripe-api-issuing-authorizations-object]] — November 2026 object reference for approval, lifecycle status and webhook-only pending-request wording.

Authorization approval and capture are separate: a pending authorization can already be approved and awaiting capture, while a closed authorization may have been declined or captured.

- [[source-stripe-api-issuing-transactions]] — November 2026 API family for issued-card funds movement, receipt events and test helpers.

- [[source-stripe-api-issuing-transactions-object]] — November 2026 API object reference for issuer-side amount signs, currency and optional reconciliation links.

- [[raw/stripe-api-issuing-authorizations-retrieve-2026-11-07]] — Retrieve the Issuing Authorization by ID.

- [[raw/stripe-api-issuing-authorizations-update-2026-11-07]] — Update an Issuing Authorization metadata field.

- [[raw/stripe-api-issuing-authorizations-2026-11-07]] — Authorization family endpoint and sandbox test-helper map.

- [[raw/stripe-api-issuing-transactions-list-2026-11-07]] — List Issuing transactions, with the object reference covering signed amounts and linked resources.

- [[source-stripe-api-issuing-authorizations-list]] — List Issuing authorizations and check the documented filters and pagination.

- [[source-stripe-api-issuing-transactions-object#June 2024 Issuing Transaction purchase details|June 2024 Issuing Transaction purchase details]] — Dated Issuing Transaction fuel quantity field rename and test helper scope.

- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing network fallback authorizations|December 2024 Acacia Issuing network fallback authorizations]] — 2024-12-18.acacia changelog for network fallback decisions, reason codes and associated webhooks.
- [[source-stripe-api-issuing-authorizations-object#December 2024 Acacia Issuing merchant tax ID|December 2024 Acacia Issuing merchant tax ID]] — 2024-12-18.acacia changelog for merchant tax ID fields and the Authorization population scope.

- [[source-stripe-api-issuing-authorizations-object#September 2025 Clover Issuing authorization risk levels|September 2025 Clover Issuing authorization risk levels]] — The September 30, 2025 Clover release maps legacy `high` to different readback values for merchant-dispute risk and card-testing risk.

- [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|May 2026 preview Issuing Settlement Mastercard network]] — May 2026 preview Issuing Settlement Mastercard readback, externally funded program scope and enum parser compatibility.

- [[source-stripe-data-query-issuing-data#November 2026 Stripe Issuing data queries]] — November 2026 Sigma and Data Pipeline table joins, Connect prefixes, absent analytical fields and SQL fixture limits.

- [[source-stripe-issuing-agents]] — November 2026 Issuing for agents guide for card-backed credentials, configured authorization, and transaction monitoring.
- [[source-stripe-issuing-agents-programmatic-checkout]] — November 2026 private-preview Issuing card programmatic checkout guide for the two control layers and existing authorization flow.
- [[source-stripe-issuing-bridge-stablecoin-cards-contract-security]] — November 2026 stablecoin card contract architecture for the documented authorization-time wallet debit.
- [[source-stripe-issuing-bridge-stablecoin-cards-hold-details]] — November 2026 stablecoin-backed authorization hold guide for preview readback, reserves, fee reversals and final FeeEntry reconciliation.
- [[source-stripe-issuing-controls-authorization-rules]] — November 2026 Issuing Dashboard rules, precedence, deployment and sandbox readback, including suppression of the real-time request webhook on a rule decline.
- [[source-stripe-issuing-controls-fraud-challenges]] — November 2026 Issuing fraud challenges, SMS scope, authorization readback, and verified retry behavior.
- [[source-stripe-issuing-controls-issuer-app-authentications]] — November 2026 eligible US issuer-app Authentication workflow, direct cardholder challenge, missed-notification recovery, and subsequent Authorization boundary.
- [[source-stripe-issuing-controls-radar]] — November 2026 Radar for Issuing Dashboard settings, pre-webhook rules, authorization signals and card warning guidance.
- [[source-stripe-api-issuing-authorizations-object#November 2026 deprecated Issuing risk score and fraud classification]] — November 2026 deprecated Issuing risk score and optional Fraud Classification feedback, scoped to the historical beta guide and its Radar replacement.
- [[source-stripe-issuing-controls-real-time-authentications]] — November 2026 eligible Issuing synchronous Authentication callback, decision outcomes and separate webhook failure diagnostics.
- [[source-stripe-issuing-controls-real-time-authorizations]] — November 2026 synchronous authorization response, two-second timeout, amount and balance rules, and distinct public-preview fallback paths.
- [[source-stripe-issuing-controls-real-time-authorizations-quickstart]] — November 2026 synchronous authorization endpoint quickstart and local signed webhook testing.
- [[source-stripe-issuing-controls-spending-controls]] — November 2026 spending-control ordering before the synchronous authorization request and the separate declined creation event.
- [[source-stripe-issuing-credit-available-credit]] — November 2026 connected credit capacity, platform holds, transfer before capture, and funds flow when there is no original authorization.
- [[source-stripe-issuing-credit-obligation-adjustments]] — November 2026 Issuing Credit obligation book adjustments and consolidated ledger readback across card and off-card activity.
- [[source-stripe-issuing-credit-manage-credit-terms]] — November 2026 credit-limit decline scope and the stated 31-day capture window for authorizations made before CreditPolicy deactivation.
- [[source-stripe-issuing-integration-guides-fleet]] — November 2026 Fleet program pump data, pending amount finalization and sandbox capture with nested purchase details.
- [[source-stripe-issuing-manage-fraud]] — November 2026 guide to transaction fraud, liability context and Issuing authorization controls.
- [[source-stripe-issuing-processor-only-integration-guide]] — November 2026 processor-only authorization decisions, cardholder holds, clearing updates and capture relationships.
- [[source-stripe-issuing-processor-only-issuing]] — November 2026 processor-only Issuing with synchronous decisions against an external ledger and an external dispute credit workflow.
- [[source-stripe-issuing-purchases-atm-usage]] — November 2026 US-issued card ATM withdrawal eligibility, authorization signals, deposit and regional restrictions, and operator surcharge treatment.
- [[source-stripe-issuing-purchases-authorizations]] — November 2026 Issuing guide for request handling, lifecycle statuses, increments, partial reversals and declines without an Authorization record.

- [[source-stripe-api-issuing-authorizations-object#November 2026 enriched merchant data]] — November 2026 guide to US merchant matches, location identifiers, event availability and network-data fallback.
- [[source-stripe-issuing-purchases-transactions]] — November 2026 guide to capture and refund exceptions, authorization holds, multi-capture and Financial Account ledger routing.
- [[source-stripe-issuing-settlements]] — November 2026 guide to eligible direct network settlement, transaction reconciliation, settlement events and component totals.
- [[source-stripe-issuing-stablecoin-cards-authorizations]] — November 2026 Stripe and Bridge event ownership, wallet movements by authorization stage and real-time decision limits.
- [[source-stripe-issuing-stablecoin-cards-spending-restrictions]] — November 2026 stablecoin card authorization restrictions, blocked and weekly-limited merchant categories, PIN status and holds.

## Disputes

- [[source-stripe-api-issuing-dispute-submit]] — November 2026 API reference for submission to the network and reason-specific evidence validation.

- [[source-stripe-api-issuing-disputes]] — November 2026 API family for issuer-side disputes and separate submission, closure and funds events.

Issuing Dispute creation produces an unsubmitted dispute. Stripe checks for required evidence when the dispute is submitted to the network.

- [[source-stripe-api-issuing-disputes-object]] — November 2026 API object reference for issuer evidence, statuses and expandable balance transactions.

- [[raw/stripe-api-issuing-disputes-list-2026-11-07]] — List issuer-side disputes. The raw supplies transaction, status and cursor locators.

- [[source-stripe-issuing-consumer-compliance]] — November 2026 consumer program dispute intake, immediate reporting, and provisional-credit distinctions for Credit and Debit or Prepaid.
- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — November 2026 Consumer prepaid debit guide with disputes and platform-branded customer notice templates.
- [[source-stripe-issuing-dispute-settlement-details]] — November 2026 clearing-derived settlement detail, actual signed dispute money movements and separate reconciliation totals.
- [[source-stripe-issuing-manage-fraud]] — November 2026 issuer-side fraud response, dispute recovery scope and monitoring measures.

- [[source-stripe-issuing-purchases-disputes]] — November 2026 issuer-side guide to filing eligibility, network deadlines, one-time submission and dispute outcomes.
- [[source-stripe-issuing-purchases-disputes-dispute-reasons]] — November 2026 Issuing guide to reason selection, required evidence, amount restrictions and card cancellation by filing channel.
- [[source-stripe-issuing-purchases-disputes-fraud-liability]] — November 2026 guide to regional connected-account reimbursement, platform fraud liability debits, and event and report lookup.
- [[source-stripe-issuing-purchases-disputes-how-to-submit]] — November 2026 Dashboard and API guide to dispute drafts, evidence, submission, status, withdrawal and Treasury reversals.
- [[source-stripe-issuing-purchases-disputes-provisional-credits]] — November 2026 guide to eligible UK and EU provisional credits, clawbacks and balance reporting.

## Testing and shipping

- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — November 2026 API reference for test authorization capture and the multi-capture option.
- [[source-stripe-api-issuing-authorizations-test-mode-create]] — November 2026 API reference for simulating an authorization and controlling its test inputs.
- [[source-stripe-api-issuing-cards#Test-mode shipping helpers]] — November 2026 route map for simulated shipping actions.

- [[raw/stripe-api-issuing-cards-test-mode-submit-2026-11-07]] — Submit a test-mode card shipment. Requires `2024-09-30.acacia` or later. The fixture shows separate shipping and Card status.

- [[raw/stripe-api-issuing-authorizations-test-mode-expire-2026-11-07]] — Expire a test-mode Issuing Authorization. See the fixture for the illustrated authorization status.

- [[raw/stripe-api-issuing-authorizations-test-mode-reverse-2026-11-07]] — Reverse a test-mode Issuing Authorization, with an optional minor-unit amount.

- [[raw/stripe-api-issuing-authorizations-respond-to-fraud-challenges-2026-11-07]] — Respond to an Issuing fraud challenge in test mode.

- [[raw/stripe-api-issuing-cards-test-mode-deliver-2026-11-07]] — Deliver a test-mode card shipment.

- [[raw/stripe-api-issuing-cards-test-mode-fail-2026-11-07]] — Simulate failed shipping. The documentation prose and fixture use different status strings.

- [[raw/stripe-api-issuing-cards-test-mode-ship-2026-11-07]] — Ship a test-mode card. Inspect the dated example and response shipping field.

- [[source-stripe-api-issuing-cards#August 2022 physical Issuing Card shipping test helpers|August 2022 physical Issuing Card shipping test helpers]] — Dated physical Card shipping transition and test helper launch.

- [[source-stripe-api-issuing-authorizations-test-mode-create#November 2024 Acacia test-mode authorization amounts|November 2024 Acacia test-mode authorization amounts]] — 2024-11-20.acacia changelog for the test authorization amount and merchant-currency inputs.

- [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|May 2026 preview Issuing Settlement Mastercard network]] — The May 2026 preview note mentions test-mode settlements and its link points to test Authorization Create.

- [[source-stripe-issuing-controls-fraud-challenges]] — November 2026 simulated challenge, response helper, and confirmed retry boundaries in a sandbox.
- [[source-stripe-issuing-credit-test-credit]] — November 2026 Issuing Credit sandbox billing cadence, obligation retention, deactivation and simulated platform repayment.
- [[source-stripe-issuing-integration-guides-b2b-payments]] — November 2026 US B2B walkthrough for the approved sandbox authorization and test capture sequence.
- [[source-stripe-issuing-processor-only-integration-guide]] — November 2026 processor-only physical shipment tracking and delivered-card activation workflow.

- [[source-stripe-issuing-stablecoin-cards-testing]] — November 2026 guide to linked Stripe and Bridge sandboxes, test-wallet approvals and testnet reconciliation.

- [[raw/stripe-issuing-testing-2026-11-07]] — November 2026 raw reference — Test your Issuing integration.

## Funding

- [[source-stripe-api-issuing-funding-instructions]] — November 2026 API family for reusable bank-transfer instructions and the test-mode top-up route.

- [[source-stripe-issuing-adding-funds-to-your-card-program]] — November 2026 card-program funding guide for regional top-up defaults and preview Connect and Stripe balance transfers.
- [[source-stripe-issuing-bridge-stablecoin-cards]] — November 2026 Bridge-backed Card funding guide for wallet types, authorization-time funding, and test-network scope.
- [[source-stripe-issuing-bridge-stablecoin-cards-contract-security]] — November 2026 Stripe description of non-custodial wallet approval isolation and the fixed funding destination.
- [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets]] — November 2026 Bridge non-custodial wallet approval guide for allowance requirements, chain-specific approval targets and sandbox readback.
- [[source-stripe-issuing-connect]] — November 2026 Accounts v1 Connect guide for connected-account Issuing balances and separate stablecoin-backed funding.
- [[source-stripe-issuing-connect-funding]] — November 2026 Connect guide for regional bank funding, sandbox simulation, connected-account balance transfer and Issuing payout.
- [[source-stripe-issuing-consumer-issuing-data-schema]] — November 2026 Consumer Credit analytics schema covering FundingObligations owed to Stripe, grace-period timing, and separate consumer statements and repayments.
- [[source-stripe-issuing-consumer-issuing-spv-onboarding]] — November 2026 Consumer Credit SPV setup, anti-debit controls, optional approvals, and repayment destination override to the SPV payments balance.
- [[source-stripe-issuing-consumer-issuing-webhooks]] — November 2026 Consumer Credit webhook scope for platform FundingObligations, finalized amounts, and consumer repayment events.
- [[source-stripe-issuing-credit]] — November 2026 private-preview Issuing Credit guide for platform funding of connected-account spend, CreditPolicy, FundingObligation, and charge-card repayment scope.
- [[source-stripe-issuing-credit-connect-credit-setup]] — November 2026 beta connected-account credit setup, capability and policy activation, platform funds fallback and FundingObligation tracking.
- [[source-stripe-issuing-credit-manage-account-obligations]] — November 2026 connected-account credit obligation lifecycle, cleared-spend boundary, repayment accounting, and funding-source refund treatment.
- [[source-stripe-issuing-credit-available-credit]] — November 2026 preview Credit Ledger credit_available, Issuing balances, and funding-source-dependent refund and dispute credit routing.
- [[source-stripe-issuing-credit-manage-credit-terms]] — November 2026 connected-account credit limit and period changes, policy deactivation, and funding_credit capability revocation.
- [[source-stripe-issuing-customize-your-program]] — November 2026 US program matrix for prefunded, credit, and private-preview stablecoin-backed cards.
- [[source-stripe-issuing-for-your-business]] — November 2026 own-business Financial Account funding sources and the separately dated Financial Address credential example.
- [[source-stripe-issuing-funding-balance]] — November 2026 fiat Issuing balance funding, regional push details, internal transfer and US pull timing, payout and alerts.
- [[source-stripe-issuing-funding-post-fund]] — November 2026 program postfunding, daily obligations, collateral prerequisite, mandatory reserve replenishment and related declines.
- [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves]] — November 2026 program post-funding with dynamic collateral, reserve-derived exposure, daily obligations and decline evidence.
- [[source-stripe-issuing-how-issuing-works]] — November 2026 connected-account Issuing balance, Bridge wallet and US Treasury for platforms funding architectures.
- [[source-stripe-issuing-processor-only-issuing]] — November 2026 processor-only Issuing with external cardholder balances, operator-funded issuer settlement and clearing-led calculation.
- [[source-stripe-issuing-program-management]] — November 2026 underwriting, capital, funding and ledger responsibilities across both Issuing models.

- [[source-stripe-issuing-stablecoin-cards]] — November 2026 overview of stablecoin card funding paths, preview eligibility and market approval.
- [[source-stripe-issuing-stablecoin-cards-for-financial-accounts]] — November 2026 private-preview guide to connected stablecoin financial accounts, v1 card issuance and v2 money movement.
- [[source-stripe-issuing-stablecoin-cards-funding-strategies]] — November 2026 comparison of custody, funding selectors, refund destinations and wallet-sharing rules for stablecoin-backed cards.
- [[source-stripe-issuing-bridge-stablecoin-cards#November 2026 stablecoin card roles and purchase lifecycle]] — November 2026 roles, object mapping, wallet enablement and authorization-to-capture funding.

## Physical cards and personalization

- [[source-stripe-api-issuing-personalization-designs]] — November 2026 API family for design and bundle relationships, review events and separate test helpers.

- [[source-stripe-api-issuing-personalization-designs-object]] — November 2026 API object reference for artwork, design review and fulfillment states.

A personalization design in `review` can be used to create cards. Those cards fulfill only after the design becomes active.

- [[source-stripe-api-issuing-physical-bundles-object]] — November 2026 API object reference for bundle features, inventory responsibility and fulfillment states.

- [[raw/stripe-api-issuing-personalization-designs-list-2026-11-07]] — List Issuing Personalization Designs.

- [[raw/stripe-api-issuing-physical-bundles-list-2026-11-07]] — List Physical Bundles. Check the dated endpoint and the conflicting return description.

- [[raw/stripe-api-issuing-personalization-designs-reject-testmode-2026-11-07]] — Reject a test-mode design. The required `rejection_reasons` input is documented at raw lines 49–55.

- [[raw/stripe-issuing-cards-physical-create-design-2026-11-07]] — Physical card creation design guide with Dashboard and API variant routes.

- [[raw/stripe-issuing-cards-physical-issue-cards-2026-11-07]] — Dated physical-card creation route selector.

- [[source-stripe-api-issuing-cards-object#September 2025 Clover Issuing Card second line|September 2025 Clover Issuing Card second line]] — The September 30, 2025 Clover note adds the Card’s second printed line beneath the holder name, subject to the Physical Bundle’s capabilities.

- [[source-stripe-issuing-cards-artwork-templates]] — November 2026 Illustrator template guide for card and carrier geometry, typography and print file inputs.
- [[source-stripe-issuing-cards-choose-bundle]] — November 2026 guide for standard and custom bundle choices, bulk-shipping limits, and manufacturing versus personalization.
- [[source-stripe-issuing-cards-physical]] — November 2026 physical-card launch guide for standard pricing, custom minimums, typical production timing and support scope.
- [[source-stripe-issuing-cards-physical-address-validation]] — November 2026 shipping-address validation guide for normalization, deliverability modes and sandbox testing.
- [[source-stripe-issuing-cards-physical-card-bundle-selections]] — November 2026 custom bundle design form for material, carrier/envelope compatibility, treatments and activation labels.
- [[source-stripe-issuing-cards-physical-order-custom-bundle]] — November 2026 custom bundle order guide for intake, proof and pricing approval, manufacture/testing, and Dashboard handoff.
- [[source-stripe-issuing-cards-physical-ship-cards]] — November 2026 physical card shipping guide for billing, printer submission cutoff, individual/bulk packaging, and tracking.

## Wallet tokens

- [[source-stripe-api-issuing-tokens]] — November 2026 API family for issuer-managed digital-wallet tokens, read and update routes, and event triggers.
- [[source-stripe-api-issuing-tokens-object]] — November 2026 API object reference for wallet token status and time-limited network data.

- [[raw/stripe-api-issuing-tokens-list-2026-11-07]] — List Issuing wallet tokens by card with date, status and cursors.

- [[source-stripe-issuing-controls-token-management]] — November 2026 wallet and merchant network token provisioning, actor-dependent lifecycle, replacement order, and scoped network-data expansion.

- [[raw/stripe-issuing-cards-digital-wallets-2026-11-07]] — Dated Issuing digital wallet guide selector.

