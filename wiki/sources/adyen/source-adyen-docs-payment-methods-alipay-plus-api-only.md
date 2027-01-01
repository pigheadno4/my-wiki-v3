---
title: "Alipay+ API-only integration"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/api-only"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/api-only/2026-09-15.md"
tags: [adyen, alipay-plus, wallets, api-only, redirect, online-payments]
---

## Overview

The 2026-12-27 guide adds Alipay+ to an existing Advanced API-only integration with redirect handling and Customer Area setup. The merchant lists Alipay+ without collecting extra shopper details. Initial /payments requests use generic alipay_plus. Wallet-specific identifiers appear after authentication in the /payments/details response and AUTHORISATION webhook (lines 25–43, 989–995, 1048–1056).

## Key takeaways

Web requires browserInfo collected at checkout. Native apps use the iOS or Android channel without requiring browserInfo. The hosted redirect may switch to a supported wallet app. An incorrect channel can produce an incompatible experience (lines 403–410, 1060–1081).

The opening sequence and redirect narrative disagree on wallet selection timing. Do not preselect a wallet through paymentMethod.type. Setting storePaymentMethod to true fails validation despite stored-method names in SDK examples (lines 35–39, 479–499, 938, 1054–1058).

The redirect narrative attributes /payments/details submission to Adyen, while implementation notes require the frontend to submit redirectResult. The redirect example omits paymentData cited in the details request. Details and webhook examples identify different wallets for the same reference (lines 917–936, 944–987, 999–1026, 1056).

Before accepting live Alipay+ payments, the merchant must separately request Alipay in the live Customer Area. Initial setup and simulator instructions name Alipay+. The guide leaves that naming difference unresolved (lines 29–31, 1091, 1100–1109).

> [!warning] Contradiction
> On 2026-09-15, the API-only guide said Alipay+ had no test environment and recommended live penny tests despite checkout-test examples and a successful non-live webhook sample (lines 59–72, 289–322, 410–437, 494–504). On 2026-12-27, the guide documents an Adyen-hosted simulator available by default after adding Alipay+ in the test Customer Area. It verifies integration with Adyen without recreating the Alipay+ shopper journey. Direct wallet testing still uses a live penny payment (lines 1083–1107). Both captures separately require a request for Alipay in the live Customer Area before accepting live Alipay+ payments, while initial setup names Alipay+ (2026-09-15, lines 27–29, 504, and 2026-12-27, lines 29–31, 1109). The change in guidance establishes neither a simulator launch date nor an Alipay+ wallet sandbox.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Alipay+ guide is a method-specific add-on to an existing Adyen Advanced API-only integration. It describes the generic Alipay+ payment-method request, wallet selection after redirect, return/details handling and wallet-specific outcome identifiers. Its country/currency lists and examples are a historical documentation snapshot, not proof that every listed wallet is available to a given merchant or that a payment completed. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Prerequisites and discovery:** The merchant needs an existing API-only integration that handles a `redirect` action and has Alipay+ added in Customer Area. The merchant-built form lists Alipay+ without extra shopper fields. For `/paymentMethods`, the guide lists allowed `countryCode` and `amount.currency` values; its SG/SGD example response shows generic `alipay_plus`. These lists and the sample `/v72` TEST endpoint do not establish current wallet-by-wallet eligibility or a general API version minimum. (raw lines 23–52, 54–72, 264–275)
- **Request and channel:** Initial `/payments` requests use `paymentMethod.type: alipay_plus`; a wallet must not be preselected through that field. `channel` is documented as required with Web, iOS or Android context, and `browserInfo` is required for Web. The guide says channel and browser user agent affect wallet entry points; iOS/Android in-app contexts use a hosted redirect page that may deep-link or app-switch if supported, with no native SDK integration. A wrong channel can yield an incompatible redirect experience. (raw lines 277–284, 286–322, 461–492)
- **Redirect and wallet resolution:** An example `/payments` response is `RedirectShopper` with a GET `redirect` action, an intermediate shopper action. After authentication and return, a `redirectResult` is used in `/payments/details`; the example response is `Authorised` and resolves to `alipay_plus_gcash`. The guide says the wallet-specific `paymentMethod` also appears in the later AUTHORISATION webhook. The wallet table maps names to variants; a generic Alipay+ request does not make their capabilities identical. Wallet-selection timing conflicts within the page: its early sequence places preferred-wallet selection before the form and payment request, but its redirect narrative places selection on the Alipay+ checkout page after the generic request. Do not infer preselection through `paymentMethod.type` from the early sequence. (raw lines 33–37, 349, 459, 465) (raw lines 324–459)
- **Material source conflicts:** The redirect section says “Adyen then sends” `/payments/details` with `redirectResult`, while implementation notes say the frontend must call that endpoint; the exact caller responsibility is unresolved here and should be checked against the main API-only guide. The details example includes `paymentData` said to come from the original `/payments` response, but the shown redirect response omits it. The `/payments/details` example resolves to GCash, while the following AUTHORISATION webhook sample names Alipay China despite narrative wording about the actual wallet; do not join those samples as one verified transaction. (raw lines 328–347, 351–402, 404–459, 465–467)
- **Limits and environment conflict:** `storePaymentMethod: true` is stated to fail validation; this guide does not support Alipay+ tokenization. It states no Alipay+ TEST environment and recommends live penny tests, with a separate live Customer Area request before accepting live payments. Its `checkout-test` examples and sample successful TEST-looking result cannot prove a usable Alipay+ TEST path, live availability, capture or settlement. The initial prerequisite says add **Alipay+** in Customer Area, whereas the live acceptance instruction says submit a request for **Alipay** in live Customer Area; the naming difference is unresolved, and the separate live prerequisite remains. No financial operation was performed. (raw lines 59–72, 288–347, 380–437, 468–469, 494–504)

### Detail locators · 2026-09-15

- Existing Advanced API-only, redirect and Customer Area requirements: raw lines 23–43.
- Discovery country/currency table, request example and generic method type: raw lines 45–72, 264–275.
- `/payments` channel/browserInfo fields and redirect response: raw lines 277–349.
- Return, details and webhook examples; wallet-specific variants: raw lines 351–459.
- Implementation cautions, platform contexts and TEST/LIVE boundary: raw lines 461–504.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/api-only/2026-09-15|Adyen Alipay+ API-only guide, 2026-09-15 snapshot]]
