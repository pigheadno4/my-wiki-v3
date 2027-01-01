---
title: "Use managed payout schedules | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/managed-payouts/use-managed-payouts"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/managed-payouts/use-managed-payouts/2026-12-27.md"
  - "adyen/docs/platforms/managed-payouts/use-managed-payouts/2026-09-15.md"
tags: [adyen, platforms, managed-payouts, payout-schedules, balance-accounts, configuration-api]
---

## Overview

After configuration with an Adyen contact, platforms can apply managed payout schedules to users’ balance accounts. Each schedule covers one location and currency. Each account allows one schedule per currency. Managed schedules specify estimated arrival times. Schedule creation confirms configuration only (2026-12-27, lines 21–49, 374–384, 875–901, 915).

## Key takeaways

The Configuration API credential needs the Bank Scheduled Payouts Merchant Role. Customer Area operators need Balance platform base role and Configure scheduled payouts. Subscribe to Configuration and Scheduled payout webhooks. The user needs sendToTransferInstrument (lines 35–42).

Automatic application requires enablement through Adyen and a new balance account. Both account and transfer instrument must match the schedule’s currency and location, with any Eurozone instrument location allowed for EUR. Even new accounts associated with existing legal entities require Customer Area or Configuration API application. Further eligibility checks and pending retries appear at lines 390–423.

Retrieve platform schedule IDs by GET. Applying a schedule by POST requires balancePlatformPayoutScheduleId and transferInstrumentId. Omitted optional fields inherit schedule defaults (lines 55–61, 254–255, 519–526).

Balance account timeZone or salesDayClosingTime changes may proceed within the schedule’s maximum closing time. Incompatible changes require prior schedule deletion. Deactivation is insufficient (lines 1836–1845).

Use Customer Area Deactivate to pause an applied schedule. The API prose says PATCH but its examples invoke deletion. Contact Adyen to deactivate or delete a platform schedule (lines 1452–1503, 1640–1693, 1830).

> [!warning] Contradiction
> Conflict. The 2026-09-15 testing table said every active managed payout schedule blocked a balance account timeZone change and required schedule deletion first (line 660). The 2026-12-27 guide accepts timeZone and salesDayClosingTime changes that keep closing time within the schedule’s maximum, even while active. A change exceeding that maximum requires prior schedule deletion. Deactivation is insufficient. The T+1 test uses an active EUR Accelerated AM schedule with salesDayClosingTime already set to 00:00. Changing timeZone from Europe/Amsterdam to America/Los_Angeles moves the closing time past the maximum. The expected response is HTTP 422 with error 30_021 and invalidFields naming timeZone (lines 1836, 1843–1845).
>
> The 2026-09-15 automatic application checklist explicitly required the transfer instrument to pass all verification checks (lines 230–243). The 2026-12-27 checklist omits that item but retains instrument eligibility, the user capability and references to a verified bank account (lines 42, 411–434). This does not establish a verification waiver. Both captures require a new balance account and matching account and instrument currency and location, allow Eurozone instruments for EUR and exclude accounts associated with existing legal entities from automatic application (2026-09-15 lines 209–211, 234–241 and 2026-12-27 lines 390–392, 415–421). Both describe pending application and retry after account or instrument updates, yet their US schedule and Canadian instrument test expects automatic failure notification or API HTTP 422 (2026-09-15 lines 240–243, 661 and 2026-12-27 lines 421–423, 1846).
>
> The 2026-09-15 instructions for temporarily deactivating a managed payout schedule applied to a balance account said PATCH but showed the same DELETE as schedule deletion, with HTTP 204 for both (lines 585–649). The 2026-12-27 examples repeat that conflict across curl and SDKs (lines 1467–1640, 1657–1830). DELETE /balanceAccounts/{balanceAccountId}/payoutSchedules/{id} targets the applied schedule and is unsafe as a pause instruction. Both guides distinguish Customer Area Deactivate from Remove and direct platforms to their Adyen contact for platform-level schedule deactivation or deletion (2026-09-15 lines 585–598, 618–631 and 2026-12-27 lines 1452–1465, 1642–1655).
>
> The 2026-10-18 summary of the September capture overstated validation failure across banking rails. Both guides explicitly describe a currency and bank-country validation error in the Customer Area. The automatic and API rail branches describe available fallbacks without specifying a general error when no alternative rail exists (2026-09-15 lines 249–257, 322–331, 398–404 and 2026-12-27 lines 429–437, 502–511, 867–873).
>
> The 2026-09-15 curl update supplied both amount limits, description, monthly frequency and day 20 (lines 516–557). On 2026-12-27 curl, Python and Ruby still supply all five fields. Java, PHP, C#, JavaScript, Go and TypeScript supply only monthly frequency. Omitted PATCH fields remain unchanged (lines 1166–1168, 1184–1210, 1232–1238, 1256–1263, 1294–1301, 1322–1329, 1347–1355, 1368–1378, 1391–1401, 1417–1424).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] for Platforms guide explains how to view, apply, inspect, update, deactivate and delete **managed payout schedules** after configuring them with an Adyen contact. Schedules are configured on a balance platform and applied to users' balance accounts through Customer Area or the Configuration API; automatic application to qualifying new accounts is a separate path. A configured schedule or successful configuration response is not proof that a payout ran or that a beneficiary bank received funds. See [[adyen-platforms]] and [[source-adyen-docs-platforms-managed-payouts]] for the product overview.

