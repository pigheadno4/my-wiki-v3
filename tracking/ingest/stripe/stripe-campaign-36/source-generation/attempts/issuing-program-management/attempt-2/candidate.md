---
title: "Stripe Issuing — Program management"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/program-management"
raw_files:
  - "stripe-issuing-program-management-2026-11-07.md"
tags: [stripe, issuing, programs, processor-only, funding]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide compares Stripe program management and [[source-stripe-issuing-processor-only-issuing|processor-only]] for [[stripe-issuing#Overview|Issuing]]. Its matrix assigns Stripe card management, digital card art management and network processing in both models. The program customer is responsible for underwriting and capital in both models (raw lines 9–30).

## Stripe program management

Stripe describes handling regulatory, compliance, KYC, AML and fraud work and managing the bank relationship. The matrix also assigns Stripe billing and repayments, digital wallet BIN enrollment, ledger, and servicing and collections. The program customer documents its use case and product for Stripe approval, funds the program, operates cards through the API or Dashboard and submits physical and digital artwork and marketing materials to Stripe for approval (raw lines 13–40). See [[stripe-issuing#Funding|Issuing funding references]] for implementation routes.

## Processor-only

The guide describes using an operator’s own licenses or bank relationship where applicable, with Stripe’s API and authorization systems. The matrix assigns the operator AML, bank management, compliance, wallet BIN enrollment, KYC, ledger and regulatory work. It assigns billing and repayments, fraud management, and servicing and collections to either the operator or Stripe. The separate operator responsibilities list includes fraud management itself. Retain both descriptions when evaluating the guide’s division of roles (raw lines 15–30 and 42–58).

The narrative also lists applicable local licenses or bank relationships, dispute management, BIN licensing, program funding, ledger accuracy and reports to the regulator or bank. The operator uses the API or Dashboard for card operations, submits artwork for network and bank partner approval where applicable, and submits marketing material to its own legal team for approval (raw lines 44–58). The separate [[source-stripe-api-issuing-cardholders-create#Cardholder type and program requirements|Cardholder Create reference]] covers endpoint-specific program conditions.

## Choosing a model

Stripe recommends managed operation when starting an Issuing program and mentions a potential later transition to processor-only. It presents processor-only as an option for organizations able to take on the operating responsibilities, including those with an established bank relationship, a desired bank outside Stripe’s partner coverage, or licensing or compliance needs Stripe cannot support. The source gives selection guidance without a migration procedure or timetable (raw lines 60–64).

## Raw Sources

- [[raw/stripe-issuing-program-management-2026-11-07|November 7, 2026 capture]]
