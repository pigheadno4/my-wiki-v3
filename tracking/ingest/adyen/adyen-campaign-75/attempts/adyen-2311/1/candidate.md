---
title: "Adyen Docs: Standalone terminal setup"
type: source
date_ingested: 2026-10-14
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/standalone/standalone-build/set-up-standalone"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/standalone/standalone-build/set-up-standalone/2026-12-27.md"
  - "adyen/docs/point-of-sale/standalone/standalone-build/set-up-standalone/2026-09-15.md"
tags: [adyen, point-of-sale, standalone, terminal-settings]
---

## Overview

Adyen’s 2026-12-27 guide covers configuring test standalone terminals with built-in printers through the Customer Area or Management API. Repeat setup for live terminals when going live. Either channel supports company, merchant, store or individual-terminal configuration, including standalone fallback when a POS app cannot reach integrated terminals. Changes may take time to apply (lines 21–47).

## Key takeaways

Customer Area users need Merchant POS Terminal Management and View roles. API credentials need an API key and both Terminal settings and Terminal Advanced settings read/write roles (lines 33–36).

Enable standalone mode and choose the currency. Staff use the on-screen Payment button if enabled, otherwise the keypad Confirm key where available. Management API setup uses PATCH /terminalSettings. A custom merchant reference can combine text and variables for reconciliation. The default is the current timestamp (lines 55–95, 448–495).

Optional tipping supports manual entry or up to four predefined choices, reduced to three alongside custom entry. For Quebec, Adyen recommends manual entry or fixed CAD amounts with custom entry to facilitate pre-tax tipping (lines 497–539, 562–572, 1017–1050).

If enabled, the six-digit Refunds passcode and the Transactions passcode are both needed to initiate a refund (lines 1052–1077). Payment facilitators must configure remaining required sub-merchant data on the sub-merchant’s store (lines 1412–1416).

> [!warning] Contradiction
> Conflict in the wiki’s currency instruction. The 2026-10-14 wiki summary of the 2026-09-15 guide presented a three-digit ISO 4217 code as definitive. Both captures describe standalone.currencyCode that way but show EUR in the test PATCH example (2026-09-15 lines 96–110, 2026-12-27 lines 92–111). The field specifies the default currency. Neither capture resolves the discrepancy or establishes a numeric-only requirement. The earlier wiki also called the POS app tipping override per-payment. Both guides say only that a POS app can override Customer Area tipping settings (2026-09-15 line 437, 2026-12-27 line 541).
>
> On 2026-09-15 the hardware row specified a standalone terminal, and the API section described account, store and terminal scopes with fallback as an example (lines 36–37, 79–83). On 2026-12-27 the guide explicitly requires a built-in printer and describes those scopes for both channels and fallback when the POS cannot reach integrated terminals (lines 38–47). The earlier Customer Area Start button becomes Payment, with a warning that some terminals lack a keypad. December adds API button and merchant-reference fields, a timestamp default and a variable table with wrapping counters (2026-09-15 lines 53–58, 92–97, 2026-12-27 lines 61–65, 92–95, 448–495).
>
> September described 180-minute maintenance calls, activation on restart and a manual update for Customer Area standalone and refund-passcode changes (lines 60–69, 827–836). December warns of possible delay for both channels and refers elsewhere for timing (lines 41–43, 67, 1060–1064). This does not establish a changed schedule or immediate activation. Within optional Customer Area tipping setup, December directs users to enable the toggle where September qualified that step by use case (2026-09-15 lines 431–435, 2026-12-27 lines 21, 535–539). The two-passcode condition for initiating refunds remains unchanged (2026-09-15 line 812, 2026-12-27 line 1054).

## Related

- [[adyen]] · [[adyen-standalone-terminals]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's [[adyen-standalone-terminals|standalone terminal]] setup guide, captured 2026-09-15, explains how to make **test** payment terminals ready to accept transactions directly on the terminal, with optional tipping and refund-passcode settings. It offers Customer Area and Management API configuration paths. This standalone device path is distinct from a merchant POS app sending [[adyen-terminal-api|Terminal API]] payment requests. Live terminals need their own setup when going live; this snapshot does not establish account eligibility, current device support, or a successful payment.

### Key takeaways · 2026-09-15

- The guide requires a standalone-capable terminal. For Customer Area setup it names Merchant POS Terminal Management and Merchant POS Terminal View roles. API setup needs an API key with Management API Terminal settings read/write and Terminal Advanced settings read/write roles; a cloud Terminal API integration's existing API key can be reused if it has those roles. See **Requirements** in raw.
- In Customer Area, **Devices > Device settings > Integrations > Standalone** includes enablement, Start button, currency, and optional transaction reference. At company, merchant, store, or individual-terminal scope, the Management API path PATCHes the corresponding `/terminalSettings` endpoint with `standalone.enableStandalone` and `standalone.currencyCode`. The latter is a default three-digit ISO 4217 code. See **Set up standalone > Tab: Customer Area** and **Tab: API** in raw.
- After Customer Area Save, the terminal downloads configuration at its maintenance call (described as every 180 minutes); settings take effect after restart, normally at the configured restart hour. Manual terminal configuration update downloads and restarts immediately. See **Set up standalone > Tab: Customer Area**, step 4.
- Tipping can be a shopper-entered amount or predefined choices, configured in Customer Area or through Management API `standalone.enableGratuities` plus `gratuities`. The page limits predefined choices to four, or three plus a custom amount. Its Quebec section recommends manual entry or fixed CAD amounts with custom entry to facilitate pre-tax-tip compliance, and explicitly says not to use percentage options for the fixed-amount path. See **Configure tipping** and **Configure compliant tipping in Quebec, Canada** in raw. The Customer Area standalone setup section also offers optional Support contact to enable tipping and referenced refunds; this is conditional guidance, not a universal prerequisite for all tipping configurations or refund-passcode changes. A POS app's per-payment tipping override belongs to a separate integrated flow.
- A standalone Refunds passcode is an optional six-digit safeguard **in addition to** the Transactions passcode: both are entered to initiate a refund. Configure it in Customer Area or PATCH `passcodes.refundPin` through Management API at company, merchant, store, or terminal scope. See **Configure refund passcode** in raw.
- If operating as a payment facilitator, the guide says to configure remaining required sub-merchant data on the sub-merchant's store. It routes test payment/refund execution to a separate testing guide; neither configuration nor that route proves a payment outcome. See **Payment facilitators** and **Testing** in raw.

### Detail locators · 2026-09-15

- **Requirements** — integration type, terminal hardware, role gates, Quebec limitation, and live-terminal setup reminder.
- **Set up standalone > Tab: Customer Area / Tab: API** — exact menu, endpoint scopes, request keys, test examples, and response visibility by API credential.
- **Configure tipping > Tab: Customer Area / Tab: API** — modes, maximum choices, Management API fields, and version-labeled SDK examples.
- **Configure compliant tipping in Quebec, Canada** — dated recommendation and CAD fixed-amount/manual-entry paths.
- **Configure refund passcode > Tab: Customer Area / Tab: API** — safety rationale, terminal update timing, exact endpoint and `refundPin` examples.
- **Payment facilitators / Testing** — conditional sub-merchant store data and separate test instructions.

### Related · 2026-09-15

- [[adyen]] — provider overview.
- [[adyen-standalone-terminals]] — direct-terminal solution and its operating boundary.
- [[adyen-terminal-api]] — contrasting integrated merchant POS-to-terminal messaging path.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/standalone/standalone-build/set-up-standalone/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/standalone/standalone-build/set-up-standalone/2026-09-15|Standalone setup (2026-09-15 snapshot)]]
