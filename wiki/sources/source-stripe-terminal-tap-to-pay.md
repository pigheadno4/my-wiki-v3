---
title: "Stripe Terminal: Tap to Pay (iPhone + Android)"
type: source
date_ingested: 2026-04-24
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/terminal/onboarding-link/create"
raw_files:
  - "stripe-api-terminal-onboarding-link-create-2026-12-29.md"
  - "stripe-api-terminal-onboarding-link-create-2026-11-07.md"
  - "stripe-terminal-tap-to-pay-2025.md"
tags: [stripe, terminal, in-person, tap-to-pay, iphone, android, nfc, contactless, pin, mobile]
---

## December 29, 2026 · Create an Onboarding Link

The Tap to Pay on iPhone onboarding URL expires 30 minutes after creation. On success, `POST /v1/terminal/onboarding_links` returns an `OnboardingLink` containing the `redirect_url`.

The caller must supply `link_options` and `link_type`. The only listed type is `apple_terms_and_conditions`. Optional `on_behalf_of` identifies the Stripe account for which the caller generates the link. The example supplies `allow_relinking=true` and a merchant display name without establishing whether either nested field is required. Link creation alone does not confirm Apple terms acceptance or completed onboarding.

On November 7, 2026, the reference described the iPhone onboarding redirect without specifying its lifetime (line 7). On December 29, 2026, it explicitly states that the URL expires 30 minutes after creation (line 7). Both captures retain the same required inputs, listed link type, optional account selection and success result (lines 36–51 in each). The curl example adds a trailing colon after the secret key and moves from `2026-10-28.endive` to `2026-12-16.endive`. The example redirect host changes from `register.apple.com` to `business.apple.com` (lines 13–14 and 32 in each). These edits do not establish when expiration took effect, a required API upgrade or a fixed redirect host.

Evidence — [[raw/stripe-api-terminal-onboarding-link-create-2026-12-29|Create an Onboarding Link, December 29]] · December 29, 2026, lines 5–7 for purpose and URL expiration, Request and Response lines 9–34 for examples, Parameters and Returns lines 36–51 for inputs and success.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Stripe Terminal: Tap to Pay (iPhone + Android)

Complete guide for Tap to Pay on iPhone and Android — software-only contactless acceptance using compatible mobile devices.

## Key Takeaways

### Payment methods supported (both platforms)

Visa, Mastercard, American Express, Discover (contactless), NFC wallets, QR-based payment methods, PIN entry. Regional: eftpos (AU), Interac (CA), Cartes Bancaires (FR).

### Country availability comparison

| Status | iPhone | Android |
| --- | --- | --- |
| GA (20/18) | AT, AU, BE, CA, CH, CZ, DE, DK, ES, FR, GB, IE, IT, NL, NZ, PL, PT, SE, SG, US | AT, AU, BE, CH, DE, DK, FI, FR, GB, IE, IT, MY, NL, NZ, PL, SE, SG, US |
| Preview | BG, CY, EE, FI, HR, HU, JP, LI, LT, LU, LV, MT, MY, NO, RO, SI, SK | BG, CA, CY, CZ, EE, ES, GI, HR, HU, LI, LT, LU, LV, MT, NO, PT, RO, SI, SK |

Key differences:
- **iPhone GA, Android preview**: CA, CZ, ES, PT
- **Android GA, iPhone preview**: FI, MY
- **iPhone not available**: Puerto Rico (explicitly excluded)

### iPhone setup requirements

- Apple Developer entitlement required: `com.apple.developer.proximity-reader.payment.acceptance = true`
- Development + distribution entitlements needed separately
- App must be submitted to Apple for review (complex process)
- SDKs: Terminal iOS SDK and Terminal React Native SDK
- Minimum device: iPhone XS or later; non-beta iOS; requirements change — subscribe to terminal-announce list
- PIN entry: iOS 16.4+ required
- "How to Tap" instructional overlay: **required by Apple** before app submission; implement via `ProximityReaderDiscovery` API (iOS 18+, provide fallback UI for earlier versions)

