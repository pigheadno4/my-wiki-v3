---
title: "Stripe — Tap to Add Your Card for Payment Element"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/embedded-tap-to-add"
raw_files:
  - "stripe-payments-mobile-embedded-tap-to-add-2026-11-07.md"
tags: [stripe, inapp-payments]
---

## Overview

The November 7, 2026 guide described an Android-only private preview for the embedded Mobile Payment Element. Customers could tap a physical card on a compatible NFC-equipped device to save it for future purchases and optionally enroll in Link. Developers could request preview access by email.

## Key takeaways and detail locators

- The guide assumed a Stripe account and an existing Payment Element integration. It called for a physical test card to try tapping in a sandbox (L31–35).
- The Kotlin example used `stripeterminal-core` and `stripeterminal-taptopay` version `5.4.1`. Terminal’s dedicated Tap to Pay process created a second `Application` instance. Apps could check `TapToPay.isInTapToPayProcess()` to skip initialization in that process and avoid unexpected errors (L37–69).
- For security, the app could create neither the Customer nor the SetupIntent. The server endpoint retrieved the Customer, created a SetupIntent with the Customer ID and `card_present`, and returned its client secret to the app. Without `card_present`, the tapped card would not be saved to the customer’s account (L71–99).
- The guide named the required callback `createCardPresentSetupIntentCallback`. The Kotlin builder example used `.createCardPresentSetupIntent`, called the server and returned either the client secret or a failure. After the tap, Stripe attached the payment method to the resulting SetupIntent and saved the card for future use (L101–127).
- Testing called for a device supported by Tap to Pay. The simulated reader required a sandbox API key and a debuggable build. The real NFC reader required a production build and physical test cards (L129–134).

## Related

- [[stripe]]
- [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-embedded-tap-to-add-2026-11-07|payments/mobile/embedded-tap-to-add · 2026-11-07]]
