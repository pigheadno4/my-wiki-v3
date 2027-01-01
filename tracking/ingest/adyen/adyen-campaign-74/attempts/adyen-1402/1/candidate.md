---
title: "Online banking Slovakia React Native Drop-in"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/online-banking-slovakia/react-native-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/online-banking-slovakia/react-native-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/online-banking-slovakia/react-native-drop-in/2026-09-15.md"
tags: [adyen, online-banking-slovakia, react-native, drop-in, redirect]
---

## Overview

The December 27, 2026 guide covers adding Online banking Slovakia to an existing React Native Drop-in integration. For either server-side flow, add the method in Customer Area before starting and handle redirects when action.type is redirect. Neither flow needs additional method configuration (lines 21–38, 48–50, 60–76).

## Key takeaways

Sessions requires Checkout API v68 or later. No additional method-specific parameters are needed when creating a payment session. The Sessions prerequisite link points to Advanced despite its label, while the redirect and session creation links point to Sessions (lines 35–44).

For Advanced, the merchant’s server must send the shopper’s selected bank in paymentMethod.issuer on /payments. The Advanced requirements give no API minimum. The v72 test requests show onlineBanking_SK and example issuer cs, without establishing which bank IDs are valid (lines 64–70, 80–86, 90–111, 441–462).

The latest Go example uses v21 imports. The earlier example labels the library v10.4.0 but imports v9 (lines 302–311, 618–627).

For both flows, test with real payment details and small amounts, then check Payments > Payment list in the test Customer Area. Add the method in Customer Area for live acceptance (lines 52–58, 753–759).

> [!info] Documentation changes
> On 2026-09-15, the Sessions section said no extra configuration was needed but gave no separate /sessions instruction (lines 33–44). On 2026-12-27, it explicitly says session creation needs no additional method-specific parameters (lines 35–50). This clarification leaves the Advanced requirement to send the shopper’s selected bank in paymentMethod.issuer on /payments unchanged (2026-09-15 lines 68–78, 2026-12-27 lines 76–86). Both captures retain the Sessions prerequisite link to Advanced, the Sessions v68 minimum and the same testing and live setup instructions (2026-09-15 lines 33–36, 44–50, 392–398, 2026-12-27 lines 35–38, 52–58, 753–759). December splits the former single set of Advanced examples into latest and earlier versions. The September Go mismatch between the v10.4.0 label and v9 imports persists only in December’s earlier example. The latest example uses a v21.0.0 starting label and v21 imports (2026-09-15 lines 80–390, especially 260–266, 2026-12-27 lines 90–439 and 441–751, especially 305–311 and 621–627).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 guide gives Online banking Slovakia-specific additions to existing React Native Drop-in integrations for Sessions or Advanced server-side flow. It relies on the corresponding base integration for the rest of the payment lifecycle. The linked [[source-adyen-docs-payment-methods-online-banking-slovakia|method overview]] identifies this as an SK/EUR bank redirect method. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Sessions flow:** requires existing React Native Drop-in Sessions integration, Checkout API v68 or later, redirect handling for `action.type: redirect`, and adding Online banking Slovakia in Customer Area. It says no additional method configuration is needed. The section provides no separate method-specific `/sessions` field table. See raw lines 25–42.
- **Advanced flow:** requires existing React Native Drop-in Advanced integration, the same redirect handling and Customer Area method setup. Its method-specific `/payments` table requires `paymentMethod.issuer`, the issuing bank selected by the shopper. The examples use `paymentMethod.type: onlineBanking_SK` and `issuer: cs`; `cs` is an example issuer, not an exhaustive bank list. No extra method configuration is needed. The Advanced requirements table does not state the Sessions v68 minimum. See raw lines 52–99 and language examples at 101–390.
- Both sections say to test with real payment details and small amounts, inspect test payments in Customer Area, and add the method in Customer Area for live acceptance. This is historical setup/test guidance, not evidence of live enablement or a completed payment. See raw lines 44–50 and 392–398.

> [!warning] Source links and sample version
> The Sessions requirement text points to a React Native **Sessions** integration, but its URL is `advanced-flow` (raw line 33); the redirect-handling link at line 35 uses `sessions-flow`. Follow the route matching the selected server-side flow. The Go example labels the API library **v10.4.0** while its imports use `/v9/` paths (lines 260–266); do not infer a copy-ready Go import/version combination from this snippet.

> [!warning] Issuer example qualification
> The React Native Advanced request examples use `issuer: cs` (this raw lines 95–99 and repeated language samples), while the approved [[source-adyen-docs-payment-methods-online-banking-slovakia-api-only|API-only guide]] lists six bank issuer IDs and does not include `cs` in its captured table (related raw lines 44–59). Neither snapshot establishes whether `cs` is currently valid or invalid, nor that the table is universal. Use the issuer ID returned in `/paymentMethods` for the bank the shopper selected, as that API-only guide describes (related raw lines 44–48).

### Detail locators · 2026-09-15

- Sessions prerequisites and no extra configuration: raw lines 25–42.
- Advanced prerequisites, required issuer and request examples: raw lines 52–99 and 101–390.
- Test and live setup: raw lines 44–50 and 392–398.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-online-banking-slovakia]]
- [[source-adyen-docs-payment-methods-online-banking-slovakia-api-only]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/online-banking-slovakia/react-native-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/online-banking-slovakia/react-native-drop-in/2026-09-15|Online banking Slovakia React Native Drop-in, captured 2026-09-15]]
