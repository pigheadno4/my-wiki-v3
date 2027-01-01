---
title: "Stripe — Adds alternative requirements to the Accounts v2 API"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-10-28/alternative-requirements-accounts-v2-api"
raw_files:
  - "stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api-2026-12-29.md"
---

## December 29, 2026 · Adds alternative requirements to the Accounts v2 API

Stripe’s `2026-10-28.endive` release adds `requirements.alternatives` and `future_requirements.alternatives` to the Account returned by Accounts v2. Integrators can use these arrays to offer account holders the onboarding options available for their Account.

- Each alternative maps `original_entries` to `options`. Supply every entry in one option. Combining partial options is insufficient, and an entry shared with `original_entries` only needs to be supplied once.
- The original requirement and its capability restrictions remain in `requirements.entries` until you provide the original requirement to Stripe or complete an available alternative.
- For REST requests without an SDK, set `Stripe-Version: 2026-10-28.endive`. SDK users should upgrade to the corresponding SDK version. Upgrade webhook endpoint versions and test the integration, including Connect if applicable. The language-specific guides give a 72-hour rollback window after the Workbench upgrade.

Evidence — [[raw/stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api-2026-12-29|Adds alternative requirements to the Accounts v2 API, December 29]] · What’s new, lines 9–50, especially the example and completion rules at lines 46–50. Impact, line 54. Changes, lines 56–104. Upgrade, lines 106–194.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api-2026-12-29|December 29, 2026 · Adds alternative requirements to the Accounts v2 API]]

