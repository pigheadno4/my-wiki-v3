---
title: "Stripe Issuing — Platform fraud liability debits"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/disputes/fraud-liability"
raw_files:
  - "stripe-issuing-purchases-disputes-fraud-liability-2026-11-07.md"
tags: [stripe, issuing, disputes, fraud, connect, reconciliation]
---

## Availability and workflow

The November 7, 2026 [[stripe|Stripe]] guide describes fraud liability debits for supported [[stripe-issuing#Disputes|Issuing]] platform and connected-account arrangements in applicable regions. It directs platforms to confirm eligibility with Stripe. In this workflow Stripe can credit a connected account and debit the platform for that reimbursement. The diagram separates network adjudication from Stripe’s investigation when a case cannot be submitted to the network. It illustrates an unsubmitted expiry label of 110 days and up-to-30-day network-stage arrows. Use the reason-specific filing rules and the separate regional reimbursement descriptions for those clocks. [November guide, lines 7–37](../../raw/stripe-issuing-purchases-disputes-fraud-liability-2026-11-07.md#L7-L37)

## US business-purpose credit cards

Stripe’s guide identifies a connected account that issued fewer than 10 cards in a business-purpose credit card program as qualifying under the described Regulation Z rule. For a disputed, qualifying fraud claim, Stripe or the network conducts a reasonable investigation. The merchant can fund reimbursement after the network process. If the network rules against the connected account or dispute rights were unavailable, Stripe determines whether the claim is valid. When Stripe finds fraud in that branch, it credits the connected account’s Issuing balance and debits the platform’s Issuing balance for the reimbursement it makes. [November guide, lines 39–52](../../raw/stripe-issuing-purchases-disputes-fraud-liability-2026-11-07.md#L39-L52)

## EU and UK platforms

The guide describes reimbursement for unauthorized or incorrectly executed transactions by the end of the next business day after the connected account notifies Stripe. Submitting a dispute provides that notice. When no network dispute rights exist, the guide separately says Stripe reimburses a valid fraud claim within one business day, and says Stripe investigates non-disputable unauthorized transactions within one business day of dispute submission. Stripe directly reimburses when it concludes the transaction was unauthorized. The guide separately describes a platform Issuing balance debit for any unauthorized-transaction reimbursements Stripe makes to that platform’s connected accounts. [November guide, lines 54–62](../../raw/stripe-issuing-purchases-disputes-fraud-liability-2026-11-07.md#L54-L62)

## Events and reporting

| Lookup | What the guide identifies |
| --- | --- |
| Real-time event | `issuing_fraud_liability_debit.created` |
| Historical Balance Transaction | `type=issuing_dispute_fraud_liability_debit` |
| Historical Fraud Liability Debit API | List debits over a period and retrieve the dispute relationship |
| Balance report | `reporting_category=issuing_dispute_fraud_liability_debit` |

The Balance report sentence calls its results “credits” within a debit guide. The capture gives the filter but does not resolve the label or show a report row with its sign. See [[source-stripe-api-balance-transactions-object#Accounting and source objects|Balance Transaction type and accounting category]] and the separate [[source-stripe-api-balance-transactions-object#September 2026 Endive Issuing dispute provisional credit transaction types|provisional-credit ledger entries]]. [[source-stripe-issuing-manage-fraud#Loss liability by transaction context|Issuing fraud management]] covers related transaction-level liability. [November guide, lines 64–72](../../raw/stripe-issuing-purchases-disputes-fraud-liability-2026-11-07.md#L64-L72)

## Raw Sources

- [[raw/stripe-issuing-purchases-disputes-fraud-liability-2026-11-07|November 7, 2026 Issuing fraud liability guide]]
