---
title: "Stripe Issuing — Capture, refund and reconcile transactions"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/purchases/transactions"
raw_files:
  - "stripe-issuing-purchases-transactions-2026-11-07.md"
tags: [stripe, issuing, transactions, capture, refunds, treasury]
---

## Ordinary capture and balance records

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Authorizations and transactions|Issuing]] guide describes ordinary capture of an approved authorization. It normally occurs within 24 hours and the guide gives hotels, airlines and car rentals as examples of capture up to 31 days after authorization. In the ordinary closure model the Authorization becomes `closed`, `issuing_authorization_release` releases the hold, and a separate `capture` Transaction debits the Issuing balance. The diagram links the Authorization to the Transaction and its hold/release Balance Transactions. The capture Transaction links its own `issuing_transaction` Balance Transaction. The guide says spending controls, real-time decision rules and card status govern authorization approval and do not block captures of approved authorizations. See the separate [[source-stripe-issuing-purchases-authorizations#Holds, capture, void, and expiry|authorization status matrix]] for version-specific partial and late capture. [November guide, lines 9–69](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L9-L69)

## Refunds and reversals

Ordinary refunds credit Issuing even when the underlying card is inactive or canceled. Stripe attempts to link refunds to the original authorization, but the guide warns that linkage can be missing or inaccurate. A refund can consequently have `authorization=null` and processing does not depend on the link. An ordinary refund and its reversal both use `type=refund`. The issuer-side amount is positive for an ordinary refund and negative for a reversal. Foreign exchange can make the reversal differ from the original amount. See [[source-stripe-api-issuing-transactions-object#Capture, refund and reversal signs|Transaction Object signs and currency]]. [November guide, lines 75–81](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L75-L81) · [Refund reversal, lines 114–118](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L114-L118)

## Partial, multiple, over and force capture

- **Partial capture.** The remaining hold is the authorized amount less all linked captures. The guide separately describes multi-capture for certain merchant categories. It creates multiple Transaction objects and multiple `issuing_authorization.updated` events. In the [[source-stripe-api-issuing-authorizations-test-mode-capture|sandbox authorization capture helper]], `close_authorization=false` allows further test captures. Use `true` or omit it to close the authorization. [Partial capture, lines 167–179](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L167-L179) · [Multi capture, lines 199–214](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L199-L214)
- **Overcapture.** Some merchant categories capture more than the authorization. The guide gives tips and estimated amounts as examples and says the issuer cannot block these captures. Dispute illegitimate activity using the applicable [[source-stripe-issuing-purchases-disputes-dispute-reasons#Processing errors, fraud and authorization|dispute reason and amount rules]]. [November guide, lines 181–197](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L181-L197)
- **Force capture.** A merchant can capture after a decline or without an authorization. Stripe creates a Transaction and debits the captured amount from the Issuing balance for payment to the merchant. When no authorization request was received, the Transaction lacks a linked Authorization. The guide says these captures cannot be blocked and illustrates a later-submitted offline airplane purchase as a potential legitimate case. [November guide, lines 216–251](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L216-L251)

The guide links sandbox helpers for [[source-stripe-api-issuing-transactions-test-mode-refund|linked refund]], [[source-stripe-api-issuing-transactions-test-mode-create-unlinked-refund|unlinked refund]] and [[source-stripe-api-issuing-transactions-test-mode-create-force-capture|force capture]]. Its fixtures show test or illustrative results. [November guide, lines 149–165](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L149-L165) · [Force capture test, lines 253–262](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L253-L262)

## Financial Account reconciliation

For Financial Account captures or refunds, the guide links the corresponding ReceivedDebit or ReceivedCredit via the Issuing Transaction’s `treasury` field. The balance effect appears in [[stripe-treasury-transactions|Treasury Transactions]] without a Balance Transaction for these Financial Account captures and refunds. [November guide, lines 264–294](../../raw/stripe-issuing-purchases-transactions-2026-11-07.md#L264-L294)

## Raw Sources

- [[raw/stripe-issuing-purchases-transactions-2026-11-07|November 7, 2026 Issuing transactions guide]]
