---
title: "Stripe — Connected account filters"
type: source
date_ingested: 2026-12-31
original_format: webpage
tags: [stripe, stripe-connect-accounts]
canonical_url: "https://docs.stripe.com/connect/dashboard/filters"
raw_files:
  - "stripe-connect-dashboard-filters-2026-12-29.md"
  - "stripe-connect-dashboard-filters-2026-11-07.md"
---

## December 29, 2026 · Connected account filters

Stripe’s December 29, 2026 guide shows Connect platforms how to find connected accounts that completed onboarding but still have requirements due, or that are restricted or soon to be restricted and have a payment balance above $1. The examples combine filters on the Dashboard’s Connected accounts page.

- **Complete** means the account submitted its application and `details_submitted` is `true`. Use the Accounts v1 API to retrieve that field for both v1 and v2 `Account` objects. Requirements can still be due (lines 42, 52 and 72).
- Some filters depend on enabled features. Only organizations can use **Platform**. **Risk**, **Rule**, **Rule currently matched** and **Rule currently matched on** require Radar (lines 13, 46 and 57–60).
- Payment balance and processed volume appear in the platform’s default currency. Accounts with full Stripe Dashboard access show unavailable volume unless platform controls are enabled. Volume filters always exclude accounts with unavailable volume. Use **Platform controls** to identify them (lines 43, 47 and 66).

On November 7, 2026, the onboarding example paired `Onboarding Status equals true` with `Capability status equals {currently_due}`. The balance example used the **Restricted Soon** tab and `Balance greater than $1` (lines 77–78). On December 29, 2026, the first example pairs `Onboarding status equals Complete` with `Requirement status equals Currently due`. The second selects `Account status equals Restricted or Restricted soon` and `Payment balance greater than $1` (lines 72–73). The revised instructions identify the requirement filter and explicitly select both restriction states. The threshold and onboarding definition stayed the same (November 7, lines 47 and 78, December 29, lines 42 and 73). The edits do not establish a Dashboard rollout or removal of the earlier controls.

Evidence — [[raw/stripe-connect-dashboard-filters-2026-12-29|Connected account filters, December 29]] · Connected account filters, lines 9–13. Connected account filter definitions, lines 15–66, especially 42–47, 52, 57–60 and 66. Filter combinations, lines 68–74.

## Related

[[stripe]] · [[stripe-connect-accounts]]

## Raw Sources

- [[raw/stripe-connect-dashboard-filters-2026-12-29|December 29, 2026 · Connected account filters]]

- [[raw/stripe-connect-dashboard-filters-2026-11-07|Previous November 7 capture for comparison]]

