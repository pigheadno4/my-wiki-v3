---
title: "Stripe — Test Capital for Platforms"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/testing"
raw_files:
  - "stripe-capital-testing-2026-12-29.md"
  - "stripe-capital-testing-2026-11-07.md"
tags: [stripe, capital, connect, sandbox, testing]
---

## December 29, 2026 · Testing Capital

Platforms that deliver their own Stripe Capital sandbox offers can mark an `undelivered` offer as `delivered` through the Dashboard or API before the connected account accesses it. Selecting **Delivered** at creation skips that step.

- Enable **Activate no-code integration** in the sandbox Connect Dashboard and create a test offer for an existing or generated connected account. Bank linking is optional. Stripe-sent test emails go to the authenticated user, automatically mark the offer delivered and require account claiming and verification for access (lines 13–59).
- Acceptance sets the offer to `accepted`. Dashboard approval simulates disbursement, followed by a `paid_out` `Financing` object and verified access to Active Financing reporting. Automatic offers are off by default and require separate activation through **Manage offers** in live mode (lines 63–84).

On November 7, 2026, the testing guide said an offer created `undelivered` could not be marked `delivered` during testing (line 39). On December 29, 2026, it documented Dashboard and API options for platforms delivering their own offers (line 39). Both captures require `delivered` for access and retain automatic marking through Stripe-sent test emails (lines 37–41 in both).

Evidence — [[raw/stripe-capital-testing-2026-12-29|Testing Capital, December 29]] · Enable email delivery and offer access, lines 35–41

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-capital-testing-2026-12-29|December 29, 2026 · Testing Capital]]

- [[raw/stripe-capital-testing-2026-11-07|Stripe — Test Capital for Platforms, captured November 7, 2026]]
