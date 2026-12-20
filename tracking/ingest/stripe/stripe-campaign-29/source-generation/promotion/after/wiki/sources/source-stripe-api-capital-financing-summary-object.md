---
title: "Stripe API: Capital Financing Summary Object"
type: source
date_ingested: 2026-11-30
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capital/financing_summary_object"
raw_files:
  - "stripe-changelog-clover-2026-01-28-line-of-credit-event-2026-11-07.md"
  - "stripe-api-capital-financing-summary-object-2026-11-07.md"
tags: [stripe, capital, connect, financing, repayment]
---

## Overview

The November 7, 2026 [[stripe]] API reference describes `capital.financing_summary`, which reports the connected account's financing status. Its nullable `financing_offer` field identifies the corresponding [[source-stripe-api-capital-connect-financing-object|Financing Offer object]]. Nullable `details` describes financing and repayment amounts, the current repayment interval, and payout and repayment dates. The reference says `details` is only present for a status other than `none` (raw lines 28–42).

## Summary status

| Status | Meaning |
| --- | --- |
| `accepted` | The connected account has an active financing offer that has been paid out. |
| `delivered` | The offer was marketed to the connected account, which has yet to accept it. |
| `none` | The connected account has no active financing. |

The status field is nullable (raw lines 41–51). The example shows `accepted` with repayment details (raw lines 9–26). See [[source-stripe-payouts#Bank accounts and currencies|Stripe's payouts guide]] for financing proceeds destinations.

- [[source-stripe-capital-api-integration]] — Build a custom Capital program.

- [[source-stripe-capital-import-non-stripe-data]] — Import non-Stripe data into Capital underwriting.

- [[source-stripe-capital-refills]] — Refills.

- [[source-stripe-capital-reporting#Dashboard status and Sigma datasets]] — The separate Dashboard and Sigma guide distinguishes Dashboard Accepted, Paid out, and the Financing Summary API’s accepted status.

### January 2026 preview Capital line-of-credit events

The January 28, 2026 Clover changelog introduces `capital.financing_summary.line_of_credit_update` for Capital for Platforms. The event occurs when Stripe updates line-of-credit terms for a connected account. The associated Financing Summary includes the updated terms and conditions, and Stripe can deliver the event to an event destination such as a webhook. The note leaves exact payload paths and delivery timing unspecified.

The REST change table adds the enum value for Event and labels both WebhookEndpoint Update and Create. The link labeled Create points to the Update `enabled_events` anchor. The REST upgrade instruction pins `Stripe-Version: 2026-01-28.preview`.

See [[source-stripe-capital-api-integration#Servicing, reporting and live activation|Capital API servicing and reporting]] and [[source-stripe-api-changelog#Named release families and preview companions|API changelog preview navigation]].

## Raw Sources

- [[raw/stripe-changelog-clover-2026-01-28-line-of-credit-event-2026-11-07|January 2026 preview Capital line-of-credit event changelog]]
- [[raw/stripe-api-capital-financing-summary-object-2026-11-07|Financing Summary object, 2026-11-07]]

## Related raw API references

- [[raw/stripe-api-capital-financing-summary-retrieve-2026-11-07|Retrieve a Financing Summary]]

- [[raw/stripe-capital-reporting-and-reconciliation-2026-11-07]] — Capital reporting and reconciliation navigation.

- [[raw/stripe-changelog-endive-2026-09-30-canada-financing-disclaimer-variant-for-capital-for-platforms-2026-11-07]] — 2026-09-30.preview reference. Dated Canadian Fundbox financing disclaimer discriminator.

