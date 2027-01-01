---
title: "Stripe — Set Up Capital Without Code"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/no-code-integration"
raw_files:
  - "stripe-capital-no-code-integration-2026-11-07.md"
tags: [stripe, capital, connect, no-code, offer-delivery]
---

## Market scope and Dashboard onboarding

The November 7, 2026 [[stripe|Stripe]] no-code [[stripe-capital|Capital]] guide names the US, Canada and Australia and routes platforms with connected accounts in the UK, France and Germany to embedded or custom API integration (raw lines 9–19).

> [!warning] Contradiction
> The no-code guide includes Canada (raw line 13). The separate [[source-stripe-capital-getting-started#Integration comparison|setup comparison]] lists no-code only in the US and Australia ([setup raw lines 15–19](../../raw/stripe-capital-getting-started-2026-11-07.md#L15-L19)). The dated captures leave Canadian availability unresolved.

Choose **No code** in Dashboard and preview Stripe's co-branded offer and servicing emails. Connected accounts need an email saved with Stripe. Platforms need consent before sharing missing addresses. Stripe tries the business representative's email first and then the connected account's email. A recipient must confirm identity to accept via the emailed offer (raw lines 20–32).

## Marketing, reporting and agreement

The guide describes Stripe-only co-branded email as pre-approved. Custom assets and copy accompanying embedded components require compliance review. It describes review timing as at least five to seven business days. Account for Capital activity in existing reports, or provide separate Capital reporting when appropriate. Agree to the contract and e-sign policy, sign and select **Launch** (raw lines 34–61 and 95–102).

## Automatic offers and monitoring

The introduction describes launch as enabling automatic offers. In the numbered workflow, the Dashboard has a distinct **Activate automatic offers** step after **Launch**, and manually sending the first offer is optional. The guide says eligible connected accounts with an email receive an offer email the following business day and additional emails every 30 days while eligible. It also describes randomized selection without defining the mechanism. This is dated program guidance with no individual delivery or funding result (raw lines 9 and 57–70).

Financing Offers tracks delivered and accepted offers and exports CSV with selected time zone, date range, columns and active filters. The guide gives automatic offer activation as a prerequisite for live embedded components (raw lines 72–93).

## Related Pages

- [[stripe-capital#Integration modes]] — Capital integration and launch routes.
- [[source-stripe-capital-how-capital-for-platforms-works]] — general platform lifecycle.
- [[source-stripe-capital-getting-started]] — integration comparison.
- [[source-stripe-capital-embedded-component-integration]] — separate embedded setup and approval.
- [[source-stripe-api-capital-connect-financing-object]] — dedicated offer state.
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — separate platform API delivery acknowledgment.

## Raw Sources

- [[raw/stripe-capital-no-code-integration-2026-11-07|Stripe — Set Up Capital Without Code, captured November 7, 2026]]
