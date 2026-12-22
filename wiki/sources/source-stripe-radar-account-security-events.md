---
title: "Stripe — Radar account security event reporting"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/radar/account-security-events"
raw_files:
  - "stripe-radar-account-security-events-2026-11-07.md"
tags: [stripe, radar]
---

## Overview

The November 7, 2026 private-preview guide described how businesses could report security observations about their customers’ accounts to help Stripe assess account takeover risk. Creating an `AccountActivity` recorded the observation without returning a risk assessment or taking action on the account. The business decided how to respond.

## Key takeaways and detail locators

- Preview access was required. The registration example showed how to request access and did not establish approval. (L9–15, L158–168)
- The guide specified one server-side `POST /v2/signals/account_activities` per event using API version `2026-10-28.preview`. It instructed businesses to store the API key in an environment variable or secrets manager and grant `account_evaluations_write` when using a restricted key. (L23, L47–55)
- Each request required an existing Customer ID in `account_details.customer` or a v2 account ID with a customer configuration in `account_details.account`. The guide required the same ID across activities and an object in the same sandbox or live environment as the request. Entityless reporting through `account_details.data` was unsupported. (L21–22)
- Set `type` to the observed event. The matching object required `mfa_type` for `mfa_addition` and `mfa_removal`, or `credential_type` for `credential_change`. The guide listed supported values and instructed businesses never to send the password, API key or authentication code itself as event data. (L27–43)
- An account holder’s `account_takeover_report` and the business’s subsequent `account_takeover_confirmation`, if confirmed, required separate activities, each with `credential_type` in its matching object. Once the attempt was mitigated or ended, `account_takeover_mitigation` required no type-specific parameter and the guide explicitly excluded a matching object. (L34–36, L86–117)
- The optional ISO 8601 `occurred_at` recorded when the event happened. It defaulted to activity creation time. For sandbox verification, the guide recommended checking the returned activity’s type, identity and event details against the request. (L119–123)
- For `login_decision`, the required overall `status` was `allowed`, `blocked` or `restricted`. Each entry in the optional `login_decision.mfa_challenges` list required `mfa_type` and an individual status of `succeeded`, `failed` or `other`. The example showed an allowed login after a failed SMS challenge and a successful authenticator app challenge. (L125–156)

## Related

- [[stripe]]
- [[stripe-radar]]

## Raw Sources

- [[raw/stripe-radar-account-security-events-2026-11-07|radar/account-security-events · 2026-11-07]]
