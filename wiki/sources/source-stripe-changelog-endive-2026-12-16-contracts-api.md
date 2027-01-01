---
title: "Stripe — Adds the Contracts API for negotiated billing agreements"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-billing-contracts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-12-16/contracts-api"
raw_files:
  - "stripe-changelog-endive-2026-12-16-contracts-api-2026-12-29.md"
---

## December 29, 2026 · Adds the Contracts API for negotiated billing agreements

Stripe’s December 16, 2026 release note documents the Contracts API in public preview for `2026-12-16.preview`. An integration can combine recurring prices, scheduled fees and negotiated pricing overrides on one customer contract, then activate the draft to start billing.

- Only draft contracts can be deleted. Canceling an active contract prorates charges by default. Set `proration_behavior` to `none` to opt out. The contract reaches `ended` after its remaining billing completes.
- Request terms with `include`. If `terms.has_more` is `true`, use List contract terms to fetch the rest. Integrations can also list quantity changes and listen for contract and term events.
- Check the current API version in Workbench. Upgrade to the corresponding SDK release or, without an SDK, send `Stripe-Version: 2026-12-16.preview`. Upgrade webhook endpoint versions and test the integration, including Connect if used. The language-specific SDK instructions also describe completing the upgrade in Workbench and a 72-hour rollback window.

Evidence — [[raw/stripe-changelog-endive-2026-12-16-contracts-api-2026-12-29|Adds the Contracts API for negotiated billing agreements, December 29]] · What’s new, lines 9–17. Impact, line 21. Changes, lines 25–207, covers REST and SDK resources, methods, events and errors. Upgrade, lines 211–295, gives REST instructions and SDK versions by language.

## Related

[[stripe]] · [[stripe-billing-contracts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-12-16-contracts-api-2026-12-29|December 29, 2026 · Adds the Contracts API for negotiated billing agreements]]

