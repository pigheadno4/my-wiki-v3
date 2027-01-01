---
title: "Stripe Issuing — Integrate Consumer Credit Issuing"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/integrate"
raw_files:
  - "stripe-issuing-consumer-issuing-integrate-2026-12-29.md"
  - "stripe-issuing-consumer-issuing-integrate-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, credit-policy, repayments]
---

## December 29, 2026 · Integrate Consumer Credit Issuing

Stripe’s Consumer Credit Issuing guide shows platforms how to onboard consumers, issue cards and collect ACH repayments for a bank-sponsored credit program. The December guide identifies `remaining_minimum_payment` as a repayment schedule option and locates the statement PDF’s `File` ID in its `statement_pdf` URL.

- For Stripe-collected repayments, obtain ACH authorization directly or through Financial Connections, link the platform Customer to the connected account and confirm the SetupIntent. The one-off and schedule examples pass the connected account in `account`. Only `issuing.credit_repayment.succeeded` indicates settlement (lines 427–475, 722–770).
- To generate an unauthenticated statement download link, create a file link with the `file_...` ID from the statement’s `statement_pdf` URL (lines 644–662).

> [!warning] Contradiction
> The integration guide still directs platforms to use Create Dispute for network submission (line 774). The earlier wiki chapter reports that the separate Create Dispute reference returns `unsubmitted` and describes a separate Submit operation. This capture leaves that discrepancy unresolved.

On November 7, 2026, the guide directed readers to the statement object’s `file` ID and listed `remaining_minimum_balance`. On December 29, 2026, it specifies the `File` ID in the `statement_pdf` URL and lists `remaining_minimum_payment` instead (both captures, lines 662 and 768). Both repayment examples move the connected account from the `Stripe-Account` header to the `account` body parameter (both captures, lines 731 and 757). Dated preview examples move from `2026-10-28.preview` to `2026-12-16.preview`, and the hosted underwriting test moves from `2025-01-27.acacia` to `2026-12-16.preview`. Statement tests retain `2025-03-31.basil` (both captures, lines 38, 250, 290, 669–685, 697 and 747). The examples establish no mandatory migration.

