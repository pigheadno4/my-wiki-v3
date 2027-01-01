---
title: "Adyen report time-zone setting"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/time-zone-setting"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/time-zone-setting/2026-12-27.md"
  - "adyen/docs/reporting/time-zone-setting/2026-09-15.md"
tags: [adyen, reporting, time-zone, report-generation, settlement]
---

## Overview

Adyen requires an account time zone because time zones affect report coverage. View Timezone under Settings > Account settings > General in the Customer Area. Scheduled periods depend on interval length and the report’s fixed or inherited time zone. Company and merchant account settings can differ (2026-12-27, lines 19–23 and 56–60).

## Key takeaways

In the test Customer Area, a user with the Merchant admin role can edit Timezone, select a zone and save. A message confirms the test change. For live, ask Support to make the change and provide the merchant account name and desired zone. Test changes do not affect live (2026-12-27, lines 27–42).

Existing reports remain unchanged. To address possible gaps or overlaps, generate, download and save reports before the change. Afterwards, generate and download the same reports, merge corresponding versions and remove duplicates (lines 44–50).

Scheduled Settlement details reports are generated before 06:00 account time. If automatic generation at payable batch closure is configured, expect generation within three hours after closure. View closing settings from the company account under Balances > Payout schedule (lines 62–71). Finance and Balance Platform reports have specific CET or sales-day closing schedules (lines 75–92).

> [!info] Documentation changes
> The 2026-09-15 guide directed readers to ask Support for an account time zone change without distinguishing test from live (lines 25–32). The wiki summary ingested on 2026-10-16 presented that process generally (line 19). Reading it as a Support-only requirement for both environments would overstate the September evidence, which did not establish whether test self-service was available. The 2026-12-27 guide explicitly permits Merchant admin users to make the change in the test Customer Area and directs live users to give Support the merchant account name and requested zone. A test change leaves live unchanged (lines 25–42). Both captures preserve existing reports, warn of gaps or overlaps and prescribe saving, regenerating, merging and deduplicating reports (2026-09-15, lines 27–32 and 2026-12-27, lines 44–50). Scheduled period rules, payable batch triggers and generation times remain unchanged (2026-09-15, lines 34–74 and 2026-12-27, lines 52–92).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's report time-zone guide explains how time zones determine the start and end of report data periods and how scheduled or event-triggered report generation is timed. It is a reporting-window and generation-timing guide, not evidence of a payment's capture, settlement, payout or bank arrival.

### Key takeaways · 2026-09-15

- The account's configured **Timezone** is visible in Customer Area under **Settings > Account settings > General**. For scheduled reports, the interval length and report time zone determine period start/end; a report type may use a fixed time zone or inherit the account setting. Company and merchant accounts can have different time zones, so their report periods can differ. This guide does not say that a setting change rewrites transaction date fields or payment events.
- Changing the account time zone does **not** change reports already generated and may initially create a gap or overlap. Adyen instructs merchants to generate/download/save old reports, ask Support to change the account setting, generate/download reports again, then merge corresponding old/new reports and remove duplicates. The page gives this Support process, not a self-service role or proof the change has propagated to any specific report.
- The Settlement details report can be event-triggered by payable-batch closure. If automatic generation is configured at closure, Adyen says to expect it within three hours after close; view account-specific payable-batch closing settings from the **company account** under **Balances > Payout schedule**. A scheduled daily/weekly/monthly Settlement details report instead has a before-06:00 generation row in the account time zone. Generation timing is not payout execution timing.
- The table contains report-specific exceptions: Daily and Monthly finance reports have a before-10:00 **CET** generation row, while Received payment details, Payment accounting, External settlement detail and scheduled Settlement details use before-06:00 in the account time zone. Balance Platform reports have their own CET or latest-sales-day-closing schedules; consult each table row rather than applying one account-time-zone rule to every report.
- The page describes when reports are generated, not the meaning of each report's Creation Date, settlement date, booking date or sales-day field. Use each report's field definitions and account scope when aggregating or reconciling.

### Detail locators · 2026-09-15

- Opening and `## Your account time zone setting` — data-period boundaries and Customer Area location of account Timezone.
- `### Changing your time zone setting` — existing reports stay unchanged; gap/overlap risk; save, Support change, regenerate, merge and deduplicate steps.
- `### Scheduled reports` — interval length, fixed-versus-inherited report time zone and company/merchant account difference.
- `### Event-Triggered Reports (Settlement details report)` — payable-batch-close trigger, company-account Payout schedule location and within-three-hours expectation.
- Generation-time table under the event-triggered section — per-report account-zone versus CET rows and Balance Platform exceptions. These rows concern report creation time, not underlying transaction-field semantics or bank receipt.

### Related · 2026-09-15

- Company: [[adyen]]
- Reporting concept: [[adyen-reporting]]

## Raw Sources

- [[raw/adyen/docs/reporting/time-zone-setting/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/time-zone-setting/2026-09-15|2026-09-15 Adyen report time-zone guide]]
