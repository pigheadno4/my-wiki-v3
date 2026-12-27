---
title: "Stripe — Terminal API error message localization"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/locale-config"
raw_files:
  - "stripe-terminal-features-locale-config-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide documented how Terminal integrations using Android and iOS SDKs 5.6.0 or later could localize Stripe API errors for cardholders or operators. Smart readers required reader software v2.43 or later.

## Key takeaways and detail locators

- Android required `LocaleConfig` at `Terminal.init()` starting with SDK 6.0.0. Earlier supported Android versions allowed omission, as did iOS with `SCPLocaleConfig` at `Terminal.initWithTokenProvider`. Omission left messages in English (`en-US`). The Swift and Kotlin examples covered both localization strategies (L11–13, L134–191).
- Only Stripe backend API responses qualified for localization. SDK and reader errors remained in English. Locally constructed API errors, including some declined Interac refunds, lacked `localizationResult`. The guide checked `SCPErrorKeyStripeAPIError` in iOS `userInfo` or Android `TerminalException.apiError`, then checked for `localizationResult` (L19–73).
- The guide advised using error codes for application logic because message text could vary by SDK version and locale. Only iOS `card_error` or Android `ApiErrorType.CARD_ERROR` messages were intended for cardholders. Other API error types were for developers or POS operators (L15, L200–228, L236–263).
- A fixed locale used a code from the supported locale table. Alternatively, the SDK could request the cardholder’s language when available and fall back to the device locale. `requestedLocale` recorded what the SDK sent and `resolvedLocale` recorded what Stripe used. Unsupported requests resolved to `en-US` (L75–128, L202, L238).
- Tap to Pay on Android supported card language extraction. Smart readers supported it only for contact transactions. Smart reader contactless transactions, Tap to Pay on iPhone and mobile readers fell back to the device locale (L266–275).
- Error localization left the reader’s display language unchanged. Under the card preference strategy, the SDK and smart reader resolved their device locales independently. The guide recommended matching both settings to avoid inconsistent languages (L130, L281).
- Localized messages persisted on the API resource. In the example, a Japanese error from `confirmPaymentIntent` remained in `lastPaymentError.message` on subsequent `retrievePaymentIntent` calls regardless of the retrieval locale (L282).
- The test procedure used a fixed locale and a Terminal test card with a decline-triggering amount, then checked the message and both locale fields (L284–293).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-features-locale-config-2026-11-07|terminal/features/locale-config · 2026-11-07]]
