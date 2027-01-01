---
title: "Stripe — React Native SDK migration guide"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/terminal/references/react-native-migration-guide"
raw_files:
  - "stripe-terminal-references-react-native-migration-guide-2026-12-29.md"
---

## December 29, 2026 · React Native SDK migration guide

Stripe’s December 29, 2026 guide covers migrating existing Terminal React Native integrations from `0.0.1-beta.33` to `6.0.0`, the first generally available release. Integrations on `0.0.1-beta.34` already bundle the native 6.0.0 SDKs and need only the changes explicitly marked new in `6.0.0` after installing the package.

- Review the SDK support policy before migrating. Use React Native 0.83+, React 19.2+, an iOS deployment target of 16.0+ and Android `compileSdkVersion` 35+. React Native 0.83 requires the New Architecture. Rebuild both native apps and remove separately added iOS `StripeTerminal` dependencies to avoid duplication.
- Supply `localeConfig` to `StripeTerminalProvider` at initialization. Restart the app to change it for a subsequent session. Replace removed SDK imports and handle returned errors directly because verbose console logs omit payloads.
- `createPaymentIntent` defaults to `automatic_async`. Explicitly set `captureMethod: 'manual'` for separate server capture. For `collectSetupIntentPaymentMethod` and `processSetupIntent`, choose `allowRedisplay` according to customer consent and intended use. Omit `customerCancellation` or `collectionReason` to use their native defaults instead of passing `'unspecified'`.
- Use `PaymentMethodOptionsParams` for requests and `PaymentMethodOptions` for responses, including when upgrading from beta.34. Check optional identifiers and latest-charge fields before use. Handle rejected reader and status lookups separately from a disconnected reader returning `null`. On `processSetupIntent` failure, look for the updated intent in `error.setupIntent`.
- Update reader callbacks to handle separate optional software update and error arguments. For Android Tap to Pay, rename `darkMode` to `theme` and `colors` to `colorScheme`. Build and test both platforms, including capture behavior, failures, reader updates, reconnection, offline forwarding and refunds.

Evidence — [[raw/stripe-terminal-references-react-native-migration-guide-2026-12-29|React Native SDK migration guide, December 29]] · December 29, 2026, lines 11–15 for migration scope and support policy, 17–21 for platform requirements and rebuilding, 23–40 for initialization and logging, 42–56 for capture and collection, 58–84 for response types and beta.34 compatibility, 86–113 for results and errors, 115–142 for reader callbacks and Android Tap to Pay, and 144–146 for validation.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-references-react-native-migration-guide-2026-12-29|December 29, 2026 · React Native SDK migration guide]]

