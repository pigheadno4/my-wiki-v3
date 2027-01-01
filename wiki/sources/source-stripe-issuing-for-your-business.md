---
title: "Stripe Issuing — Issuing for your own business"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/for-your-business"
raw_files:
  - "stripe-issuing-for-your-business-2026-12-29.md"
  - "stripe-issuing-for-your-business-2026-11-07.md"
tags: [stripe, issuing, direct-issuing, financial-accounts, program-limits]
---

## December 29, 2026 · Issuing for your business

A business can issue virtual cards for purchases on its own behalf, including purchases by AI agents. The December 29, 2026 guide lists reseller procurement and on-demand services and fulfillment for Standard programs and directs businesses to Sales for other use cases through Custom.

- Standard defaults are 25 cards created per week, USD 5,000 in weekly spend and USD 500 per card per day. Both listed use cases require single-use cards. Resellers can create only virtual cards. Contact Stripe to request higher limits or their removal.
- Fund the associated Financial Account before spending. Create a Cardholder before issuing cards and supply first and last names for individuals. Depending on the program, record acceptance of Authorized User Terms before activating a card.

November 7, 2026 covered employee and contractor expenses and did not explicitly assign the use-case list to Standard (lines 11, 26–59). December 29, 2026 omits that example category and explicitly scopes the two remaining cases to Standard (lines 11, 26–50). The Standard limits are unchanged (November 211–223, December 52–64). December adds individual name requirements and conditional terms guidance, while date of birth appears in the example only (November 144–163, December 149–173). The funding examples move from `2026-01-28.preview` to `2026-12-16.preview` and use `financial_account` instead of `include[0]` on Financial Address List (November 67–113, December 72–118).

Evidence — [[raw/stripe-issuing-for-your-business-2026-12-29|Issuing for your business, December 29]] · December 29, 2026 lines 9–24, 26–64, 66–118, 149–192 and 221–228.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes Issuing cards for purchases on a business’s own behalf, including purchases by employees, contractors, or AI agents. It describes corporate expenses, buying from suppliers for resale in a separate transaction, and purchases incidental to delivering a customer service. The guide directs programs that issue for other businesses or platform customers to a separate Issuing route (raw lines 5–59). See [[stripe-issuing#Overview]].

## Program options and limits

The guide lists a Standard Dashboard route with built-in spend and card limits and a separate Custom sales route with more use cases, currencies, and regions. Its Custom table labels limits “Unlimited.” The Standard defaults are **25 cards per week**, **USD 5,000 total per week**, and **USD 500 per card per day**. In the Standard list, reseller programs can create only virtual cards, and reseller and on-demand and fulfillment programs can create only single-use cards. The guide directs Standard limit changes to Stripe and Custom inquiries to Sales (raw lines 13–24 and 211–223).

## Financial Account funding

The associated Financial Account backs card spend. The guide describes funding by external bank or one-time or recurring transfer from the Payments balance, with funds availability potentially taking a business day depending on rail. Its List and Retrieve Financial Accounts and List Financial Addresses examples use `2026-01-28.preview`. The address request includes `credentials.us_bank_account.account_number` to retrieve the external funding details. The separate [[source-stripe-api-v2-money-management-financial-addresses#September 2026 preview Financial Address and Received Credit shapes|September 2026 preview reference]] moves credential details to `bank_account` and removes `include` from List and Retrieve. See [[stripe-issuing#Funding]] for related routes (own-business guide raw lines 61–142).

## Card issuance and sandbox

The guide creates a Cardholder first and uses its ID to issue a virtual Card, with multiple Cards possible per holder. An example requests number and CVC using expansions on Retrieve. See [[source-stripe-api-issuing-cards-object#Virtual-card credential fields|the separate Card credential reference]]. Optional controls are covered in the linked [[source-stripe-api-issuing-cards-object#November 2026 Issuing payment-count lifecycle controls|lifecycle]], [[source-stripe-issuing-controls-real-time-authorizations|real-time authorization]], [[source-stripe-issuing-controls-spending-controls|spending]], transaction, and fraud guides (own-business guide raw lines 144–209).

Sandbox activation in the Dashboard is documented as immediate, with simulated transactions that move no funds. Live use requires applying in the Dashboard for a separate eligibility review after testing (raw lines 225–232).

## Raw Sources

- [[raw/stripe-issuing-for-your-business-2026-12-29|December 29, 2026 · Issuing for your business]]

- [[raw/stripe-issuing-for-your-business-2026-11-07|November 7, 2026 capture]]