Evidence — [[raw/stripe-issuing-consumer-issuing-integrate-2026-12-29|Integrate Consumer Credit Issuing, December 29]] · December 29, 2026, lines 427–475, 642–688 and 722–770.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] integration guide describes the bank-sponsored Consumer Credit Issuing flow. It covers Connect setup, consumer verification and underwriting, credit policy, cards, funding, statements and repayments. See [[stripe-issuing#Overview]] and the separate [[source-stripe-issuing-consumer-issuing|US private-preview product overview]] (integration raw lines 5–31).

## Platform setup and consumer onboarding

1. Set up a Connect Platform sandbox using Accounts v1 and share sandbox and live account IDs with the Stripe representative. Retrieve the platform Issuing program ID, upload the platform terms file, and set that file on the program. The dated program examples use `2026-10-28.preview` with `issuing_program_beta=v2` (raw lines 11–94).
2. Create a US Custom connected account for the consumer and use the platform program to create a default child program. Submit KYC on the connected account. If programmatic identity verification cannot be completed, Stripe returns a government-ID upload requirement. The monthly housing payment field is required only if the consumer rents their home. See the separate [[source-stripe-issuing-consumer-issuing-onboarding|consumer onboarding guide]] (raw lines 97–165).
3. For bring-your-own underwriting, create an application underwriting record and report the decision. The guide requires Adverse Action Notices for negative decisions and links the no-code notice route. For hosted underwriting, submit the application with the underwriting policy. Check for both `application.state: pre_approval` and a non-null `decision.credit_limit_approved` in response to the documented `issuing.credit_underwriting_record.updated` webhook before collecting terms acceptance (raw lines 167–217).
4. Present the approved limit, APR, and final terms, and record acceptance on the account. In hosted underwriting, the hard credit pull follows acceptance and Stripe sends the same named event to confirm the result. Activate the credit policy with the approved limit and billing cycle. The guide gives separate hosted test cases for frozen files and fraud alerts, including a distinct `2025-01-27.acacia` example header (raw lines 219–322).

## Credit policy, repayment setup, and card issuance

- For suspected fraud pending investigation, create a supporting proactive underwriting record and suspend the policy with the corresponding platform-controlled reason. Lifting suspension requires removing the last platform-controlled suspension reason with no other platform- or Stripe-controlled reasons remaining. Create a supporting lift record first. The reactivation example omits the record ID. Permanent closure for suspected fraud or a terms violation also requires a supporting record. For closure due to suspected fraud, the guide gives `suspected_fraud` as both the `credit_line_closed` decision reason and the policy status reason. For closure due to a terms violation, it gives `terms_of_use_violation` as the decision reason and `tos_violation` as the policy status reason (raw lines 324–425).
- If Stripe collects repayments, the guide describes collecting ACH debit authorization or using Financial Connections. It links the platform Customer and connected account through metadata and uses a confirmed SetupIntent to prepare the saved payment method (raw lines 427–475).
- The page routes card design, issuance, activation, and replacement to their own guides. In this Consumer Credit Issuing flow, the guide says Stripe applies a **USD 500 daily spend limit** when no spend limits are configured at card creation (raw lines 477–491).

## Funding and consumer records

- The consumer credit ledger tracks what the consumer owes the platform. The consumer’s related Issuing Balance is described as USD 0 in steady state. A separate platform obligation records what the platform owes Stripe and its Issuing Balance receives post-funding. Stripe draws from the platform reserve only for overdue platform obligations. A draw affects credit limits and might affect authorizations (raw lines 493–501).
- The guide names `issuing_authorization.created` for its processed-authorization notification and `issuing_transaction.created` for a capture. It names `issuing_funding_obligation.updated` for its settlement flow. `unpaid` indicates a finalized amount ready for repayment, and `unpaid` and `past_due` need payment. Use the linked [[source-stripe-api-issuing-funding-instructions-create|Funding Instructions reference]] for bank transfer instructions (raw lines 503–562).
- For rewards, retrieve the consumer’s pending funding obligation and record a credit ledger adjustment. The guide also describes debit corrections, balance and payment-status display, and optional credit statement filtering on ledger entries. Negative finance-charge amounts indicate credits or adjustments (raw lines 564–640, 690–720).
- The guide names `issuing_credit_statement.finalized` at statement generation and describes separate finalized and current statement retrieval. In the sandbox, backdated transactions must be created before any statement is finalized for that credit line. Re-enable statement generation afterward. The dated testing examples use `2025-03-31.basil` and name `issuing_credit_statement.created` and `issuing_credit_statement.finalized` for each backdated period (raw lines 642–688).

## Repayments and disputes

- The guide documents one-off and scheduled ACH repayments. It names `issuing.credit_repayment.processing` at ACH initiation, `issuing.credit_repayment.succeeded` at settlement, and `issuing.credit_repayment.failed` on failure. For failure readback, use the repayment object’s `payment_record` ID with Payment Records. Scheduled repayments use the same events, identify the next scheduled date in `next_repayment.scheduled_on`, and link the repayment back to its schedule (raw lines 722–770).

> [!warning] Contradiction
> This integration guide says to use Create Dispute to submit a cardholder dispute to the card network (integration raw line 774). The separate [[source-stripe-api-issuing-disputes-create|Create Dispute API reference]] says Create returns an `unsubmitted` dispute and describes a separate [[source-stripe-api-issuing-dispute-submit|Submit operation]] that checks evidence. The two dated captures leave the wording difference unresolved. See [[source-stripe-issuing-consumer-compliance|consumer compliance guidance]] for the separate platform intake duties.

The event names above preserve the integration guide’s dated spellings. The guide contains multiple preview and test header variants and leaves cross-version equivalence unspecified.

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-integrate-2026-12-29|December 29, 2026 · Integrate Consumer Credit Issuing]]

- [[raw/stripe-issuing-consumer-issuing-integrate-2026-11-07|November 7, 2026 capture]]
