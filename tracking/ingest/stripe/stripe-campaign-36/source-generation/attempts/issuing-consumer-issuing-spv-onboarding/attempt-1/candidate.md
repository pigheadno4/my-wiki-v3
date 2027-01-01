---
title: "Stripe Issuing — Consumer Credit Issuing Special Purpose Vehicle setup"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/spv-onboarding"
raw_files:
  - "stripe-issuing-consumer-issuing-spv-onboarding-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, spv, repayments, connect]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes a one-time setup for platforms that use a Special Purpose Vehicle (SPV) connected account to receive consumer repayments separately from the platform balance. The account is configured to prevent platform debits back to the platform. See [[stripe-issuing#Funding]] for Issuing funds movement and [[stripe-connect-transfers#Transfers]] for separate Connect transfer operations (SPV raw lines 5–11).

## Platform, owner, and Stripe setup

1. In Connect payout settings, require at least one bank account, disallow debit cards, and enable external account information collection for accounts where the platform collects requirements. Create a Company connected account with Stripe Dashboard access and Card payments and Transfers capabilities (raw lines 13–27).
2. Share the hosted onboarding link with the lender or SPV owner. The SPV guide leaves the delivery channel unspecified. The separate [[source-stripe-connect-hosted-onboarding#Secure redirects and status|generic hosted onboarding guide]] directs the platform to provide temporary Account Links in its application to the authenticated account holder (SPV raw lines 28–35 and hosted onboarding guide).
3. The lender or owner completes Dashboard actions labeled `Past due` and configures the SPV payout bank if it was omitted during hosted onboarding. Send the account ID to Stripe ProServ for confirmation of the anti-debit configuration (SPV raw lines 30–39).
4. The SPV introduction says changing the payout bank requires two-party approval after configuration. The owner steps also say the bank can’t be changed after notifying Stripe, and the approvals section separately describes optional enablement through ProServ and Dashboard approval rules. The capture leaves the post-notification bank-change path unresolved (raw lines 9, 35–43).

## Billing and repayment destination

- Request Bill Another Account enablement through the Stripe representative. The guide’s template covers Issuing interchange fees billed to the SPV on the platform’s behalf and identifies a US-based SPV in its example (raw lines 45–65).
- By default, both Credit Repayments and Credit Repayment Schedules send funds to the **platform’s Issuing balance**. To use the **SPV connected account’s payments balance**, supply explicit destination parameters when creating every repayment and repayment schedule. The capture points to the separate [[source-stripe-issuing-consumer-issuing-integrate#Repayments and disputes|repayments guide]] for API details. The captured integration examples omit the SPV destination fields (SPV raw lines 67–69 and integration raw lines 722–770).

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-spv-onboarding-2026-11-07|November 7, 2026 capture]]
