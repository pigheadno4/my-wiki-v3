---
title: "Adyen Google Pay React Native Component integration"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/google-pay/react-native-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/google-pay/react-native-component/2026-12-27.md"
  - "adyen/docs/payment-methods/google-pay/react-native-component/2026-09-15.md"
tags: [adyen, google-pay, react-native, components, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Google Pay to an existing React Native Component integration on Android. Complete Google’s Android setup and add Google Pay in the Adyen Customer Area. The Component presents the card selection sheet and redirects shoppers for verification if their selected card requires 3D Secure. Google Pay requires no additional /payments fields (lines 17–35).

## Key takeaways

Forward Android activity results to AdyenCheckout.handleActivityResult. The Kotlin-labelled example uses Java syntax (lines 37–49). Optional settings include the Google Merchant ID and existingPaymentMethodRequired, which defaults to false. Google Pay defaults to the AdyenCheckout environment. The table lists ENVIRONMENT_TEST for both test and live, leaving the explicit live value unresolved (lines 51–69).

Do not use an Adyen-stored token for a returning shopper’s Google Pay one-click payment. When the shopper confirms on their device, Google Pay generates a per-payment cryptogram. A one-click payment request using an Adyen-stored token lacks that cryptogram. Schemes usually refuse it, although some issuers and schemes authorize it. Adyen advises against relying on that exception. Merchants can create and reuse shopper tokens for subscriptions and unscheduled card-on-file payments they initiate (lines 73–82).

Testing options and card restrictions appear at lines 84–108. Live setup requires the API Clientside Encryption Payments role, Google Merchant ID configuration and Google’s Android production steps. Shoppers must be signed in to Google with a valid Google Pay payment method (lines 110–121).

> [!info] Documentation changes
> On 2026-09-15, lines 71–74 described creating a shopper token for subsequent recurring Google Pay payments without distinguishing who initiates them. On 2026-12-27, lines 73–82 explicitly prohibit using an Adyen-stored token for a returning shopper’s one-click payment while retaining token creation and reuse for merchant-initiated subscriptions and unscheduled card-on-file payments. When the shopper confirms a wallet payment on their device, Google Pay generates a per-payment cryptogram. A one-click payment request using an Adyen-stored token lacks that cryptogram and usually faces refusal. Some issuers and schemes authorize such payments, but Adyen advises against relying on that exception. September’s general wording did not establish one-click eligibility, and the captures do not establish when the restriction took effect. The optional button visibility check still defaults to false, and both tables duplicate ENVIRONMENT_TEST for test and live, leaving the explicit live override unresolved (2026-09-15, lines 66–67 and 2026-12-27, lines 68–69). Android integration instructions, test restrictions and live prerequisites remain unchanged (2026-09-15, lines 19–47 and 76–113 and 2026-12-27, lines 21–49 and 84–121).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] page, modified and captured 2026-09-15, describes adding Google Pay to an existing React Native Component integration. Its implementation details are Android-facing: a Google Pay sheet, potential 3D Secure redirect and Android activity-result handoff. It covers optional wallet configuration, tokenization navigation and TEST/LIVE setup. See [[adyen-online-payments]]. The guide is a setup snapshot, not evidence of current account/device eligibility or a successful authorization, capture or settlement. See raw lines 15–47 and 71–113.

### Key takeaways · 2026-09-15

- The prerequisite is an existing React Native Component integration, Google's Google Pay setup steps for Android and Google Pay added in Adyen Customer Area. When the shopper selects Google Pay, the Component presents a wallet card-choice sheet; for a selected card needing 3D Secure, it also handles redirecting to another site for verification. These are client-flow statements, not Adyen payment-outcome claims. The guide says no extra Google Pay fields are required for the server `/payments` request; optional payment fields remain in the API reference. See raw lines 15–33.
- The Android activity must pass `onActivityResult` data to `AdyenCheckout.handleActivityResult(requestCode, resultCode, data)`. The shown block is fenced `kotlin` but uses Java-shaped `@Override`, semicolons and method syntax; treat it as an illustrative activity integration, not a verified paste-ready Kotlin implementation. The page states no React Native package/SDK minimum version. See raw lines 35–47.
- Optional `AdyenCheckout` configuration covers Google `merchantAccount` (described here as a **Google Merchant ID**, defaulting to the corresponding `brands` value from `/paymentMethods`), `allowedCardNetworks`, `allowedAuthMethods`, price status, prepaid/credit-card allowance, billing/email/shipping requirements and `existingPaymentMethodRequired`. The table distinguishes `PAN_ONLY` Google-account cards from `CRYPTOGRAM_3DS` Android device-token cards; these returned-data descriptions do not establish that the merchant may handle raw PAN, bypass PCI duties, or has a successful network token charge. See raw lines 49–66.
- The `googlePayEnvironment` row's possible-values prose lists **WalletConstants.ENVIRONMENT_TEST for both test and live**, while its default follows the `AdyenCheckout` environment. This is a source inconsistency; do not use its duplicated value as a verified live configuration. See raw line 67.
- For recurring Google Pay, this page directs the reader to create a shopper token and then make later token transactions through separate [[adyen-tokenization]] guides. It does not specify consent mechanics or show token creation or a later charge. See raw lines 71–74.
- Testing describes a Google wallet enrolled in the test-card suite, including FPAN, DPAN (only through native Android or Chrome on Android) and 3DS2 scenarios, or a wallet with real cards mapped to Adyen test cards without a charge. Outside the test-card suite, it specifies American Express or Discover for the described 3DS2 challenge tests. The TEST payment list is a status-check route, not proof that a real card was charged. See raw lines 76–100.
- Before live use, the page recommends live scenario testing and directs a live **API Clientside Encryption Payments role**, Google Merchant ID configuration in live Customer Area and Google's Android production deployment steps. It says live Google Pay availability also depends on the shopper being logged in to Google and having a valid payment method. These instructions do not establish completed merchant approval or actual live payment success. See raw lines 102–113.

### Detail locators · 2026-09-15

- **Component prerequisites, shopper sheet/3DS redirect and server field boundary:** raw lines 15–33.
- **Android `onActivityResult` code:** raw lines 35–47.
- **Optional provider settings, auth methods, defaults and duplicated environment enum:** raw lines 49–69.
- **Recurring navigation, TEST card choices and live gates:** raw lines 71–113.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-tokenization]]
- [[source-adyen-docs-payment-methods-google-pay]]
- [[source-adyen-docs-payment-methods-google-pay-android-component]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/google-pay/react-native-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/google-pay/react-native-component/2026-09-15|Google Pay React Native Component — captured 2026-09-15]]
