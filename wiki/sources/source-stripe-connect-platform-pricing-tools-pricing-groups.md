---
title: "Connect platform pricing groups"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools/pricing-groups"
raw_files:
  - "stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md"
tags: [stripe, connect, pricing, accounts-v1]
---

## November 2026 Connect platform pricing groups

The November 7, 2026 [[stripe|Stripe]] guide uses pricing groups to assign another scheme to multiple connected accounts. An individual account has a separate override. A platform can create up to 50 groups across all schemes and 50 pricing schemes per product. Each scheme can apply to one or more eligible groups, with only one pricing scheme enabled for a connected account. In the Dashboard, create or reassign a group to a scheme, save and enable, then confirm. See [assignment and limits](../../raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md#L9-L29).

### Membership and readback

Dashboard CSV import uses `connected_account` and `account_group`. Validation returns the count of platform accounts omitted from the file. Import and API assignments take effect immediately according to the guide. CSV-import group counts in the UI can lag a few minutes, and CSV exports can lag changes by up to 24 hours. Export membership per scheme or across the platform. See [CSV input and timing](../../raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md#L31-L52) and [exports](../../raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md#L158-L162).

Use Accounts v1 for pricing-group API operations. The November 2026 guide says the Accounts v2 API does not support pricing groups. Obtain `acctgrp_...` from Dashboard and set `groups.payments_pricing` on Account Create or Update. The Create prose labels its link Create but sends readers to Update. The fixture itself addresses `/v1/accounts`. An eligible account without a specific group is assigned to the default group. Expand `groups` to read membership. A `null` `payments_pricing` value indicates an individual override. See [API assignment and lookup](../../raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md#L54-L134).

### Unassign or delete a group

Unassigning sends the group and its members to the default scheme while retaining the group for reassignment. Deleting a group is Dashboard-only and moves its members to the default scheme’s group. Calls that still reference the deleted ID can break. See [unassignment and deletion](../../raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md#L136-L156). The capture shows no actual membership change, invoice fee or runtime error.

## Related Pages

- [[source-stripe-connect-platform-pricing-tools#November 2026 Connect Platform Pricing Tool|Platform Pricing Tool eligibility]]
- [[source-stripe-api-accounts-object#October 2024 Acacia Account pricing groups|Historical Accounts v1 pricing groups field]]

## Raw Sources

- [[raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07|Create pricing groups (2026-11-07)]]
