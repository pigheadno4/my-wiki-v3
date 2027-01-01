---
title: "Stripe Connect Accounts"
type: concept
category: technology
tags: [stripe, stripe-connect-accounts]
---

## Overview

Stripe Connect lets platforms and marketplaces onboard connected accounts and arrange for sellers to collect payments directly or receive funds from payments collected by the platform. See [[source-stripe-connect-interactive-platform-guide#December 29, 2026 · Build your Connect integration|Build your Connect integration]].

Stripe Connect platforms can retrieve an Accounts v1 `account` object to inspect a connected account’s requested capabilities, charge and payout readiness, and current and upcoming verification requirements. See [[source-stripe-api-accounts-object#December 29, 2026 · The Account object|The Account object]].

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation#December 29, 2026 · Adds support for proof of registration when creating v1 Accounts|Adds support for proof of registration when creating v1 Accounts]] — Stripe `2026-12-16.endive` release note for Connect platforms submitting proof of registration at v1 `Account` creation and supplying a signer by subsequent update.

- [[source-stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests#December 29, 2026 · Adds an error code for account creation requests blocked due to inactivity|Adds an error code for account creation requests blocked due to inactivity]] — Stripe `2026-11-18.endive` release note for Connect platforms identifying and resolving inactivity blocks on `POST /v1/accounts`.
- [[source-stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability#December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v1|Create Express accounts with Stripe pricing and negative balance liability in Accounts v1]] — Stripe Connect `2026-11-18.endive` release note for platforms creating Accounts v1 Express connected accounts with either pricing model and Stripe liability for unrecoverable connected-account balances.

- [[source-stripe-connect-charges#December 29, 2026 · Migrate to a supported Connect configuration|Migrate to a supported Connect configuration]] — Stripe Connect migration guide for platforms choosing between direct charges and new connected accounts, including enabled refund and dispute controls for destination charges with `on_behalf_of`.
- [[source-stripe-connect-dashboard-filters#December 29, 2026 · Connected account filters|Connected account filters]] — Stripe Connect Dashboard guide to finding onboarded accounts with requirements due, restricted or soon-to-be-restricted accounts with a balance, and accounts excluded from volume filters.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Fee behavior on connected accounts|Fee behavior on connected accounts]] — Stripe Connect guide to selecting direct-charge fee payers at Accounts v1 and v2 creation and handling application fee refunds on disputed charges.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Create and prefill the connected account|Create and prefill the connected account]] — Stripe Connect marketplace guide to creating and prefilling Accounts v2 connected accounts, including the required contact email for Recipient creation.
- [[source-stripe-api-accounts-create#December 29, 2026 · Migrate your Connect integration to use controller properties instead of account types|Migrate your Connect integration to use controller properties instead of account types]] — Stripe Connect Accounts v1 migration guide for platforms creating connected accounts with controller properties, including the incompatibility of `controller.losses.payments=application` with `controller.fees.payer=account`.
- [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Create connected accounts with Managed Risk|Create connected accounts with Managed Risk]] — Stripe Connect Accounts v2 guide for platforms creating connected accounts with Managed Risk, choosing loss responsibility and retrying creation after a liability error.
- [[source-stripe-connect-api-onboarding#December 29, 2026 · Service agreement types|Service agreement types]] — Stripe Connect guide for platforms choosing a `recipient` service agreement through Accounts v1 and checking the Accounts v2 limitation.
- [[source-stripe-connect-upcoming-requirements-updates#December 29, 2026 · Upcoming requirements updates|Upcoming requirements updates]] — Stripe Connect verification updates for platforms using Accounts v1, including CRS eligibility, hosted certification and the planned Accounts v2 preview flow.

- [[source-stripe-connect-account-dashboards#December 29, 2026 · Configure account Dashboards|Configure account Dashboards]] — Stripe Connect guide to choosing full, Express or no Dashboard access, including the platform’s duty to provide needed features without Dashboard access and Stripe’s recommendations for indirect charges.
- [[source-stripe-connect-integration-fundamentals#December 29, 2026 · Connect integration fundamentals|Connect integration fundamentals]] — Stripe Connect platform guide to overriding the default platform context for connected-account API requests and choosing event scopes for direct charges and Accounts v2 events.
- [[source-stripe-connect-manage-platform#December 29, 2026 · Manage your Connect platform|Manage your Connect platform]] — Stripe Connect Dashboard guide to choosing earnings reports regardless of who pays Stripe fees or margin reports for activity where the platform sets pricing and pays the fees.

- [[source-stripe-api-accounts#December 29, 2026 · Accounts|Accounts]] — Stripe Accounts v1 API overview for Connect platforms retrieving a connected account to check current requirements and onboarding field visibility.

- [[source-stripe-connect-custom-accounts#December 29, 2026 · Using Custom connected accounts|Using Custom connected accounts]] — Legacy Stripe Connect Custom accounts guide for checking regional eligibility, choosing `country`, requesting capabilities and collecting verification information before payouts.
- [[source-stripe-connect-dashboard-change-connected-account-owner#December 29, 2026 · Change the owner of a connected account|Change the owner of a connected account]] — Stripe Connect Dashboard guide to determining who can transfer connected account ownership based on Dashboard access, owner availability and Express loss liability.
- [[source-stripe-connect-dashboard-managing-individual-accounts#December 29, 2026 · Manage individual accounts|Manage individual accounts]] — Use Stripe’s Connect Dashboard guide to review an individual connected account’s required actions and check regional eligibility before pulling funds through Account Debits.
- [[source-stripe-connect-interactive-platform-guide#December 29, 2026 · Build your Connect integration|Build your Connect integration]] — Use Stripe’s interactive Connect guide to choose a funds flow by business model and check the distinct regional exceptions for destination charges and separate transfers.
- [[source-stripe-connect-risk-management#December 29, 2026 · Risk and liability management with Connect|Risk and liability management with Connect]] — Stripe Connect risk guide for assigning connected-account losses by charge type and checking automatic debiting before expecting external collection.
- [[source-stripe-connect-saas-platforms-and-marketplaces#December 29, 2026 · Introduction to SaaS platforms and marketplaces with Connect|Introduction to SaaS platforms and marketplaces with Connect]] — Use Stripe’s Connect SaaS and marketplace guide to compare payment flows and loss responsibility and check merchant-of-record configuration separately from charge type.
- [[source-stripe-connect-setting-mcc#December 29, 2026 · Set merchant category codes|Set merchant category codes]] — Stripe Connect guide to setting an MCC on an account the platform controls and identifying restricted codes that require contacting Stripe.

- [[source-stripe-api-accounts-object#December 29, 2026 · The Account object|The Account object]] — Accounts v1 Account object reference for checking when Connect platforms receive `requirements` and `future_requirements` and when own-account retrieval omits them.
