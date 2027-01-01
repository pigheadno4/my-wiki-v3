---
title: "Stripe — Terminal API error message localization"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/features/locale-config"
raw_files:
  - "stripe-terminal-features-locale-config-2026-12-29.md"
  - "stripe-terminal-features-locale-config-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Localize API error messages

Stripe Terminal integrations can localize Stripe API error messages for cardholders or operators. For an SDK-accepted locale tag outside the supported table, Stripe looks for a match in the same language before falling back to `en-US`.

- Android and iOS require SDK 5.6.0 or later. Smart readers require software v2.43 or later. Android requires `LocaleConfig` at `Terminal.init()` from 6.0.0. Earlier supported Android versions and iOS allow omission, leaving messages in English (L11–13, L139, L170).
- Choose a fixed locale or use the card’s language preference with device-locale fallback. Tap to Pay on Android and smart reader contact transactions support extraction. Smart reader contactless transactions, Tap to Pay on iPhone and mobile readers use the device locale. Reader display language is separate, and the SDK and smart reader can resolve different device locales (L121–130, L266–281).
- Check `localizationResult` for backend localization. SDK and reader errors remain in English, and locally constructed API errors lack this result. Show cardholders only iOS `card_error` or Android `ApiErrorType.CARD_ERROR` messages. Use error codes for logic. Localized messages persist on the API resource across retrievals with different locales (L15–23, L200–202, L236–238, L282).

November 7, 2026 described unsupported locales as falling back to `en-US` (L77, L202, L238). December 29, 2026 specifies that Stripe first seeks a same-language match for an SDK-accepted tag outside the table and uses `en-US` if no match exists (L77, L202, L238). Both captures list the same locales and initialization requirements (L11–13, L79–119, L139, L170).

Evidence — [[raw/stripe-terminal-features-locale-config-2026-12-29|Localize API error messages, December 29]] · Supported locales, L75–119. Display localized error messages to cardholders, L200–202 and L236–238. Test your integration, L284–293.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-terminal-features-locale-config-2026-12-29|December 29, 2026 · Localize API error messages]]

- [[raw/stripe-terminal-features-locale-config-2026-11-07|terminal/features/locale-config · 2026-11-07]]
