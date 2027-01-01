---
title: "Adyen Online banking Slovakia iOS Drop-in"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/online-banking-slovakia/ios-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/online-banking-slovakia/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/online-banking-slovakia/ios-drop-in/2026-09-15.md"
tags: [adyen, online-banking-slovakia, ios, drop-in, redirect]
---

## Overview

The December 27 guide covers adding Online banking Slovakia to an existing iOS Drop-in integration. Merchants must add the method in Customer Area before starting. The additions depend on the server-side flow (lines 17–25, 35–36, 87–89).

## Key takeaways

Sessions requires Checkout API v68 or later and no extra method parameters in /sessions. The Sessions links point to Android, and the configuration section shows Kotlin with setConfig(value) and a blank Required cell. The guide leaves iOS Sessions configuration unresolved (lines 35–67).

Advanced requires an existing iOS Drop-in integration that handles redirects when action.type is redirect. No additional method configuration is needed. The server must send the shopper-selected bank in paymentMethod.issuer on /payments (lines 87–105). Both v72 test curl examples use onlineBanking_SK, issuer cs and an illustrative HTTPS returnUrl. They do not establish a universal issuer or an iOS callback configuration (lines 109–130, 460–481).

For both flows, test with real payment details and small amounts. Check test status in the test Customer Area under Payments > Payment list. To accept live payments, add the method in Customer Area. These instructions establish neither merchant eligibility nor successful payment execution (lines 71–77, 774–780).

> [!warning] Contradiction
> Conflict in Sessions configuration guidance. On 2026-09-15, the Sessions links targeted iOS and the guide explicitly said no extra configuration was needed (lines 33–46). On 2026-12-27, the iOS page links to Android for Sessions and directs readers to add a configuration object using Kotlin setConfig(value), with no required marker or concrete value (lines 17, 35–67). Neither a mandatory iOS setting nor continued confirmation of the earlier no-configuration instruction follows from this mixed-platform section. Both captures retain Checkout API v68 or later for Sessions and no extra /sessions fields (2026-09-15 lines 33–40 and 2026-12-27 lines 35–42). Advanced still requires redirect handling and the shopper-selected issuer in /payments, with no extra method configuration (2026-09-15 lines 66–84 and 2026-12-27 lines 87–105). December splits the server library examples into latest and earlier versions. The earlier Go example retains September’s v10.4.0 label with v9 imports, while the newer example labels and imports v21 (2026-09-15 lines 109–396, especially 263–272, and 2026-12-27 lines 109–458, 460–770, especially 321–330 and 637–646). The real-detail, small-amount test instructions, test status lookup and live Customer Area setup remain unchanged (2026-09-15 lines 50–56, 400–406 and 2026-12-27 lines 71–77, 774–780).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Adyen guide adds Online banking Slovakia to an existing iOS Drop-in integration. It covers Sessions and Advanced flow additions, with Advanced issuer selection and bank redirect handling. See [[adyen]], [[adyen-online-payments]], and [[source-adyen-docs-payment-methods-online-banking-slovakia]] for the separate SK/EUR method overview.

### Key takeaways · 2026-09-15

- **Sessions:** use an existing iOS Drop-in Sessions flow with **Checkout API v68 or later** and add Online banking Slovakia in Customer Area. The page says no additional method parameters are needed for `/sessions` and no extra method configuration is needed. Base integration requirements still apply. See raw lines 25–56.
- **Advanced:** use an existing iOS Drop-in Advanced flow, add the method in Customer Area, and handle `action.type: redirect`. No additional method configuration is specified. The `/payments` addition marks `paymentMethod.issuer` required as the shopper-selected issuing bank. The TEST v72 examples use `paymentMethod.type: onlineBanking_SK`, issuer `cs`, EUR and an HTTPS `returnUrl`; `cs` and the URL are examples, not a universal issuer or native-app callback. The v68 minimum appears only in the Sessions requirements row on this page. See raw lines 58–107.
- The page says to test with **real payment details and small amounts**, check test Customer Area **Payments > Payment list**, and add the method in Customer Area to accept live payments. That is a historical instruction, not evidence of a completed test, current merchant eligibility, or live operation. See raw lines 50–56 and 398–406.
- Example-library details are versioned separately and should not be mixed into the method requirement: the Go block labels library v10.4.0 but imports `/v9/` paths. Use the SDK version actually in the integration. See raw lines 263–272.

### Detail locators · 2026-09-15

- Sessions prerequisites, no extra request/configuration parameters, and test/live: raw lines 25–56.
- Advanced prerequisites, redirect requirement, issuer field and TEST curl example: raw lines 58–107.
- Language-specific TEST request examples: raw lines 109–396.
- Repeated test/live instructions: raw lines 398–406.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-online-banking-slovakia]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/online-banking-slovakia/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/online-banking-slovakia/ios-drop-in/2026-09-15|Fully read Online banking Slovakia iOS Drop-in raw]]
