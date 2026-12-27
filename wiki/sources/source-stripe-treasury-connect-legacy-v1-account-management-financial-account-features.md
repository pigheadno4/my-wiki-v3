---
title: "Stripe — Treasury for platforms legacy v1 financial account features"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/financial-account-features"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-financial-account-features-2026-11-07.md"
tags: [stripe, treasury-financial-accounts]
---

## Overview

The November 7, 2026 guide described how platforms requested, monitored, removed and restricted features on connected accounts’ legacy v1 Treasury financial accounts. Stripe warned against building new v1 integrations and directed readers to Treasury for platforms v2 (L9–L19).

## Key takeaways and detail locators

- The guide said the Accounts v2 API did not support Treasury and Issuing workflows. For accounts created with Accounts v2, platforms could use Accounts v1 to manage the `treasury` and `card_issuing` capabilities (L13–L17).
- Connected accounts needed `transfers` requested or active before requesting `treasury`. The feature matrix required active `card_issuing` for card creation and active `treasury` for the other listed features. ACH inbound transfers, outbound payments and outbound transfers also required `us_bank_account_ach_payments` (L19–L39).
- `deposit_insurance` requested FDIC insurance eligibility. An active ABA address could receive ACH, wire or RTP credits and accept external bank debits. ACH inbound transfers funded the financial account by debiting an external US bank account. Both financial accounts needed `intra_stripe_flows` enabled for outbound payments over the `stripe` network (L32–L35).
- Same-day ACH was a limited private preview. Platforms could request access through treasury-support@stripe.com. Calls including same-day ACH parameters returned an error until access was granted. Each of the three listed flows required both its base `.ach` feature and its `.ach.same_day` feature, along with `treasury` and `us_bank_account_ach_payments` (L41–L53).
- Platforms could request features at creation or use `POST /v1/treasury/financial_accounts/:id/features` later. Setting a feature’s `requested` field to `false` removed it. A successful removal returned the updated Features object (L55–L83, L194–L205).
- Activation required a request and completion of connected-account onboarding verification. Card issuing could activate immediately. ABA activation was asynchronous and could remain `pending` with code `activating` for up to 30 minutes. Activation created the financial address and triggered `treasury.financial_account.features_status_updated` (L85–L110, L118–L151).
- The guide described an expanded account retrieval, but its curl example supplied `expand[]` and `supported_currencies[]` as body fields at the collection URL without an account ID or explicit GET. The example said the full ABA account number was returned only when expanded. It did not establish an unambiguous retrieval request (L153–L163, L174–L184).
- `GET /v1/treasury/financial_accounts/:id/features` distinguished `requested` from `status` and `status_details`. Pending could mean activation or outstanding verification. Restricted states included overdue requirements, rejection, platform restrictions, closure and other restrictions. The table mapped applicable resolutions to providing information, contacting Stripe or removing a restriction (L207–L221, L243–L254).
- Platforms could restrict inbound flows, outbound flows or both through `platform_restrictions`. Restrictions could affect only part of a feature. The table said inbound restrictions blocked ABA ACH credits but allowed inbound wires, while outbound restrictions blocked ABA debits. An ABA restriction at creation delayed address creation until lifted (L258–L267, L287–L289, L321–L341).
- The table mapped intra-Stripe restrictions to receiving or sending payments according to direction. Outbound restrictions disabled the listed ACH and US domestic wire outbound payments and transfers. The table listed neither direction as applicable to card issuing or deposit insurance (L329–L339).

> [!warning] Contradiction
> The outbound-only example kept `inbound_transfers.ach` active, but the accompanying prose called it restricted. The table attributed disabling it to inbound restrictions only. The subsequent ABA feature example named `inbound_flows` despite the preceding outbound-only example. The guide did not reconcile these examples (L275–L285, L299–L312, L333–L334).

- Stripe could restrict features for elevated fraud risk. For those interventions, the guide described a Connect Dashboard **Turn on** action that lifted the selected feature’s restriction across all financial accounts belonging to the affected connected account (L343–L370).
- A feature request could trigger `account.updated` with new requirements pending verification. `treasury.financial_account.features_status_updated` reflected changes to the active, pending or restricted feature lists. Because events could arrive twice or out of order, the guide advised comparing local state with the latest feature state before acting on a transition (L372–L379).

## Related

- [[stripe]]
- [[stripe-treasury-financial-accounts]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-financial-account-features-2026-11-07|treasury/connect/legacy/v1/account-management/financial-account-features · 2026-11-07]]
