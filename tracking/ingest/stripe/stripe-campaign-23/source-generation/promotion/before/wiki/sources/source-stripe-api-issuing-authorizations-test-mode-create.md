---
title: "Stripe Issuing — Create a test-mode authorization"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/authorizations/test_mode_create"
raw_files:
  - "stripe-api-issuing-authorizations-test-mode-create-2026-11-07.md"
tags: [stripe, issuing, authorizations, api, test-mode]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/test_helpers/issuing/authorizations` for creating a test-mode Issuing Authorization. Supply a Card ID. The helper returns an Authorization (raw lines 5–17, 68–71 and 131–133).

## Amount and test inputs

- Optional `amount` is the total to attempt to authorize, in the smallest unit of `currency`. The separate `merchant_amount` uses the smallest unit of `merchant_currency`. The two currency fields default to the Card currency when omitted (raw lines 73–77, 97–98 and 109–113).
- `is_amount_controllable=true` concerns the amount to hold at approval. The parameter links to the [[source-stripe-api-issuing-authorizations-approve|deprecated Approve endpoint's amount field]]. The Create `amount` is a separate input for the total to attempt (raw lines 73–74 and 106–107).
- For simulated authorization method, wallet, merchant, network, verification, Fleet and fuel inputs, see raw lines 79–129. The parameter table gives `online` as the default authorization method.

> [!warning] Example and default
> The `2026-10-28.endive` example provides only a Card and an amount of 1,000. The non-live response shows `authorization_method=keyed_in` despite omitting that input. It also shows `approved=true` with `status=reversed` and no transactions. These example fields do not demonstrate a default, a transition sequence or a live hold (raw lines 9–38, 51–57 and 79–80).

- [[raw/stripe-changelog-2024-06-20-renames-fuel-attribute-authorization-object-2026-11-07]] — June 2024 archived fuel detail context and independently scoped helper.

## Related

- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — separate test capture action.
- [[source-stripe-api-issuing-authorizations-object]] — authorization fields and states.
- [[source-stripe-api-events-types#Selection and preview scope]] — v1 authorization event taxonomy.
- [[source-stripe-radar-issuing]] — issuer-side risk evaluation.
- [[stripe-issuing#Testing and shipping]] — Issuing test helpers.

## Raw Sources

- [[raw/stripe-api-issuing-authorizations-test-mode-create-2026-11-07|Create a test-mode Issuing Authorization, captured 2026-11-07]]
