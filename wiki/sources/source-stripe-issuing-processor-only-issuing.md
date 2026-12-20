---
title: "Stripe Issuing — Processor-only Issuing"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/processor-only-issuing"
raw_files:
  - "stripe-issuing-processor-only-issuing-2026-11-07.md"
tags: [stripe, issuing, processor-only, settlement, funding]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes processor-only [[stripe-issuing#Authorizations and transactions|Issuing]]. Stripe acts as issuer processor and integrates with the network, manufacturer and BIN sponsor through the program operator. Stripe describes issuing on the BIN sponsor’s behalf. The cardholder balance and operator ledger are outside Stripe. This model has neither funded cards or cardholder accounts at Stripe nor a central Stripe-partner Issuing Balance (raw lines 7–19).

## Program funding and sponsor settlement

The operator runs the bank program, owns funding methodology and money movement, and maintains the balance ledger. The issuer holds the network settlement account. The operator sends daily top-ups, and Stripe calculates the amount to settle from card network clearing files. The guide describes moving funds from individual demand deposit accounts at settlement and reporting program details to the sponsor. See [[stripe-issuing#Funding|Issuing funding references]] and the separate [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|May 2026 preview Mastercard reporting source]] (raw lines 11–43 and 131–147).

## BIN setup and testing

The guide starts with Stripe account creation and sandbox Issuing activation. It describes signing a sponsor in a licensed country and deploying locally, licensing the BIN through the network, sharing details with Stripe for installation and configuring the BIN with the network and sponsor. Program setup also includes KYC, compliance procedures, a settlement account and wallet certification where applicable (raw lines 21–59).

After configuration, Stripe describes executing test transactions on the operator’s behalf. Once Stripe notifies the operator that the integration is ready for penny testing, the operator coordinates timing and funding with the BIN sponsor and ensures the settlement account is funded. The guide states an aim of keeping the total below USD 100 (raw lines 61–65).

## Authorizations, disputes, and operating controls

Use the synchronous authorization webhook to decide against the external cardholder ledger’s available balance. In this model the guide says generic references to balance transactions do not apply. See the [[source-stripe-issuing-processor-only-integration-guide|processor-only integration steps]] and the separate [[source-stripe-api-issuing-transactions-object#Links and optional fields|Transaction object reference]] (raw lines 67–77).

For a dispute, use the Disputes API, provisionally credit the cardholder outside Stripe before the outcome, and track the result. The guide says a lost dispute increases that day’s end-of-day settlement obligation by the disputed amount and says the operator can recover the funds from the cardholder. ATM withdrawals require approval. The operating controls also cover PIN management, verification mismatches, merchant and country restrictions, SMS challenges, card activation and deactivation, token management and optional 3DS enrollment (raw lines 79–107).

## Card design, authentication, and program oversight

The guide requires advance BIN sponsor and network review of card designs and describes the same process for digital art. It distinguishes partially co-branded hosted 3DS flows for enabled accounts from in-app Issuer App Authentication. The operator and sponsor own the program’s legal and compliance work, including agreements and terms, and the operator coordinates marketing with the sponsor. The guide lists the Dashboard, Sigma, Data Pipeline and stored authorization and transaction messages as reporting options (raw lines 109–147).

## Raw Sources

- [[raw/stripe-issuing-processor-only-issuing-2026-11-07|November 7, 2026 capture]]
