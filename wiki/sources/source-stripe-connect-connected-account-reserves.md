---
title: "November 2026 connected-account reserves"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/connected-account-reserves"
raw_files:
  - "stripe-connect-connected-account-reserves-2026-12-29.md"
  - "stripe-connect-connected-account-reserves-2026-11-07.md"
tags: [stripe, connect, reserves, radar, balance-transactions]
---

## December 29, 2026 · Set reserves on your connected accounts

A Stripe Connect platform can temporarily withhold connected-account funds from payouts to cover refunds and disputes. The December 29, 2026 guide specifies Radar Plus or Radar Pro for Dashboard setup and labels the Reserves API private preview.

- Choose a single hold, a fixed plan for a common release date or a rolling plan for a window after each charge. Consider the account’s ability to operate and explain the reserve policy in your Terms of Service. Each hold is capped at 180 days from creation.
- A refund or dispute on the associated transaction automatically releases the hold only if the amount equals or exceeds it. Smaller amounts debit the connected account’s balance and can make it negative. Release the hold manually to avoid waiting for its scheduled release.

> [!warning] Contradiction
> The December 29 Connect guide says permanently disabling a plan immediately releases all associated holds and offers no pause (line 135). The earlier Disable a ReservePlan reference described asynchronous release and showed `disabling` in a non-live `2026-10-28.endive` example. The evidence does not establish when release completes.

On November 7, 2026, the guide recommended fixed plans for recurring refund windows and rolling plans for a shared fraud-review or probation deadline. On December 29, 2026, it recommends rolling for the former and fixed for the latter (November lines 28, 33–34, December lines 34, 39–40). December adds Dashboard tier guidance, explicitly labels the API private preview and corrects `ReleaseHold` and `ReleasePlan` to `ReserveHold` and `ReservePlan` for manual association (November lines 9–20, 86–98, December lines 9–28, 92–104). The 180-day cap and release rules remain unchanged (November lines 109–125, December lines 115–131).

Evidence — [[raw/stripe-connect-connected-account-reserves-2026-12-29|Set reserves on your connected accounts, December 29]] · December 29, 2026 lines 11–28, 34–40, 71–75, 88–104 and 115–135.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 connected-account reserves

The November 7, 2026 [[stripe|Stripe]] guide describes platform-created Radar reserves that withhold a portion of a connected account's payments balance to cover refunds and disputes. The connected balance reports those reserves under `risk_reserved`. The guide says release makes funds available for the next payout and limits each hold to 180 days. This workflow has a separate scope from [[source-stripe-connect-account-balances#Platform reserves and collection|platform deficit reserves]] (raw lines 5–22).

### Holds, releases and balance transactions

Use a ReserveHold for a specific amount. A manual ReserveRelease can release all or part of the amount, and funds cannot be added to an existing hold. Creating the hold debits the payments balance as `reserved_funds` and credits `risk_reserved` as `reserve_hold`. A release debits `risk_reserved` as `reserve_release` and credits the payments balance as `reserved_funds` (raw lines 86–107). The association sentence at raw line 98 names `ReleaseHold` and `ReleasePlan`, while the API section defines ReserveHold, ReservePlan and ReserveRelease. Use the exact operation references for association inputs.

A hold releases automatically at its scheduled release, 180 days after creation, or when a refund or dispute on its associated transaction equals or exceeds the hold. The guide sets `scheduled_release` to the first midnight UTC after `release_after`. Smaller refunds or disputes debit the connected balance and do not trigger an automatic release, potentially leaving that balance negative. The guide describes manual release as the alternative to waiting for the scheduled release in this case (raw lines 109–125).

### Plan changes and disable timing

A fixed plan holds a percentage per charge and uses a specified release date. Updating the plan's fixed date updates its associated holds. A rolling plan releases each hold relative to the associated charge, and changing the rolling duration only affects future holds. The 180-day ceiling still applies to the scheduled release (raw lines 17–22 and 121–125).

> [!warning] Contradiction
> The guide says irreversible plan disable immediately releases all associated holds and offers no temporary pause (guide raw lines 127–129). The separate [[source-stripe-api-reserve-plan-disable#Overview|Disable a ReservePlan reference]] says holds release asynchronously. Its non-live `2026-10-28.endive` fixture shows `disabling` (Disable API raw lines 7–19 and 26–40). The captures leave the actual release completion timing unresolved.

## Related Pages

- [[stripe-reserves#Reserve Hold]] and [[stripe-reserves#Reserve Plan]] — Reserve objects, operations and dated scope.
- [[source-stripe-connect-account-balances#Platform reserves and collection]] — Separate platform liability balance and collection behavior.
- [[source-stripe-api-reserve-plan-disable#Example scope]] — Disable endpoint and intermediate fixture.

## Raw Sources

- [[raw/stripe-connect-connected-account-reserves-2026-12-29|December 29, 2026 · Set reserves on your connected accounts]]

- [[raw/stripe-connect-connected-account-reserves-2026-11-07|Connected-account reserves guide, captured 2026-11-07]]