### Key takeaways · 2026-09-15

- **Access, eligibility and settlement boundary.** Configuration API credentials require the **Bank Scheduled Payouts Merchant Role**; Customer Area users need Balance platform base and Configure scheduled payouts roles. The page calls for Configuration and Scheduled payout webhooks, and the user needs `sendToTransferInstrument`. A balance account can have only **one payout schedule per currency**, and each schedule covers one location and currency. Managed payouts do not change settlement timing for pass-through payments or sales-day payouts with a **T+7-or-longer** settlement delay; those payments settle on their indicated timing and pay out once settled. These conditions do not prove current regional/currency/account availability. [Raw: Requirements, lines 27–47]
- **Apply and verify a schedule.** GET `/balancePlatforms/{balancePlatformId}/payoutSchedules` lists configured schedules and IDs. Applying one to a user balance account can use Customer Area, POST `/balanceAccounts/{balanceAccountId}/payoutSchedules`, or Adyen-contact-enabled automatic application for qualifying **new** balance accounts. The API request requires `balancePlatformPayoutScheduleId` and `transferInstrumentId`; omitted optional fields inherit schedule defaults. Automatic application cannot be used for balance accounts associated with **existing legal entities**. Under **automatic application**, the account, schedule, transfer instrument, country, currency and verification prerequisite checks can leave application **pending**; Adyen retries that automatic application after balance-account or transfer-instrument updates. Manual Customer Area and Configuration API cutoff or rail validation instead follows the fallback-or-error behavior below. A created-schedule webhook or HTTP 200 indicates configuration, not payout initiation or bank credit. [Raw: lines 49–74, 193–243, 333–406]
- **Cutoff and bank-rail outcomes are conditional.** Application is checked against the user's sales-day closing time and transfer-instrument reachability. Where another daily window or banking rail is available, Adyen describes a fallback that retains the same settlement delay; where no viable schedule meets it, configuration fails validation. Customer Area can also redirect a supported currency/country combination to a custom schedule. The US T+1 9:00-to-13:30 and Australia NPP examples are regional illustrations, not universal arrival guarantees. Automatic-application failure has a dedicated webhook. [Raw: lines 245–257, 318–331, 394–406]
- **Update and effects.** PATCH `/balanceAccounts/{balanceAccountId}/payoutSchedules/{id}` changes only supplied settings; allowed frequency values are constrained by the applied schedule. For a monthly date on a weekend, the page says initiation moves to the next business day; for a missing 29th–31st it moves to the month's last day. `minPayoutAmount`, `maxPayoutAmount` and `retainedAmount` constrain available payout behavior; higher transfer priority incurs higher fees in the Customer Area flow. The testing table says an active managed schedule blocks a balance-account `timeZone` change until the schedule is deleted, with an expected HTTP 422/error `30_021`. The page does not define refund, payout-return or retry outcome handling. [Raw: lines 290–316, 499–560, 651–661]
- **Deactivate/delete ambiguity.** The balance-account deactivation section says to make a **PATCH** request but its example uses **DELETE** on the same path shown under deletion; both examples say HTTP 204. Platform-level deactivation or deletion requires contacting Adyen. Because the raw does not resolve the balance-account endpoint/action distinction, verify the current Configuration API contract before using these examples. [Raw: lines 585–649]

> [!warning] Contradiction
> This guide's account-schedule deactivation step says PATCH, but its example uses DELETE and says HTTP 204 (guide raw lines 600–616). Its deletion section also uses DELETE and HTTP 204 (guide raw lines 633–649). The 2026-11-02-captured [[source-adyen-api-explorer-balanceplatform-latest-delete-balanceaccounts-balanceaccountid-payoutschedules-id|Balance Platform API v2 DELETE reference]] identifies that account-level DELETE as deletion (API raw lines 5–23). The captured deactivation example remains unresolved; do not use DELETE as a safe deactivation instruction.

### Detail locators · 2026-09-15

- Raw `Requirements` (lines 27–47): roles, webhook/capability conditions, schedule count/location/currency and settlement timing exception.
- Raw `View managed payout schedules for your balance platform` (lines 49–191): GET IDs, filter fields and test-only examples; sample ETAs/defaults are not guarantees.
- Raw `Apply a payout schedule to a balance account` (lines 193–432): automatic, Customer Area and Configuration API routes, pending/retry conditions, fallback/validation behavior and configuration webhooks.
- Raw `View` and `Update` (lines 434–583): applied-schedule inspection, patchable fields, business-day rules and HTTP 200 response.
- Raw `Deactivate`, `Delete` and `Testing` (lines 585–691): action ambiguity, platform-contact route, timezone-change restriction and test-only bank data. The test-bank table is not a live availability list.

### Related · 2026-09-15

- [[adyen-platforms]] — platform/user balance-account context
- [[source-adyen-docs-platforms-managed-payouts]] — managed-payout product schedule overview
- [[source-adyen-docs-platforms-manage-transfer-instruments]] — transfer-instrument context

## Raw Sources

- [[raw/adyen/docs/platforms/managed-payouts/use-managed-payouts/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/managed-payouts/use-managed-payouts/2026-09-15|Adyen use managed payouts — collected 2026-09-15]]
