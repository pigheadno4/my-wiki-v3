---
title: "Stripe — Test Capital for Platforms"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/testing"
raw_files:
  - "stripe-capital-testing-2026-11-07.md"
tags: [stripe, capital, connect, sandbox, testing]
---

## Create and access sandbox offers

The November 7, 2026 [[stripe|Stripe]] [[stripe-capital|Capital]] testing guide uses **Activate no-code integration** in the sandbox Connect Dashboard. Create a test offer for an existing or generated connected account, choose its type and terms, and skip bank linking for the test. Select `delivered` at creation. Access requires that state; the guide says a test offer created `undelivered` cannot be manually marked delivered in this workflow (raw lines 7–39).

For Stripe-sent offer emails, the guide separately says the test email automatically marks the offer delivered and goes to the authenticated user. It does not say this repairs every previously undelivered offer. The custom Capital API guide has a separate test flow starting with an undelivered offer and a platform delivery acknowledgment ([custom workflow raw lines 34–46](../../raw/stripe-capital-api-integration-2026-11-07.md#L34-L46), [delivery steps at lines 134–147](../../raw/stripe-capital-api-integration-2026-11-07.md#L134-L147), testing raw lines 35–47).

## Accept, disburse and review reporting

For an emailed test offer, complete account claiming and verification using the test phone and code options and an email address with a valid top-level domain. The Dashboard can also copy an offer link. Acceptance moves the offer to `accepted`. The Dashboard approval simulates disbursement, after which the guide describes a `Financing` object in `paid_out` and a verified Active Financing page for balance, payment activity and eligible account actions. The approve-or-reject heading supplies approval steps only (raw lines 49–77).

- [[source-stripe-capital-embedded-component-integration#November 2026 Connect Capital financing manual payments component]] — Embedded Capital manual payments, roles and supported actions.

## Live automatic-offer activation

Automatic offers are off by default to support testing and a manual live pilot. Use **Manage offers** in the live Dashboard to opt in to automatic creation for eligible and pre-approved connected accounts. The guide says eligible connected accounts with an email receive an offer automatically when one becomes available (raw lines 79–84). Sandbox states do not establish live eligibility, actual delivery or funding.

## Related Pages

- [[stripe-capital#Integration modes]] — implementation and test routes.
- [[source-stripe-capital-getting-started]] — mode selection.
- [[source-stripe-capital-api-integration]] — separate custom email and delivery acknowledgment.
- [[source-stripe-api-capital-connect-financing-object]] — offer lifecycle.
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — mark delivered API.

## Raw Sources

- [[raw/stripe-capital-testing-2026-11-07|Stripe — Test Capital for Platforms, captured November 7, 2026]]
