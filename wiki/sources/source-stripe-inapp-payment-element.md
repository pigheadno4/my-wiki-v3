---
title: "Payment Element — Mobile"
type: source
date_ingested: 2026-04-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/embedded"
raw_files:
  - "stripe-payments-mobile-embedded-2026-11-07.md"
  - "stripe-inapp-payment-element-2025.md"
tags: [stripe, mobile, ios, android, react-native, payment-element, embeddable, layout, appearance-api, wallets, saved-payment-methods]
date_updated: 2026-12-21
---

## November 2026 · payments/mobile/embedded

The November 7, 2026 overview described the embedded Payment Element for iOS, Android and React Native. Apps could display payment methods on any screen, with a sheet below the list collecting details after selection (L7–9).

- For US apps selling digital goods, the guide described direct in-app payments with the Payment Element on Android and pointed iOS developers to an app-to-web Stripe Checkout flow (L11–13).
- Tap to add a card was in private preview. The guide linked to separate access-request and integration instructions (L17–19).
- The figure of over 100 payment methods covered the catalog across Stripe-supported countries. The overview described dynamic ordering and display, inline wallets including Apple Pay and Link, and A/B tests for new methods. It did not establish which mobile integrations qualified for testing (L26–28, L55–59, L64–66).
- The embedded guide links used `?type=payment#enable-saved-cards` for saving methods during payment and `?type=setup` for storing details without an initial payment. These were documentation URL selectors (L34).
- Saved methods included cards, US bank accounts and SEPA debit accounts. The CustomerSessions API controlled visibility of the consent box and saved methods, whether customers could remove methods and whether they could remove the last one (L71–82).

> [!warning] Contradiction
> The overview claimed automatic consent collection ensured global compliance (L73). The mobile saving guidance summarized in the in-app payments concept assigns merchants responsibility for applicable rules and purpose-specific consent. Automatic consent collection alone should not be treated as a compliance guarantee.

- Full billing address collection included Stripe-provided autocomplete in supported countries without additional setup. Using autocomplete meant agreeing to the Google Maps Platform Acceptable Use Policy. Stripe could disable autocomplete or take other necessary action for violations (L87–93).
- The guide illustrated three layouts and Appearance API styling (L41–53) and described configurable CVC recollection for saved methods and card brand filtering (L98–103).

- [[stripe]]

## Summary

Overview of the mobile Payment Element — an embeddable alternative to Payment Sheet. Embeds payment method list directly in any app screen; a sheet below collects details when a method is selected. More flexible layout than Payment Sheet.

## Key Distinction vs Payment Sheet

| | Payment Sheet | Payment Element |
| --- | --- | --- |
| UI placement | Full-screen sheet | Embeds anywhere in app |
| Layout | Fixed | Radio / Checkmark / Floating buttons |
| When details collected | In the sheet | In a sheet below the list |

## Three Layout Options

- **Radio buttons** — standard radio list
- **Checkmarks** — checkmark selection style
- **Floating buttons** — button-style presentation

![Layout options](../raw/assets/stripe-inapp-pe-layout.png)

## Features

- 100+ payment methods; Apple Pay and Link shown inline as options
- Appearance API: colors, fonts, borders, shadows
- Saved PMs: cards, US bank accounts, SEPA debit; CustomerSessions API controls visibility/removal
- Address collection: name, email, phone, billing address
- CVC recollection for saved cards
- Card brand filtering

![Payment Element example](../raw/assets/stripe-inapp-payment-element-example.png)
![Appearance](../raw/assets/stripe-inapp-pe-appearance.png)
![Payment methods](../raw/assets/stripe-inapp-pe-payment-methods.png)
![Wallets](../raw/assets/stripe-inapp-pe-wallets.png)
![Saved PMs](../raw/assets/stripe-inapp-pe-saved-payment-methods.png)
![Address collection](../raw/assets/stripe-inapp-pe-address-collection.png)

## Related Pages

- [[stripe-inapp-payments]] — concept page (includes Payment Sheet, Flow Controller, Payment Element comparison)
- [[source-stripe-inapp-payment-sheet]] — Payment Sheet detail

## Raw Sources

- [[raw/stripe-payments-mobile-embedded-2026-11-07|payments/mobile/embedded · 2026-11-07]]

- [[stripe-inapp-payment-element-2025]] — verbatim Payment Element overview (92 lines, 8 images)

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-mobile-external-payment-methods-2026-11-07|payments/mobile/external-payment-methods · 2026-11-07]] — External payment methods for the Mobile Payment Element on iOS, Android and React Native
  - iOS `?platform=ios` (uncollected)
  - Android `?platform=android` (uncollected)
  - React Native `?platform=react-native` (uncollected)
