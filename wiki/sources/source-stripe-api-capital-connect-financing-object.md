---
title: "Stripe API: Capital Financing Offer Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capital/connect_financing_object"
raw_files:
  - "stripe-api-capital-connect-financing-object-2026-12-29.md"
  - "stripe-api-capital-connect-financing-object-2026-11-07.md"
tags: [stripe, capital, connect, financing, offers]
---

## December 29, 2026 · The Financing offer object

Stripe’s `capital.financing_offer` object records a merchant’s financing terms and offer status. Read `country` as the connected account’s country at offer creation and `livemode` as a live versus non-live indicator.

- Every offer starts `undelivered`. Deliver it to the connected account using approved marketing materials, then call `mark_delivered`.
- `paid_out` records payout to the connected account. Use `fully_repaid` for full repayment because `completed` is no longer in use.

On 2026-11-07, the attributes went directly from `charged_off_at` to `created`, and `livemode` described `false` for test mode (lines 45–49, 93–94). On 2026-12-29, Stripe documented `country` at offer creation and clarified that `livemode` is `false` for all non-live objects, including sandbox objects (lines 45–52, 96–97).

Evidence — [[raw/stripe-api-capital-connect-financing-object-2026-12-29|The Financing offer object, December 29]] · Attributes, lines 42–49, 96–97, 129–142 and 150–154

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe]] API reference describes `capital.financing_offer` for a merchant account. It distinguishes offered and accepted terms and records financing type, product type, expiration timestamp, replacement relationships and status transitions. The JSON example shows an undelivered standard flex-loan offer with `livemode: true` (raw lines 9–46, 75–115 and 150–158).

## Offer delivery and status

- Every offer starts `undelivered`. Deliver it to its Connected account using approved marketing materials, then mark it delivered via the referenced `mark_delivered` endpoint. The object specifies `disclaimer_variant` for user-facing surfaces. Stripe's linked marketing guidance supplies the wording (raw lines 51–73, 129–130 and 147–151). See [[source-stripe-capital-mca-marketing-guidelines#Disclosures in emails and details pages]] for the dated US and UK marketing disclosures keyed by `disclaimer_variant`.
- `accepted` reflects Connected account acceptance. The `canceled` description says the Connected account contacted Capital’s servicing team within 48 hours of acceptance to request cancellation. `rejected` is Capital servicing’s decision on the application, with a reason emailed to the Connected account (raw lines 117–124 and 141–142).
- `expires_after` gives the expiration timestamp. The status description says offers usually expire 30 days after creation. `paid_out` records payout to the Connected account. Use `fully_repaid` for full repayment because the reference says the legacy `completed` status is no longer used (raw lines 75–76 and 126–139).

- [[source-stripe-capital-api-integration]] — Build a custom Capital program.

- [[source-stripe-capital-how-capital-for-platforms-works]] — Stripe Capital for platforms.

- [[source-stripe-capital-import-non-stripe-data]] — Import non-Stripe data into Capital underwriting.

- [[source-stripe-capital-no-code-integration]] — Set up a no-code integration.

- [[source-stripe-capital-refills]] — Refills.

- [[source-stripe-capital-regulatory-compliance]] — Regulatory compliance guidelines.

- [[source-stripe-capital-reporting#Dashboard status and Sigma datasets]] — Compare Dashboard application and payout statuses with the separate Financing Summary API.

- [[source-stripe-capital-marketing]] — Capital marketing and offer notifications, with delivery acknowledgment documented separately.

- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing application component]] — Connect Capital financing application component and offer application scope.

## Detail locators

- Financing types, test/live field, standard and refill product types, and replacement fields are on raw lines 81–115. Disclaimer variants and lender/market descriptions are on lines 51–73. See [[source-stripe-capital-replacements#Sandbox replacement and terminal states]] for the sandbox replacement sequence, replacement IDs, and the distinct original-offer terminal states.
- See [[stripe-payouts#Supported Bank Account Types|Stripe Payouts]] for the separate financing proceeds destination route.

## Raw Sources

- [[raw/stripe-api-capital-connect-financing-object-2026-12-29|December 29, 2026 · The Financing offer object]]

- [[raw/stripe-api-capital-connect-financing-object-2026-11-07|Capital Financing Offer object, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-capital-financing-offers-mark-delivered-2026-11-07|Mark a financing offer delivered]]
- [[raw/stripe-capital-marketing-2026-11-07|Stripe Capital marketing guidance]]
- [[raw/stripe-capital-how-capital-for-platforms-works-2026-11-07|How Capital for platforms works]]
- [[raw/stripe-capital-refills-2026-11-07|Capital refills]]

- [[raw/stripe-changelog-endive-2026-09-30-canada-financing-disclaimer-variant-for-capital-for-platforms-2026-11-07]] — 2026-09-30.preview reference. Dated Canadian Fundbox financing disclaimer discriminator.

