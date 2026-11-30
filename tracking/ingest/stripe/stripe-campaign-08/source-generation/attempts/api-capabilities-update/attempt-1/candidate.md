---
title: "Stripe API: Update an Account Capability"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/capabilities/update"
raw_files:
  - "stripe-api-capabilities-update-2026-11-07.md"
tags: [stripe, connect, accounts, capabilities, onboarding]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/accounts/{account_id}/capabilities/{id}` for updating an existing Account Capability. It requires the account and capability IDs and returns an [[source-stripe-api-capabilities-object|Account Capability object]] (raw lines 5–16 and 51–67).

## Request, removal, and onboarding

- `requested=true` requests a capability. Activation can take time. The response includes any activation requirements in `requirements` arrays (raw lines 60–61).
- `requested=false` removes a nonpermanent capability. Some capabilities are permanent once requested, and attempts to remove them return an error (raw line 63).
- `preview=true` assigns the preview onboarding policy to the capability (raw lines 57–58).

The secret-key cURL example uses API version `2026-10-28.endive` and requests `card_payments`. The example returns `requested: true` with `status: inactive` (raw lines 9–49).

## Related

- [[source-stripe-api-capabilities|Account Capabilities overview]] for the v1 operation and event routes.
- [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update]] for the separate Account-level operation.
- [[source-stripe-api-accounts-object|Accounts v1 Account object]] for account-level charge and payout enablement.
- [[source-stripe-payment-method-connect-support|Connect payment-method support]] for method-specific eligibility and activation rules.

## Raw Sources

- [[raw/stripe-api-capabilities-update-2026-11-07|Update an Account Capability API, 2026-11-07]]
