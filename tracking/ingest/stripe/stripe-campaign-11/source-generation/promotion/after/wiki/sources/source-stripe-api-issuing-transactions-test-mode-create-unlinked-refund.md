---
title: "Stripe Issuing — Create a test-mode unlinked refund"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/transactions/test_mode_create_unlinked_refund"
raw_files:
  - "stripe-api-issuing-transactions-test-mode-create-unlinked-refund-2026-11-07.md"
tags: [stripe, issuing, transactions, refunds, test-mode, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/transactions/create_unlinked_refund` to simulate a refund of a specified amount. The helper takes a Card ID and integer `amount` in the smallest currency unit. The optional supported lowercase three-letter `currency` defaults to the Card currency. The parameter table has no original Transaction ID, in contrast to the [[source-stripe-api-issuing-transactions-test-mode-refund|test refund-by-ID helper]]. The response contract is an Issuing Transaction (raw lines 5–17 and 60–79).

## Response example mismatch

> [!warning] Capture fixture
> The `2026-10-28.endive` example requests a refund of 1,000 and supplies a Card ID. The non-live response instead has `type=capture`, `amount=-1000` and a populated Authorization reference. The [[source-stripe-api-issuing-transactions-object#Capture, refund and reversal signs|Transaction object reference]] describes negative captures and positive refunds. This fixture does not verify the actual type, sign or Authorization linkage for a successfully simulated unlinked refund (unlinked refund raw lines 9–58, Transaction object capture lines 102–109).

## Related

- [[source-stripe-api-issuing-transactions#Test-mode transaction helpers]] — test transaction routes.
- [[stripe-issuing#Testing and shipping]] — Issuing test flows.

See raw lines 71–75 for the optional merchant and purchase detail query links.

## Raw Sources

- [[raw/stripe-api-issuing-transactions-test-mode-create-unlinked-refund-2026-11-07|Create an Issuing test-mode unlinked refund, captured 2026-11-07]]