- [[source-stripe-api-terminal-onboarding-link-object]] — Apple Tap to Pay onboarding-link type, nullable account, and the URL for redirecting the user.

- [[raw/stripe-api-terminal-onboarding-link-2026-11-07]] — Apple Tap to Pay onboarding-link API family and operation map.

#### November 2026 Create Terminal Onboarding Link API

The [November 7 Create Onboarding Link reference](https://docs.stripe.com/api/terminal/onboarding-link/create) documents `POST /v1/terminal/onboarding_links` for Tap to Pay on iPhone. It requires `link_options` and `link_type`. The only listed type is `apple_terms_and_conditions`. Optional `on_behalf_of` identifies the Stripe account for which to generate the link. On success the endpoint returns an `OnboardingLink` with a `redirect_url` (Onboarding Link raw lines 5–7 and 36–51).

The `2026-10-28.endive` example supplies `allow_relinking=true` and a merchant display name, and illustrates a redirect to Apple’s merchant landing page. The fixture leaves nested field requiredness, terms acceptance and completed onboarding unverified (Onboarding Link raw lines 9–34).

- [[raw/stripe-changelog-basil-2025-07-30-terminal-onboarding-links-2026-11-07]] — 2025-07-30.preview reference. Preview Create Terminal onboarding link API.

- [[raw/stripe-changelog-clover-2025-11-17-terminal-onboarding-links-2026-11-07]] — 2025-11-17.clover reference. Dated Clover Terminal onboarding link API and separate July preview.

### Android setup requirements

- Separate dependency: `com.stripe:stripeterminal-taptopay` (not the standard `stripeterminal` package)
- SDKs: Terminal Android SDK and Terminal React Native SDK
- Minimum: Android 13, NFC + ARM processor, not rooted, GMS certified (Google Play Store), hardware keystore ECDH v100+, security patch within 12 months, developer options disabled
- Emulators not supported (same requirements enforced in simulated reader for realistic testing)
- PIN entry: Android SDK v4.3.0+
- Custom UX: `TapToPayUxConfiguration` — colors, dark mode, tap zone position (can be called multiple times during app lifetime)
- PIN pad appears at random position on screen (security by design)

### CVM / PIN regional gotchas (both platforms)

- **UK**: some issuers require Strong Customer Authentication via card insertion — if card not inserted, payment declined with `offline_pin_required`
- **Canada & Finland**: many cards are offline PIN only (requires physical insertion) — Tap to Pay cannot fulfill this requirement
- Recommendation: ask customer to try different card or use a Terminal card reader / Payment Link

### Android supported device requirements

- NFC sensor + ARM processor; not rooted; locked bootloader
- Android 13+; security update within 12 months
- GMS certified + Google Play Store installed
- Hardware keystore ECDH (`FEATURE_HARDWARE_KEYSTORE` ≥ 100)
- Internet connection; unmodified manufacturer OS; developer options disabled
- Device types: phones, tablets, handheld, kiosk, countertop (Sunmi, Samsung, Google Pixel, Motorola, Xiaomi, Honeywell, Zebra, and many more)

## Relevant Wiki Pages

- [[stripe]] — Stripe company overview
- [[stripe-terminal]] — Stripe Terminal concept page

- [[source-stripe-dashboard-mobile#November 2026 Stripe Dashboard mobile app]] — Stripe Dashboard mobile workflows and platform availability.

## Raw Sources

- [[raw/stripe-api-terminal-onboarding-link-create-2026-12-29|December 29, 2026 · Create an Onboarding Link]]

- [[raw/stripe-api-terminal-onboarding-link-create-2026-11-07|Create Terminal Onboarding Link API, captured 2026-11-07]]
- [[stripe-terminal-tap-to-pay-2025]] — verbatim Tap to Pay iPhone + Android combined guide

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-terminal-payments-setup-reader-tap-to-pay-2026-11-07|terminal/payments/setup-reader/tap-to-pay · 2026-11-07]] — Tap to Pay setup for contactless payments on a compatible iPhone or Android device
  - iPhone `?platform=ios` (uncollected)
  - Android `?platform=android` (uncollected)
