---
title: "Non-US Connect platform tax report delivery"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/delivery"
raw_files:
  - "stripe-connect-platform-tax-reporting-delivery-2026-11-07.md"
tags: [stripe, connect, tax-reporting, private-preview, delivery]
---

## November 2026 non-US Connect platform tax report delivery

The November 7, 2026 [[stripe|Stripe]] private-preview guide describes non-US seller statements. It says seller-copy delivery accompanies authority filing except in Australia. For API e-delivery, the platform builds and brands the interface and owns user access, identity changes and corrections. Stripe does not interact directly with users in this route. The illustrative platform submits its generated report and informs Stripe, which updates the forms to filed before they become available in the API. The guide gives no endpoint for telling Stripe that filing is complete. See [delivery responsibilities and filing handoff](../../raw/stripe-connect-platform-tax-reporting-delivery-2026-11-07.md#L9-L23).

### List statements and fetch PDFs

The Canadian sample lists `ca_mrdp` via `GET /v1/tax/forms`, with `payee[type]=account` and `payee[account]` for a connected account. For a standalone seller, pass `payee[type]=external_reference` and its external ID in `payee[external_reference]`. Both list examples use `2026-10-28.preview; retrieve_tax_forms_beta=v1;`. The Files API PDF example instead uses `2022-11-15; retrieve_tax_forms_beta=v1;` and illustrates retrieving, caching and returning the file. The separately captured generic PDF reference uses `2026-10-28.endive` in its request fixture. Keep those headers scoped to their individual samples. See [connected-account List and PDF](../../raw/stripe-connect-platform-tax-reporting-delivery-2026-11-07.md#L25-L49), [standalone List](../../raw/stripe-connect-platform-tax-reporting-delivery-2026-11-07.md#L59-L70) and [[source-stripe-api-tax-reporting-forms-pdf#Download|generic PDF download]].

### Rejection notifications

The non-US guide requires a beta-version webhook endpoint for `tax.form.updated`. Its example monitors a transition to `rejected`, and the guide says its workflow has no `accepted` state that would generate an acceptance webhook after `filed`. The [[source-stripe-connect-deliver-tax-forms#Platform-built delivery with the preview API|separate US 1099-K example]] describes using that event to detect IRS acceptance. These are distinct workflows. See [non-US notifications](../../raw/stripe-connect-platform-tax-reporting-delivery-2026-11-07.md#L51-L57). The capture supplies no observed filing, file delivery or webhook.

## Related Pages

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview|Non-US platform tax reporting preview]]
- [[stripe-tax-reporting-forms#List, retrieve, and PDF|Tax Reporting Forms retrieval routes]]
- [[source-stripe-api-tax-reporting-forms-list#Overview|Tax Reporting Forms List]]
- [[source-stripe-api-tax-reporting-forms-pdf#Download|Tax Reporting Forms PDF]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-delivery-2026-11-07|Deliver tax statements (non-US), 2026-11-07]]
