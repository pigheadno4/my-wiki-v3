---
title: "Non-US platform tax reporting for Connect"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting"
raw_files:
  - "stripe-connect-platform-tax-reporting-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview]
---

## November 2026 non-US platform tax reporting overview

The November 7, 2026 [[stripe|Stripe]] overview describes private-preview tooling for non-US digital-platform seller reporting, citing DAC7, SERR and Canada’s ITA Part XX. It lists product support for Canada, the United Kingdom, New Zealand, Australia and the EU except Poland. In its broad reporting summary, Australia is the exception to giving end users a copy. Stripe leaves information accuracy and any associated sanctions with the platform. The overview provides no individual obligation determination or preview admission result. See [preview, regulatory scope and supported markets](../../raw/stripe-connect-platform-tax-reporting-2026-11-07.md#L9-L35).

- [[source-stripe-connect-platform-tax-reporting-get-started#Dated reporting examples]] — The separate November setup guide includes Poland in its DAC7 seller wording. The two captures leave applicability unresolved.

### Collection and enforcement

Apply `tax_reporting` additional verification to a selected subset of connected accounts. Stripe determines requirements by country and business type and presents them in existing Connect onboarding. Platforms can disable these additional requirements. If a verified TIN is absent, the platform can configure payouts or payments to be blocked immediately, after a chosen USD volume, after a chosen number of days or when either limit is reached in a combined rule. See [collection and enforcement](../../raw/stripe-connect-platform-tax-reporting-2026-11-07.md#L37-L52).

### Reports and statements

Stripe prepopulates previously collected identity data. Review it in Dashboard and use CSV to supply transaction totals, override identity fields or add sellers without a connected account. The guide explicitly lists XML schemas for Australia, Canada, the Netherlands (for the EU) and the UK. It also lists New Zealand as a supported market without naming a New Zealand XML schema. The Dashboard or API provides preferred-language PDF statements for both connected and standalone sellers. The guide describes report generation and statement access without showing submission or acceptance by a tax authority. See [report preparation and PDF access](../../raw/stripe-connect-platform-tax-reporting-2026-11-07.md#L54-L70).

- [[source-stripe-connect-platform-tax-reporting-delivery#November 2026 non-US Connect platform tax report delivery]] — Non-US seller-statement delivery and the private-preview filing and retrieval handoff.

## Related Pages

- [[stripe-tax-reporting-forms#Related routes|Separate Stripe tax form routes]]
- [[source-stripe-connect-additional-verifications#Access and separate workflows|Connect additional verification access and workflows]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-2026-11-07|Platform tax reporting for Connect platforms (2026-11-07)]]
