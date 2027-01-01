---
title: "Stripe Issuing — Embedded Finance integration guide"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/integration-guides/embedded-finance"
raw_files:
  - "stripe-issuing-integration-guides-embedded-finance-2026-11-07.md"
tags: [stripe, issuing, treasury, connect, sandbox]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] walkthrough combines US Connect, [[stripe-issuing#Cardholders and cards|Issuing]] and legacy Treasury for platforms v1. Issuing creates business customer cards and Treasury holds the balance that funds spend. The guide starts with a Stripe account, Dashboard sandbox activation for Issuing and Treasury, and Connect branding settings with an icon (raw lines 7–23).

## Connected account setup and verification

The program uses connected accounts without a Stripe-hosted Dashboard and with platform responsibility for requirements and payment losses. The guide directs platforms to recreate accounts outside that configuration. Its US Create request sets Dashboard type to `none`, uses the application for fee payment, payment losses and requirements collection, and requests `transfers`, `card_issuing`, `treasury` and `us_bank_account_ach_payments`. The separate existing-account request illustrates adding capability requests to a matching account. Use the connected account ID in `Stripe-Account` for the scoped requests described in the guide (raw lines 25–91).

The hosted onboarding option uses an Account Link and directs platforms to deliver it in their authenticated application. The [[raw/stripe-connect-supported-embedded-components-account-onboarding-2026-11-07|embedded onboarding component]] reads account requirements inside a platform application. The API option uses Accounts and Persons, displays the requisite Issuing agreements and records acceptance through the Card Issuing terms acceptance hash. The walkthrough continues after verification and activation of relevant capabilities (raw lines 93–191).

## Financial Account features and funds

A connected account’s legacy v1 Financial Account and its Payments balance are separate. The walkthrough scopes the USD Financial Account Create to that connected account after `treasury` is active and requests selected Features. The response lists `active_features`, `pending_features` and `restricted_features`. Card issuing can activate immediately. The guide describes ABA financial addresses as potentially pending for up to 30 minutes and names `treasury.financial_account.features_status_updated` for confirmation. See [[stripe-treasury-financial-accounts#Feature activation and restrictions|Financial Account feature activation]]. The Financial Account example shows `livemode: true` inside the sandbox-oriented guide (raw lines 193–241).

The bank-link example uses a scoped SetupIntent with `attach_to_self=true`, inbound and outbound directions, and a US bank account owned by the connected account. It requires verification by microdeposits or Financial Connections before use. The [[raw/stripe-connect-supported-embedded-components-financial-account-2026-11-07|Financial Account component]] enables a connected account to initiate a transfer in the UI. The separate [[source-stripe-api-treasury-inbound-transfers-create#Create and initially process an InboundTransfer|InboundTransfer API example]] uses a `Stripe-Account` that owns both the Financial Account and the payment method. Its receipt URL accompanies a non-live response in `processing`. The walkthrough later describes funds as available, but the response shows an initial state (raw lines 243–375).

## Embedded and API card creation

The [[source-stripe-connect-supported-embedded-components-issuing-cards-list#November 2026 Connect embedded Issuing cards list|embedded Issuing cards list]] uses an Account Session scoped to the connected account. The example enables card, cardholder, spend dispute and spend control management. The capture distinguishes the preview demo from production, including a Custom-account authentication example. Refer to the component source for account-wide access and authentication controls (raw lines 377–420).

The API example creates an active individual Cardholder with the connected-account header and documents `issuing_cardholder.created`. The prose describes attaching the Card to the Cardholder and the Financial Account. The USD virtual Card request shows the Cardholder ID but omits both the explicit Financial Account link and the connected-account header. It documents `issuing_card.created` and shows an `inactive` Card before the separate activation example. Virtual Cards can be activated at creation, while physical Cards require separate activation. The guide describes physical shipping in live mode (raw lines 422–506).

## Test authorization, pending hold, and capture

The walkthrough uses the connected account’s Issuing Dashboard or [[source-stripe-api-issuing-authorizations-test-mode-create#Amount and test inputs|test authorization Create]]. The approved fixture shows `pending` and an empty `transactions` array. Financial Account readback shows USD 190 cash available and USD 10 in `outbound_pending` (raw lines 508–565).

The guide then uses [[source-stripe-api-issuing-authorizations-test-mode-capture#Capture amount and multiple captures|test capture]] for that Authorization. It describes creation of an Issuing Transaction, closure of the Authorization and a [[source-stripe-api-treasury-received-debits#Debits initiated outside the FinancialAccount|ReceivedDebit]] webhook. The following Financial Account fixture shows USD 190 cash and USD 0 `outbound_pending`. This sequence presents the sandbox workflow and illustrative readbacks (raw lines 567–589).

## Raw Sources

- [[raw/stripe-issuing-integration-guides-embedded-finance-2026-11-07|November 7, 2026 capture]]
