---
title: "Adyen Docs: Tipping from the terminal"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/tipping/tipping-from-terminal"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/tipping/tipping-from-terminal/2026-12-27.md"
  - "adyen/docs/point-of-sale/tipping/tipping-from-terminal/2026-09-15.md"
tags: [adyen, point-of-sale, terminal-api, tipping, gratuity]
---

## Overview

The 2026-12-27 Adyen guide covers shopper tipping during a Terminal API payment on Adyen-provided terminals. It excludes unattended terminals and requires standard webhooks. Staff display notifications are optional. The merchant POS uses AskGratuity for either a tip or a total prompt (lines 21–38, 537–561).

## Key takeaways

The default tip prompt precedes card entry and needs no Adyen-side enablement. Support enables after-card prompting. The setup table also requests single tap, but the detailed steps make it optional to avoid a second contactless tap (lines 37, 42–67).

The merchant can configure direct entry or presets by currency in Customer Area or through Management API. The API permits four presets or three plus custom entry (lines 69–134). Support must enable total entry. Entering the purchase amount gives no tip even without a No tip button (lines 524–535).

The POS requests the original purchase amount. The terminal submits it plus any tip for authorization. On success, AuthorizedAmount includes the tip. Without a tip, TipAmount and the receipt gratuity are omitted (lines 555–573, 610–630).

Support can enable a high-tip warning for either mode on standalone or integrated terminals. The wiki finds equality at the threshold uncertain because the instructions say above the percentage but the example includes equality (lines 681–692).

> [!warning] Contradiction
> Conflict in both captures concerns the high-tip warning. The 2026-10-13 wiki summary of the 2026-09-15 guide overstated that reaching the configured percentage triggers the warning. The wiki finds that both guides say the tip must exceed a percentage of the original purchase, yet both 50% examples include a EUR 50 tip on EUR 100. Equality remains unresolved (2026-09-15 lines 562–571, 2026-12-27 lines 683–692). Both setup tables request single tap with after-card prompting, while both detailed procedures call single tap optional for contactless payments (2026-09-15 lines 35, 54–65, 2026-12-27 lines 37, 56–67).
>
> The 2026-09-15 prose described percentage plus calculated total and fixed tip alone, although its caption and Customer Area setting referred to calculated tip amounts. The 2026-12-27 prose now describes percentage, calculated tip amount or both, consistent with the caption and setting (2026-09-15 lines 69–75, 102–105, 2026-12-27 lines 71–77, 104–107). Both allow a total equal to the purchase. December expressly explains how to decline a tip when there is no No tip button (2026-09-15 lines 401–410, 2026-12-27 lines 524–535).
>
> December groups Management API examples by SDK version and revises sample calls. The test v3 terminal PATCH, preset limits and purchase-plus-tip authorization flow remain unchanged (2026-09-15 lines 115–157, 159–399, 418–452, 489–509, 2026-12-27 lines 117–161, 163–522, 539–573, 610–630). These edits do not establish a deployment date or new terminal eligibility.

## Related

- [[adyen]] · [[adyen-terminal-api]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 terminal-tipping guide describes shopper entry of a tip on an Adyen-provided terminal in an integrated Terminal API payment. The terminal can ask for a tip amount, including predefined and custom choices, or ask the shopper for a total amount above the original purchase amount; the same Terminal API `AskGratuity` tender option triggers either flow. This is an authorization-time POS payment flow, not a separate post-authorization capture or payout instruction. [[adyen]] · [[adyen-terminal-api]]

### Key takeaways · 2026-09-15

- The guide requires a Terminal API integration with Adyen-provided payment terminals and standard webhooks; display notifications for staff are optional. It states support across terminal models except unattended terminals, subject to this dated page rather than present-day device or merchant eligibility.
- **Tip-amount mode:** The default prompt occurs before card entry and needs no Adyen-side enablement. A prompt after card entry needs Adyen Support enablement; optional single tap prevents an additional contactless tap after tip selection. A prompt with no configured presets lets the shopper enter a tip or decline to tip. Configured options can mix percentages, fixed amounts, and a custom amount.
- **Total-amount mode:** The terminal presents the original purchase amount and asks the shopper for a total at least equal to it; the difference is the tip. The guide calls this customary in Nordic countries/regions, not exclusive to them. Adyen Support must enable this mode.
- Customer Area or Management API can configure gratuities at company, merchant, store, or terminal level. The Management API PATCH uses a currency-qualified `gratuities` object; up to four predefined options, or three plus custom entry, are described. This page does not define configuration inheritance or override precedence. A separate linked guide covers per-payment POS overrides and was not read here.
- To initiate either mode, `PaymentRequest.PaymentTransaction.AmountsReq.RequestedAmount` is the **original purchase amount**, while `SaleData.SaleToAcquirerData` carries `AskGratuity` as Base64 JSON or form-style key/value. After the shopper responds, the terminal sends original purchase plus tip to Adyen. The `PaymentResponse` reports `TipAmount` when a tip was added and `AuthorizedAmount` as the total authorized amount; `AdditionalResponse` reports corresponding amounts in minor units. The example is an illustration, not a settlement or capture guarantee.
- An optional, Support-enabled high-tip warning can ask the shopper to confirm when the tip reaches a configured percentage of the **original purchase amount**. It applies to both tip-amount and total-amount modes and is described for standalone and integrated terminals. Staff can receive optional display-notification webhooks; a settlement report can be configured to include a gratuity column, without the page establishing payout timing or allocation.

### Detail locators · 2026-09-15

- **Scope, modes, and requirements:** raw lines 17–36. The regional custom is about total-entry presentation; terminal-model and webhook statements are snapshot requirements.
- **Before/after card and direct tip entry:** “Ask for a tip amount” and its timing sections, lines 38–71. Support enables after-card mode; single tap is optional.
- **Presets and configuration:** Customer Area lines 79–109; Management API lines 111–132. The API example begins at line 134 and uses a test `/v3/terminals/{terminalId}/terminalSettings` endpoint; the page also links API Explorer “latest” and shows SDK examples with their own versions. Confirm current API schema and account-level setting behavior before implementing. Percentages use the transaction amount; API fixed tip examples use minor units.
- **Total entry:** “Ask for a total amount,” lines 401–410. Total must be at least the original purchase; Support enablement is a condition.
- **Payment amount and response:** “Make a payment,” lines 416–509. Raw has the required message-header fields and `SaleToAcquirerData` formats at lines 420–452, then the original-plus-tip platform request and response fields at lines 489–509. `AdditionalResponse` format follows the request encoding. The EUR 142.50/10% example at lines 454–546 is illustrative.
- **Staff, reporting, and warning:** lines 548–571. Display notifications are webhooks; settlement-report gratuity column is a reporting option; Support enables the threshold warning.

### Related · 2026-09-15

- [[adyen-terminal-api]] — Terminal API request and response context
- [[adyen-payment-capture]] — separate online capture concept; this guide describes tip inclusion in the POS authorization amount

### Related raw API references · 2026-09-15

Linked tender-option, payment, per-payment override, standard/display-webhook, settlement-report, currency-code, and Management API Explorer pages are navigation only; they were not read for this entry.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/tipping/tipping-from-terminal/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/tipping/tipping-from-terminal/2026-09-15|Adyen Tipping from the terminal, fetched 2026-09-15]]
