---
title: "Adyen Management API v3: get company terminal settings"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/get/companies/(companyId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/get/companies/(companyId)/terminalSettings/2026-11-05.md"
tags: [adyen, management-api, terminal-management, terminal-settings]
---

## Overview

The 2026-12-27 Management API v3 reference documents GET /companies/{companyId}/terminalSettings on the TEST server. It returns company settings that apply unless overridden at merchant account, store or terminal level. The calling credential needs Management API—Terminal settings read or Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live requests are rate-limited without a numeric limit here (lines 5–29).

## Key takeaways

A 200 confirms the read. All top-level settings are optional. Company settings cannot establish effective device configuration or payment readiness. Only cellular-capable models support reading or updating connectivity.simcardStatus, and only at terminal level (lines 33–43, 39–213).

Hardware settings cover accessibility, maintenance intervals and sound levels. Android uses normal volume for all three sound categories (lines 54–65). Unlocking after inactivity requires a passcode only when screenLockEnabled is true and screenLockPin is set (lines 104–109).

Enabling DCC carries receipt and terms obligations. Contact Adyen before the first contactlessCurrency update for a compliance check. You are fully liable for losses from fraudulent or duplicate unreferenced refunds (lines 47–48, 114–115, 143–147).

See lines 154–182 for tipping, standalone, store-and-forward and surcharge conditions, lines 189–213 for Wi-Fi requirements, lines 216–313 for failures and lines 315–437 for the illustrative response.

> [!info] Documentation changes
> The 2026-11-06 wiki summary of the 2026-11-05 capture understated Android Wi-Fi requirements. Its four required profile fields accurately reflected the table markers, but those fields alone do not cover Android. Both captures mark hiddenSsid optional in the table while explicitly calling it mandatory for Android terminals in the description (2026-11-05 lines 172–192, 2026-12-27 lines 189–209). The requirement concerns specifying the setting, without requiring its value to be true. Both examples show false (2026-11-05 line 377, 2026-12-27 line 394).
>
> The company GET, TEST v3 server, credential roles, required path parameter and live rate-limit notice remain unchanged (both captures lines 5–34). December adds optional response fields for a second SIM APN, accessibility, maintenance interval and sound levels (2026-11-05 lines 41–45 and 53–56, 2026-12-27 lines 41–46 and 54–65). It adds screenLockEnabled, revises the PIN description from timeout to inactivity, and adds a preferred alternative payment method and receipt header styles (2026-11-05 lines 95–112, 2026-12-27 lines 104–125). It also adds conditional tip confirmation skipping and standalone reference and payment button settings (2026-11-05 lines 135–145, 2026-12-27 lines 148–162).
>
> The unreferenced refund warning remains addressed to you and does not allocate liability between a platform and a merchant (2026-11-05 line 134, 2026-12-27 line 147). The failure schemas and success example remain unchanged (2026-11-05 lines 199–420, 2026-12-27 lines 216–437). The expanded documentation establishes no rollout date or change in deployed terminal behavior.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

This 2026-11-05-captured Management API reference describes `GET /companies/{companyId}/terminalSettings`, a read of settings configured for the company account. These settings apply to its terminals unless overridden at merchant, store or individual-terminal level. The listed server is `https://management-test.adyen.com/v3`. The calling credential needs **Management API—Terminal settings read** or **Management API—Terminal settings read and write**; the reference additionally requires **Management API—Terminal settings Advanced read and write** for sensitive terminal settings. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-05

- The required string path parameter `companyId` identifies the company account. This GET reference specifies no query parameters or request body. Live requests are subject to rate limits, with no numeric limit stated here.
- A `200` reports configured terminal-settings fields, all optional at the top level in the response table. Their categories include receipts, connectivity, DCC, gratuities, hardware, kiosk/localization, MOTO, Terminal API (`nexo`), offline processing, passcodes, pay-at-table, payments, refunds, standalone mode, store-and-forward, surcharge, Tap to Pay, instructions, timeouts and Wi-Fi profiles. Optional parents do not make every nested property required; within optional `surcharge.configurations` entries, `brand` and `currencies` are marked required, and within optional Wi-Fi `profiles` entries, `authType`, `bssType`, `ssid` and `wsec` are marked required.
- Important scope and safety qualifications in the response field descriptions: `connectivity.simcardStatus` is terminal-level only for cellular-capable models; DCC enablement carries receipt/terms responsibility; a first `payment.contactlessCurrency` change requires contacting Adyen for a compliance check; unreferenced refunds create liability for fraudulent or duplicate losses. The `storeAndForward` description says `maxAmount`, `maxPayments` and `supportedCardTypes` must be configured in a request or inherited from a higher level; that is not a requirement to include them in this GET response.
- Tipping has at most four predefined options, or three plus a custom-tip option. `hardware.resetTotalsHour` and `restartHour` default to 06:00 in the terminal's timezone with a 0–23 range. Other limits and units, including MOTO/offline amounts, receipt logo, encryption-key passphrase, Wi-Fi and kiosk constraints, remain in the raw response table.
- The reference lists `400`, `401`, `403`, `422` and `500` failures. This GET readback does not change settings, prove lower-level effective values or on-device application, establish payment readiness, or execute any example receipt/refund/offline transaction. Example passcodes, network credentials and URLs are illustrative values.

### Detail locators · 2026-11-05

- Raw opening paragraphs, `## Servers` and `## Parameters > ### Path parameters`: scope, roles, rate-limit notice, TEST host and company ID.
- Raw `## Responses > ### 200 Success`, lines 39–88: receipt, connectivity, DCC, gratuity, hardware, kiosk and `nexo` settings; terminal-only SIM status and encryption-key constraints.
- Same response table, lines 89–155: offline, passcodes, pay-at-table, currency/compliance, receipts, refunds, standalone and store-and-forward conditions.
- Same response table, lines 156–196: surcharge nested required fields, Tap to Pay, timeouts and Wi-Fi profile constraints.
- Raw error sections, lines 199–296: HTTP failure classes and problem fields.
- Raw `## Response examples > ### 200 Success`, lines 298–419: illustrative settings payload, not a universal default or effective device state.

### Related · 2026-11-05

- [[adyen-terminal-management]] — terminal configuration and lifecycle boundaries.
- [[source-adyen-docs-point-of-sale-automating-terminal-management-configure-terminals-api]] — separate guide for inheritance, updates and timing.
- [[source-adyen-api-explorer-managementnotification-latest-post-terminalsettings-modified]] — separate modification notification.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/get/companies/(companyId)/terminalSettings/2026-11-05|GET company terminal settings, captured 2026-11-05]]
