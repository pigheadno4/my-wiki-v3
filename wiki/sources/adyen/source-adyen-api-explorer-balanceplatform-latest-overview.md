---
title: "Adyen Configuration API v2 overview"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/balanceplatform/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/balanceplatform/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/balanceplatform/latest/overview/2026-09-15.md"
tags: [adyen, configuration-api, balance-platform, api-reference]
---

## Overview

The 2026-12-27 Configuration API v2 overview describes managing a balance platform and creating account holders, balance accounts, cards and business accounts. Its endpoint directory lists methods, paths and summaries. It lists no dedicated business-account endpoint despite naming business accounts in the introduction (lines 5–7 and 35–136).

## Key takeaways

The API caller must send an API key in the X-API-Key header on every request. The authentication section links to the test Customer Area. For live requests, generate a key in the live Customer Area (2026-12-27, lines 9–18 and 28–30).

Endpoint URLs use a vXX version suffix. The listed TEST server is https://balanceplatform-api-test.adyen.com/bcl/v2 and the live instructions specify https://balanceplatform-api-live.adyen.com/bcl/v2. The TEST accountHolders URL is an example (lines 20–33).

For execution history, distinguish the balance account’s managed payout schedule route under payoutSchedules from its custom payout schedule route under sweeps (lines 94–99 and 104). Lines 40–92 cover core resources, payment instruments, registered devices and transaction rules. Lines 100–136 also cover recurring top-ups, transfer limits, webhook settings, mandates, authorized card users and SCA routes.

> [!info] Documentation changes
> On 2026-09-15, the authentication instructions linked separate platform and marketplace guides and directed Issuing integrations to the Balance Platform Customer Area. For live keys they distinguished Adyen for Platforms’ live Customer Area from Issuing’s live Balance Platform Customer Area (lines 9–20 and 30–32). The 2026-10-30 wiki summary’s generic reference to a live Customer Area key obscured that Issuing distinction. On 2026-12-27, the overview links directly to the test and live Customer Areas without product-specific directions (lines 9–18 and 28–30). This does not establish that Issuing credentials migrated or that permissions changed.
>
> The 2026-12-27 directory adds GET /balanceAccounts/{balanceAccountId}/sweeps/{sweepId}/executions for viewing custom payout schedule executions (line 104). The 2026-09-15 directory listed sweep operations and managed payout schedule executions only in those respective groups (lines 49–53 and 96–106). The managed execution route remains separate (2026-12-27, line 99). All other method, path and summary rows match (2026-09-15, lines 42–137 and 2026-12-27, lines 40–136). Both captures retain the same v2 scope, API-key header, examples and TEST/LIVE bases (2026-09-15, lines 5–35 and 2026-12-27, lines 5–33). The added listing establishes no launch date or execution outcome.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Configuration API **v2** overview says the API manages a balance platform and can create account holders, balance accounts, cards and business accounts (raw line 7). Its endpoint table lists account-holder, balance-account and payment-instrument/card routes, but no business-account endpoint (raw lines 39–137). The `latest` documentation URL does not change the captured `/bcl/v2` contract. It is a route into operation references, not an operation-level schema. [[adyen]] [[adyen-platforms]] [[adyen-api-access]]

### Key takeaways · 2026-09-15

- Every Configuration API request needs an API key in `X-API-Key`; the key is generated in the relevant Customer Area. Platforms/marketplace setup and Issuing use different linked credential instructions. See raw lines 9–20.
- Versioning uses a `vXX` URL suffix. The listed TEST server is `https://balanceplatform-api-test.adyen.com/bcl/v2`; the text separately names the LIVE `https://balanceplatform-api-live.adyen.com/bcl/v2` base and a live Customer Area key. See lines 22–35.
- The endpoint table identifies routes by method, path and summary only. It includes account holders, balance accounts, platform, payment instruments/cards, grant offers/accounts, sweeps, payout schedules, transfer limits, webhooks, SCA devices/associations and more; these are distinct resource identities. It does not give request-body or property requiredness, response/error shapes, operation roles, lifecycle rules or execution outcomes. See lines 37–137.

### Detail locators · 2026-09-15

- General account-holder, balance-account, platform and grant routes: raw lines 39–65.
- Payment-instrument, card-data, PIN, transaction-rule and registered-device routes: raw lines 66–94.
- Payout schedules, recurring top-ups, transfer limits, webhook settings, mandates, authorized card users and SCA routes: raw lines 95–137. The `DELETE`, `PATCH`, `approve` and `initiate` labels are navigation, not evidence of exact side effects or completion.

### Related · 2026-09-15

- [[adyen-issuing]] — card-program context; operation-level issuing requirements live in its linked guides.
- [[adyen-business-accounts]] — separate financial-product context and eligibility boundaries.

## Raw Sources

- [[raw/adyen/api-explorer/balanceplatform/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/balanceplatform/latest/overview/2026-09-15|Configuration API v2 overview, captured 2026-09-15]]
