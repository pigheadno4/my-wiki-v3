---
title: "Stripe Issuing — Create, submit and track disputes"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/disputes/how-to-submit"
raw_files:
  - "stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, webhooks, treasury]
---

## Create and edit a draft

The November 7, 2026 [[stripe|Stripe]] guide covers [[stripe-issuing#Disputes|Issuing disputes]] in the Dashboard and API. Set the full or partial disputed amount after accounting for refunds. In the Dashboard, **Save** creates a draft and **Submit** creates it first if it was never saved. The **Unsubmitted** tab shows the **Submit before** date and **Edit submission** opens its evidence. The [[source-stripe-api-issuing-disputes-create#Inputs and example|Create API]] takes an Issuing Transaction in the Issuing-only example or `treasury[received_debit]` for the Treasury example. Supply `evidence.reason` to determine the evidence branch. Individual supporting fields can be incomplete during creation. [November guide, lines 11–71](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L11-L71)

The [[source-stripe-api-issuing-disputes-update#Amount, evidence and metadata|Update API]] accepts evidence and metadata before submission. Once submitted, only metadata can be updated. An evidence update without `reason` returns an error. The examples add, replace or clear fields, preserve the explanation on the illustrated reason change, and clear all fields within the selected reason by sending that reason’s evidence branch as an empty string. [November guide, lines 69–151](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L69-L151)

## Prepare and submit evidence

Provide complete supporting material in PDF or JPEG files, no larger than 5 MB. Keep text and images legible in black and white and include the evidence in the file rather than relying on external material. The Dashboard enables **Submit** when required evidence is present. The [[source-stripe-api-issuing-dispute-submit#Request and result|Submit API]] validates the requirements for the selected reason. Evidence is frozen after submission and the guide prohibits resubmission. See [[source-stripe-issuing-purchases-disputes-dispute-reasons|dispute reasons and evidence]] for the qualifying facts and reason-specific requirements. [November guide, lines 19–21](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L19-L21) · [Evidence and submission, lines 153–176](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L153-L176)

## Read the outcome

Stripe updates status after the network responds. A win credits the Issuing balance through a Balance Transaction of type `issuing_dispute`. Expand `balance_transactions` on the [[source-stripe-api-issuing-disputes-object#Evidence, status and outcomes|Dispute object]] to retrieve it. The guide says a foreign-currency win refunds in the original transaction currency. A lost dispute has no such credit. [November guide, lines 178–198](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L178-L198)

| Event | Trigger in the guide |
| --- | --- |
| `issuing_dispute.created`, `issuing_dispute.updated`, `issuing_dispute.submitted` | Dispute resource creation, update or submission |
| `issuing_dispute.funds_reinstated` | Issuing balance credit, typically on a win |
| `issuing_dispute.funds_rescinded` | Issuing balance debit, typically a provisional-credit clawback |
| `issuing_dispute.closed` | Transition to `won`, `lost` or `expired` |

The events include the updated Dispute. For signed clearing entries and settlement reconciliation, see [[source-stripe-issuing-dispute-settlement-details|Dispute Settlement Details]]. [November guide, lines 218–229](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L218-L229)

## Sandbox, withdrawal and notices

The sandbox simulates webhooks, Balance Transactions and test balance updates without moving live funds. The Dashboard Won or Lost selector sets the explanation to `winning_evidence` or `losing_evidence`. Set those exact values in API tests for `won` or `lost`. Other explanations leave the simulated dispute `submitted`. The guide describes a 110-day expiry from capture for test disputes and says test API effects appear within seconds. [November guide, lines 200–216](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L200-L216)

Contact Stripe Support to request withdrawal within 24 hours **of submission to the card network**. The guide directs Issuing platforms to send regulated notices to connected accounts at submission and again at won or lost. A submitted dispute about a Treasury ReceivedDebit on a FinancialAccount creates a corresponding DebitReversal afterward. [November guide, lines 231–241](../../raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07.md#L231-L241)

## Raw Sources

- [[raw/stripe-issuing-purchases-disputes-how-to-submit-2026-11-07|November 7, 2026 Issuing dispute submission guide]]
