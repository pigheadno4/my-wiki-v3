---
title: "Stripe — Capital for Platforms Marketing and Offer Notices"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/marketing"
raw_files:
  - "stripe-capital-marketing-2026-11-07.md"
tags: [stripe, capital, connect, marketing, compliance-review]
---

## Approval and record retention

The November 7, 2026 [[stripe|Stripe]] [[stripe-capital|Capital for platforms]] marketing guide says Stripe and its financing partners must review and approve customer-facing materials before publication or use, separately for each market. That review applies throughout the program to new materials, modifications of any size, revised submissions and even unmodified Stripe templates. Platforms retain their own records. The guide gives five to seven business days as the standard turnaround. Submit through the Compliance Intake Form with editable copy, legible mockups, countries, placement and CTA details, and a sample opt-out footer and physical address for email (raw lines 9–59 and 99–111).

Before using any Capital embedded component in live mode, complete compliance review regardless of which other Capital assets the platform uses. Use a `delivered` sandbox offer to preview the experience and submit screenshots or video. That sandbox status serves the review workflow (raw lines 61–63).

## Offer notification coverage

Notify all eligible connected accounts about available offers. The general instruction allows Stripe-sent email, platform-sent email or embedded presentation. The same guide specifically directs API integrations to build and deploy their own email campaign. The described no-code co-branded email series covers US and Australian connected accounts. For platform email campaigns, obtain approval and copy `capital-offers@stripe.com`. Stripe recommends reminders on days 7 and 14 that stop upon acceptance, and 30-day re-engagement for eligible accounts that have not accepted (raw lines 65–97 and 113–133).

## Disclaimers and eligibility language

Select the market-specific disclosure. For API-sent offer emails and custom banner notices, use the offer's `disclaimer_variant`. `fundbox_ca_financing` requires both Canadian clauses. The dated guide requires conspicuous disclosures where materials reference Capital. The original table supplies the approved wording (raw lines 135–161).

The guide distinguishes prequalification from approval. Broad marketing should explain eligibility without promising it. Do not target confirmed ineligible recipients with offers. Substantiate measurable claims and keep the evidence accessible while the material is active and for up to five years after last use (raw lines 176–259, 261–287 and 306–308).

- [[raw/stripe-changelog-endive-2026-09-30-canada-financing-disclaimer-variant-for-capital-for-platforms-2026-11-07]] — 2026-09-30.preview reference. Dated Canadian Fundbox financing disclaimer discriminator.

## Related Pages

- [[stripe-capital#Marketing and reporting]] — Capital marketing, compliance and reporting routes.
- [[source-stripe-api-capital-connect-financing-object]] — offer object and disclaimer variant.
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — separate delivery acknowledgment.
- [[source-stripe-capital-embedded-component-integration]] — embedded review and activation.
- [[source-stripe-capital-api-integration]] — platform-managed emails.
- [Regulatory compliance](https://docs.stripe.com/capital/regulatory-compliance.md) — separate program guidance.

## Raw Sources

- [[raw/stripe-capital-marketing-2026-11-07|Stripe — Capital for Platforms Marketing and Offer Notices, captured November 7, 2026]]
