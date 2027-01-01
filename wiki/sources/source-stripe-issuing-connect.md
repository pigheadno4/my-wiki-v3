---
title: "Stripe Issuing Connect setup with Accounts v1"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect"
raw_files:
  - "stripe-issuing-connect-2026-11-07.md"
tags: [stripe, issuing, connect, accounts-v1, onboarding]
---

## Overview

The November 2026 [[stripe|Stripe]] Connect guide describes a platform making Accounts v1 calls on behalf of connected businesses. The baseline Issuing setup requests `card_issuing` and `transfers`, uses no Stripe-hosted Dashboard, and puts requirements collection and losses on the platform. Each business entity needs its own connected account. Existing accounts with the supported configuration can request Issuing through the Dashboard or API. In the baseline setup, the guide directs platforms to create a new account when the existing configuration is unsupported. A separate note says to request access for the new non-Custom path through Stripe Support. Requesting a capability does not activate it before requirements are met. See [[stripe-issuing#Overview|Issuing]] and [[source-stripe-api-accounts-create#Controller, capabilities, and field update restrictions|Accounts v1 controllers]] (raw lines 9–55).

## Onboarding and requirements

Use hosted, embedded or API onboarding. The hosted Account Link belongs within the authenticated platform application; the guide directs platforms against directly emailing or texting the URL. API onboarding uses Account and Person updates, shows required legal agreements, and records Issuing acceptance in `settings.card_issuing.tos_acceptance` with date and IP. Check capability-level requirements. The instruction to ignore a past-due `external_account` applies only if the platform does not intend to allow a connected account to pay out its Issuing balance to an external account. Companies and nonprofits need an executive/director representative. Owners above 25% must be declared; if none qualify, attest using `company.owners_provided`. See [[source-stripe-api-account-links-create#November 2026 legacy Custom hosted onboarding|legacy Custom hosted onboarding]] and [[source-stripe-api-capabilities-object#Status and example|Capability status and requirements]] (raw lines 95–234).

## Capability changes and inactive accounts

- New requirements appear on the Account and can make an active capability inactive if they remain unmet at the deadline. Stripe may request verification documents (raw lines 236–244).
- For a complete application, all required information has been submitted and Issuing terms accepted. If unverified and inactive 29 days after completion, the platform must email the account. Stripe separately generates an account notice and clears the terms acceptance hash after 29 days in live mode or one hour in sandbox, making acceptance currently due. A new application can use updated information and new acceptance. The heading references the initial application, while the timing prose starts from completion (raw lines 246–259).
- A terms violation sets the Issuing capability inactive, deactivates its cards and triggers account notification. Separately, this guide describes inactivity as no completed card transactions for 395 days. With additional capabilities, it also requires no payments or Treasury for platforms transactions in that interval and a Financial Account balance of USD 9.99 or less. The resulting Issuing capability is `inactive` with `disabled_reason=rejected.inactivity` (raw lines 261–269).

## Cardholders, funding and Dashboard

A connected account can hold multiple Cardholders. Stablecoin-backed consumer programs use Bridge-managed creation and verification in this guide. A fiat Card draws from the separate funded connected-account Issuing balance, while stablecoin-backed cards draw from a stablecoin balance. See [[stripe-issuing#Funding|Issuing funding]], [[source-stripe-issuing-connect-funding|Connect funding]] and [[source-stripe-issuing-bridge-stablecoin-cards|Bridge-backed cards]] (raw lines 271–285).

In the baseline configuration the platform views the Dashboard on behalf of the connected account. A restricted Dashboard flag can reflect past-due requirements on another capability. Check whether `card_issuing` is active. Spending controls are set on Cards or Cardholders within the connected account (raw lines 300–319).

## Raw Sources

- [[raw/stripe-issuing-connect-2026-11-07|November 7, 2026 capture]]
