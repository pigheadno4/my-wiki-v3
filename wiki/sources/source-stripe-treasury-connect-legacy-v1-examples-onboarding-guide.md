---
title: "Stripe — Treasury for platforms legacy v1 connected account onboarding guide"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/examples/onboarding-guide"
raw_files:
  - "stripe-treasury-connect-legacy-v1-examples-onboarding-guide-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described how Connect platforms onboarded connected accounts to legacy Treasury for platforms v1. It required up-front collection of customer and business verification information across Stripe-hosted, embedded and API onboarding. Stripe warned against building new v1 integrations because v1 lacked many features introduced in v2 (L9–L21, L48–L55).

## Key takeaways and detail locators

- Before launching embedded finance capabilities, the platform had to implement a flow to collect Know Your Customer (KYC) and Know Your Business (KYB) information and pass it to Stripe. Stripe presented core business compliance requirements and checked identity documents, fraud records, addresses, business registration and licensing. Financial institutions or partners could impose additional requirements (L17–L26).
- Opening a financial account required information including business and entity details, tax ID, merchant category code, company address and owner information such as SSN, birth date, title and ownership percentage. The list was nonexhaustive. The guide linked to full verification requirements and directed platforms to onboard only accounts supported by both Stripe and Treasury for platforms, check the legacy eligibility requirements and follow the marketing guidelines (L30–L44, L88).
- Stripe-hosted onboarding offered an adaptive web form, embedded onboarding kept account holders in the platform’s application, and API onboarding gave the platform control over the interface and collection process. Although hosted onboarding generally supported incremental collection, Treasury required all onboarding requirements up front (L19, L48–L66).
- Later changes could require additional information. Hosted onboarding updated dynamically, and platforms could resend the hosted link to previously onboarded accounts. API onboarding required platforms to update their interface and collect the new information. Platforms could also use the API to prefill hosted onboarding with existing data for account holders to verify or modify (L70–L72, L80).
- The guide suggested onboarding accounts to the `treasury` capability initially even if financial account creation would come later. If platforms deferred Treasury onboarding, it advised warning account holders that they might need to provide more information later (L78).
- A recently incorporated business’s tax identification number (TIN) could remain unverified while awaiting entry in the IRS database. In that specific case, the account remained usable and Stripe periodically retried TIN verification (L84).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-examples-onboarding-guide-2026-11-07|treasury/connect/legacy/v1/examples/onboarding-guide · 2026-11-07]]
