---
title: "Adyen Management API: Update company terminal settings"
type: source
date_ingested: 2026-11-06
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/companies/(companyId)/terminalSettings"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/companies/(companyId)/terminalSettings/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/companies/(companyId)/terminalSettings/2026-11-05.md"
tags: [adyen, management-api, terminal-settings, company-accounts]
---

## Overview

The 2026-12-27 Management API reference documents PATCH /companies/{companyId}/terminalSettings on the v3 TEST server. The required companyId identifies the company whose terminal settings apply unless overridden at merchant-account, store or terminal level. The caller’s API credential needs Management API—Terminal settings read and write, plus Management API—Terminal settings Advanced read and write for sensitive settings. Live rate limits are mentioned without figures (lines 5–33).

## Key takeaways

Send the full containing object to change a parameter. To restore its inherited Adyen PSP value, include that object and empty or omit the parameter. Omitted objects remain unchanged (lines 9–13).

Callers can update or retrieve connectivity.simcardStatus only at terminal level on cellular-capable models. See lines 41–65 for SIM, accessibility, maintenance and volume settings.

Enabling DCC entails receipt and terms obligations. Contact Adyen before first changing contactless currency. Adyen warns that you are fully liable for losses from fraudulent or duplicate unreferenced refunds and recommends a limit and delay (lines 47–48, 114–115, 143–147).

Set skipTipConfirmationOnTerminal to true only if your own tipping app is installed on that same terminal. Set it to false if absent (line 154). See lines 162–213 for offline prerequisites, surcharge entries and Wi-Fi requirements, including mandatory hiddenSsid on Android.

HTTP 200 confirms request success without proving device application or payment execution. Error schemas cover 400, 401, 403, 422 and 500 (lines 306–488, 491–588).

> [!warning] Contradiction
> Conflict identified by the wiki between the Wi-Fi field descriptions and examples predates this refresh. The 2026-11-06 wiki summary understated Android requirements by listing only four required profile fields. Both captures mark authType, bssType, ssid and wsec required and describe hiddenSsid as mandatory on Android despite its No marker (2026-11-05 lines 172–192, 430–450 and 2026-12-27 lines 189–209, 464–484). Both describe eapIntermediateCert for TLS but include it in a PEAP example. The example establishes no PEAP requirement (2026-11-05 lines 186, 211–221 and 2026-12-27 lines 203, 228–238).
>
> The company PATCH, v3 TEST server, credential roles, lower-level overrides, full-object updates and PSP inheritance rules are unchanged (both dates, lines 5–33). December adds optional fields to both the request and 200 response for a second-SIM APN, accessibility, maintenance frequency, volume, screen-lock enablement, a preferred alternative payment method, receipt header formatting, tip confirmation and standalone references and buttons. November described screenLockPin after a timeout. December specifies inactivity and requires PIN entry only when screen locking is enabled and a PIN is set (2026-11-05 lines 41–56, 95–112, 135–145, 299–314, 353–370, 393–403 and 2026-12-27 lines 41–65, 104–125, 148–162, 316–340, 379–400, 423–437).
>
> The Wi-Fi example payloads, meaning of HTTP 200 and error contracts remain unchanged (2026-11-05 lines 198–296, 457–788 and 2026-12-27 lines 215–313, 491–822). The additions establish what the December reference documents without establishing deployment dates, live eligibility or successful device updates.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-05

The following summary and its line numbers refer to the 2026-11-05 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-05

The captured Management API `PATCH /companies/{companyId}/terminalSettings` updates payment terminal settings for the company identified by the required path `companyId`. Company settings apply to its terminals unless merchant-account, store or terminal settings override them. The pinned reference lists the v3 TEST server `https://management-test.adyen.com/v3` and says live requests have rate limits, without giving figures here. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-05

- The API credential needs Management API—Terminal settings read and write. Sensitive settings additionally require Management API—Terminal settings Advanced read and write. The reference does not identify every sensitive field in this raw.
- Include the full object containing a parameter to change it, even if other parameters in that object are unchanged. To restore a parameter inherited from the Adyen PSP level, include its full containing object and set the parameter to an empty value or omit it. Objects absent from the PATCH request are not updated. Do not treat an omitted nested parameter and an omitted top-level object as the same operation.
- The optional request body groups cover receipts, connectivity and Terminal API URLs/keys, DCC, gratuities, hardware/home screen, kiosk/localization, MOTO, offline processing, passcodes, pay-at-table, payment, refunds, signature, standalone, store-and-forward, surcharge, Tap to Pay, terminal instructions, timeouts and Wi-Fi profiles. Detailed field rules and units remain in the raw schema. In particular, `connectivity.simcardStatus` is terminal-level only on supported cellular models, despite appearing in this schema.
- Material conditions include contacting Adyen before the first `payment.contactlessCurrency` update for a compliance check; DCC receipt/terms responsibility; full liability for fraudulent or duplicate unreferenced refunds, with Adyen recommending limits and delay; and configured or inherited `storeAndForward.maxAmount`, `maxPayments` and `supportedCardTypes`. Wi-Fi profile entries have required nested `authType`, `bssType`, `ssid` and `wsec`; surcharge configuration entries have required nested `brand` and `currencies`. These are conditional child requirements under optional parents.
- The 200 response describes terminal settings using optional groups. It reports a successful request, not confirmed application on every device, a working Terminal API integration, regulatory approval, payment authorization, capture or settlement. The example responses include other settings beyond the narrow Wi-Fi request examples and are illustrative.

### Detail locators · 2026-11-05

- Scope, precedence, full-object/reset/omission rules, roles, live rate limits and TEST server: raw lines 5–33.
- Optional request groups and field rules: raw lines 36–196. See DCC (46–47), gratuity limits (48–52), hours (53–56), terminal-only SIM (41–45), MOTO (68–70), encryption key (71–78), contactless currency (104–105), unreferenced refunds (130–134), store-and-forward (145–155), surcharge (156–165), Wi-Fi nested requirements (172–196).
- Wi-Fi request examples: raw lines 198–288. 200 response schema: raw lines 289–454. Error schemas for 400, 401, 403, 422 and 500: raw lines 457–554. Illustrative response examples: raw lines 556–787.
- The pinned reference does not document an idempotency key, per-terminal propagation timing, reversal procedure or payment result for this PATCH.

### Related · 2026-11-05

- [[adyen-terminal-management]]
- [[adyen-api-access]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/companies/(companyId)/terminalSettings/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/companies/(companyId)/terminalSettings/2026-11-05|Adyen Management API company terminal settings PATCH, captured 2026-11-05]]
