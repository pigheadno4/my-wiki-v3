---
title: "Stripe — API rate limits, concurrency and read allocations"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/rate-limits"
raw_files:
  - "stripe-rate-limits-2026-12-29.md"
  - "stripe-rate-limits-2026-11-07.md"
tags: [stripe, api-operations]
---

## December 29, 2026 · Rate limits

Choose Stripe API request limits by operation, API version and environment. The December 29, 2026 guide lists 20 account creations per second for `Accounts v2` in both environments and 30 live or 5 in a sandbox for `Accounts v1`.

- The payouts row covers `Payouts v1`, `OutboundPayments v2` and `PayoutIntents v2`, with 15 create requests per second and 30 concurrent requests per business.
- Claimable sandbox creation limits apply separately by app distribution channel. `testing` allows 2 per minute and 5 per hour, while `public` allows 4 per minute and 50 per hour.

On November 7, 2026, Stripe grouped `Accounts v1` and `Accounts v2` at 30 creations per second live and 5 in a sandbox and listed only the Payouts API in the payouts row (L30–37). On December 29, 2026, it retained the v1 limits, listed 20 creations per second in both environments for v2, explicitly included two v2 payout operations under the unchanged payout limits and added claimable sandbox limits by channel (L26–31).

Evidence — [[raw/stripe-rate-limits-2026-12-29|Rate limits, December 29]] · Rate limits, L15–31. Concurrency limits and rate-limited responses, L35–55. Retry guidance and object lock timeouts, L67–89.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide documented Stripe API rate and concurrency maximums, how to diagnose and retry HTTP 429 responses, and separate read request allocations for accounts and Connect platforms.

## Key takeaways and detail locators

- The guide listed global maximums per account of 100 requests per second in live mode and 25 in a sandbox. Individual endpoints generally allowed 25 requests per second. Each named operation counted separately, with requests for different object IDs sharing the same operation’s limit. (L9–23)
- Resource limits included 1,000 updates per PaymentIntent per hour and, per subscription, 10 new invoices per minute, 20 per day and 200 quantity updates per hour. Connect account creation for Accounts v1 and v2 allowed 30 per second live and 5 in a sandbox. The table also covered Files, Payouts, Search and country- and industry-dependent Issuing card creation limits. (L24–37)
- Concurrency limits applied across the API. The global default for standard live traffic was 50 in-progress requests, with possible account and endpoint differences. Meter Events allowed one concurrent call per customer per meter. Stripe recommended confirming effective high-volume limits with Support and requesting large increases at least six weeks ahead. (L41–47, L132–134)
- For a `429`, the `Stripe-Rate-Limited-Reason` values `global-rate` and `endpoint-rate` indicated where to lower request frequency. `global-concurrency` and `endpoint-concurrency` indicated where to reduce simultaneous requests. `resource-specific` called for slowing requests across the affected resource’s endpoints. Stripe recommended exponential backoff with jitter and suggested client-side token buckets for broader traffic control. (L49–59, L73–77)
- A `429` without the limiting header was outside rate limiting and could indicate `lock_timeout`. Stripe did not process requests that timed out acquiring an object lock or assign them request IDs. SDK automatic retries covered lock-timeout `429`s but excluded rate-limited `429`s. The Ruby example set `Stripe.max_network_retries = 2`. Stripe recommended backoff and sequential mutations on the same object to reduce contention. (L61, L79–95)
- Stripe discouraged load testing against its sandbox because lower limits and mocked gateway calls could distort results. It recommended configurable API mocks with latency sampled from live calls as observed by the integration. (L97–101)
- The GET allocation averaged at most 500 reads per transaction over a rolling 30 days, with a minimum of 10,000 reads per account per month regardless of transaction count. Each connected account had its own allowance for reads it initiated. A platform using its secret API key or OAuth access tokens on behalf of connected accounts had a separate allowance of 500 reads per transaction across their aggregate transaction count. (L103–116)
- Writes had no allocation limit. Data, Reporting and Tax product endpoints were excluded from the allocation rules. These exemptions concerned allocations only and did not establish exemptions from request-rate limits. (L15–37, L118–124)

## Related

- [[stripe]]
- [[stripe-api-operations]]

## Raw Sources

- [[raw/stripe-rate-limits-2026-12-29|December 29, 2026 · Rate limits]]

- [[raw/stripe-rate-limits-2026-11-07|rate-limits · 2026-11-07]]
