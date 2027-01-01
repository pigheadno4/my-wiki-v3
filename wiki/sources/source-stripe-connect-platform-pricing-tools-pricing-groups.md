---
title: "Connect platform pricing groups"
type: source
date_ingested: 2026-12-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools/pricing-groups"
raw_files:
  - "stripe-connect-platform-pricing-tools-pricing-groups-2026-12-29.md"
  - "stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07.md"
tags: [stripe, connect, pricing, accounts-v1]
---

## December 29, 2026 · Create pricing groups

When a platform adds a connected account with a pricing override to a group, Stripe removes the override and applies the group’s pricing scheme. Removing the account later does not restore the override.

- To preserve override rates, include them in the group’s scheme before adding the account. Those rates apply to every group member. For account-specific fees, use an individual override only where supported and when the platform pays Stripe fees. Standard Connect destination charges exclude individual overrides (Create pricing groups, 2026-12-29 line 9, Define a custom pricing strategy, 2026-12-29 line 56, and Platform pricing tool, 2026-12-29 line 37).
- A platform can create up to 50 groups across all schemes and 50 schemes per product. Only one scheme can be enabled per connected account. Use Dashboard CSV import or Accounts v1 for assignments. Accounts v2 does not support pricing groups.

On 2026-11-07, the guide described individual overrides and how to identify them but omitted the effect of adding an account with an override to a group (lines 9, 31–42, 117). On 2026-12-29, it explicitly documents automatic removal, no restoration and the group-wide effect of preserving rates (lines 40–44). The Create Account link now points to Create instead of Update. The `groups.payments_pricing` instruction and `/v1/accounts` creation endpoint are unchanged. Account and group ID edits are example changes (2026-11-07 lines 68–80, 91–110, 120–131 and 2026-12-29 lines 74–86, 97–116, 126–137).

Evidence — [[raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-12-29|Create pricing groups, December 29]] · 2026-12-29 lines 9–28 for scheme assignment and limits, 31–44 for timing and override removal, 60–123 for Accounts v1 assignment and lookup, 142–168 for unassignment, deletion and exports.

Related December 29 guidance — [[source-stripe-connect-platform-pricing-tools#December 29, 2026 · Platform pricing tool|Platform pricing tool]] · [[source-stripe-connect-platform-pricing-tools-pricing-schemes#December 29, 2026 · Define a custom pricing strategy|Define a custom pricing strategy]]

Related — [[stripe]] · [[stripe-connect-platform-pricing]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-12-29|December 29, 2026 · Create pricing groups]]

- [[raw/stripe-connect-platform-pricing-tools-pricing-groups-2026-11-07|Create pricing groups (2026-11-07)]]
