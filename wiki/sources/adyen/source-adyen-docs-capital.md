---
title: "Adyen Capital overview"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/2026-12-27.md"
  - "adyen/docs/capital/2026-09-15.md"
tags: [adyen, capital, business-financing, platforms]
---

## Overview

The 2026-12-27 Adyen Capital overview describes how platforms and marketplaces can offer eligible users financing through APIs or low-code UI components. Whether a user can get a business loan or a merchant cash advance depends on their country or region and legal entity type (lines 15–23).

## Key takeaways

Adyen assesses risk upfront and proactively creates offers. Users can receive funds in their balance account or via their transfer instrument without an additional application process. The overview does not establish individual approval or payout (lines 19–25).

Adyen deducts a fixed percentage of each user's net captured volume daily, so the amount varies with sales. Users pay one fixed fee with no hidden costs (line 27).

The guide lists Finland, France, the Netherlands, Spain, Sweden, the United Kingdom including the Channel Islands and Isle of Man, Canada excluding Saskatchewan, the United States including Puerto Rico, and Australia (lines 29–52).

Next steps mark Get started as required and point to account resources, how Capital works, and reconciliation of repayments and fulfillment using webhooks, the Balance Platform Accounting Report and the payout report (lines 54–74).

> [!info] Documentation changes
> The 2026-09-15 overview described business financing generally (lines 17–23). The 2026-12-27 overview distinguishes business loans from merchant cash advances by user country or region and legal entity type (lines 17–23). The daily percentage now refers specifically to net captured volume and the amount varies with sales. September referred to processed volume through Adyen and said repayments would not impede cash flow. Both describe one fixed fee and no hidden costs. Only September explicitly says no interest (2026-09-15 line 27, 2026-12-27 line 27). The revised wording establishes neither a change in interest terms nor an effective date for a calculation change. Both retain the integration options, proactive offers, possible payout destinations without an additional application and the same geographic exceptions (2026-09-15 lines 23–52, 2026-12-27 lines 23–52). The reporting description expands from grant repayments to repayments and fulfillment, retaining the same webhooks and reports (2026-09-15 lines 72–74, 2026-12-27 lines 72–74).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital landing page describes an embedded business-financing product for eligible users of a platform or marketplace. It says a platform can present Adyen financing through APIs or low-code UI components, with Adyen assessing risk and proactively creating offers. The page offers a request-an-invite link and routes to integration, resources, lifecycle, and reporting guides; it is not an offer, eligibility approval, financing contract or evidence of a funded grant.

### Key takeaways · 2026-09-15

- Adyen says eligible users can receive funds to a balance account or transfer instrument after a proactive offer, without an additional application process. Eligibility, offer terms, acceptance, capability/verification, grant execution and destination rules are not established for any particular platform or user by this landing page. The account and lifecycle guides own those details.
- The page describes daily repayment as a fixed percentage of a user's processed volume through Adyen and says users pay one fixed fee with no interest or hidden costs. These are historical product descriptions in the 2026-09-15 snapshot, not a live quote, loan agreement, debt-balance calculation or a conclusion about legal characterization or consumer protections.
- The captured supported-location list names Finland, France, Netherlands, Spain, Sweden, the United Kingdom including the Channel Islands and Isle of Man, Canada excluding Saskatchewan, the United States including Puerto Rico, and Australia. It is a dated geography list, not current country, merchant, user or product eligibility proof.
- The next-step links lead to get-started, account/resource, Capital lifecycle, and reporting/reconciliation guides. The landing page's reporting description names grant repayments, webhooks, Balance Platform Accounting Report and payout report, but it does not define their report rows, join keys, grant or repayment outcomes.

### Detail locators · 2026-09-15

- Opening and invite — product positioning, eligible-user qualifier, API/low-code presentation, proactive offer, possible balance-account/transfer-instrument payout, fixed-volume-percentage daily repayment and fixed-fee description (raw lines 15–27).
- `Supported countries/regions` — captured Europe, North America and Australia list with United Kingdom/Canada/United States qualifications (lines 29–52).
- `Next steps` — links to integration, resource model, how Capital works and reporting/reconciliation guides (lines 54–74).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-capital]]
- Umbrella: [[adyen-financial-products]]
- Platform context: [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/capital/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/2026-09-15|2026-09-15 Adyen Capital overview]]
