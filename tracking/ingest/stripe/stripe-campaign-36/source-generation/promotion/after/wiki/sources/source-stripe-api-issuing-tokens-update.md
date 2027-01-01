---
title: "Stripe Issuing — Update a token status"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/tokens/update"
raw_files:
  - "stripe-api-issuing-tokens-update-2026-11-07.md"
tags: [stripe, issuing, tokens, wallets, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/tokens/{id}` to attempt a status change on an existing Issuing Token. Supply a Token ID and target `status`. The Returns section says the endpoint returns an updated Token for a valid identifier (raw lines 5–16 and 36–55).

## Target states

| Target | Payment effect |
| --- | --- |
| `active` | Provisioned and usable for payments. |
| `suspended` | Temporarily unusable for payments. |
| `deleted` | Terminal and no longer usable for payments. |

`requested` is a state of the [[source-stripe-api-issuing-tokens-object#Usage status|Token object]] and is absent from the Update parameter's values. The endpoint description does not promise a particular transition from every prior state or specify network propagation timing (Update raw lines 41–51 and Token object capture lines 63–76).

The `2026-10-28.endive` request example sets `status=suspended`. Its non-live response shows a suspended Visa/Apple Pay token. The example does not demonstrate a live network confirmation (raw lines 9–34).

- [[source-stripe-issuing-controls-token-management]] — November 2026 Stripe guide — Token management.

## Related

- [[source-stripe-api-issuing-tokens]] — issuer token management and event map.
- [[stripe-issuing#Wallet tokens]] — wallet token lifecycle.

## Raw Sources

- [[raw/stripe-api-issuing-tokens-update-2026-11-07|Update an Issuing Token status, captured 2026-11-07]]
