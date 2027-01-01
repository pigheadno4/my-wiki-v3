---
title: "Stripe — Capital for Platforms Marketing and Offer Notices"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/marketing"
raw_files:
  - "stripe-capital-marketing-2026-12-29.md"
  - "stripe-capital-marketing-2026-11-07.md"
tags: [stripe, capital, connect, marketing, compliance-review]
---

## December 29, 2026 · Marketing your Capital program

Platforms must obtain Stripe and its financial partners’ approval for Capital marketing in each market before use and notify all eligible connected accounts of available offers. The December guide includes Canada in Stripe’s no-code email series and clarifies which financing partners to name by country.

- Submit even minor changes and unmodified Stripe templates through the Compliance Intake Form and retain records. Before using any Capital embedded component in live mode, submit screenshots or video of a sandbox preview with a `delivered` offer and complete compliance review.
- Include conspicuous country-specific disclosures wherever customer-facing materials mention Capital. For platform offer emails sent through the Capital API or custom banners, use `disclaimer_variant`. Canadian `fundbox_ca_financing` offers require both Canadian disclosures.

> [!warning] Contradiction
> The marketing requirements allow platform-managed API notifications by email or in-app, and the general notification rule also permits embedded presentation. The integration-specific instruction explicitly requires API platforms to build and deploy their own email campaign. The guide does not resolve whether in-app notices alone suffice for API integrations (lines 23, 67–69, 95).

On November 7, 2026, the no-code email description listed the US and Australia, and the introductory partner list omitted Fundbox even though the Australian and Canadian rows named it (lines 75, 137–145). On December 29, 2026, the description also lists Canada and the introduction explicitly names Fundbox for Australia and Canada, YouLend for the UK, France and Germany, and Celtic Bank or Lead Bank plus YouLend for the US. Both captures require both Canadian disclosures for `fundbox_ca_financing` (lines 75, 137–145 in each).

Evidence — [[raw/stripe-capital-marketing-2026-12-29|Marketing your Capital program, December 29]] · Marketing approval process and Embedded Components, lines 27–63. Send offer notifications, lines 65–97. Required disclaimers, lines 135–151.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-capital-marketing-2026-12-29|December 29, 2026 · Marketing your Capital program]]

- [[raw/stripe-capital-marketing-2026-11-07|Stripe — Capital for Platforms Marketing and Offer Notices, captured November 7, 2026]]
