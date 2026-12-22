---
title: "Stripe — Tap to Add Your Card for Payment Sheet"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/mobile/tap-to-add"
raw_files:
  - "stripe-payments-mobile-tap-to-add-2026-11-07.md"
tags: [stripe, inapp-payments]
---

## Overview

The November 7, 2026 guide described an Android-only private preview for adding a physical card to Payment Sheet by tapping it on a compatible NFC-equipped device. Customers could save the card for future purchases and optionally enroll in Link. Developers could request preview access by email.

## Key takeaways and detail locators

- The guide required a Stripe account and an existing Payment Sheet integration. It directed developers to order a physical test card for sandbox testing (L31–35).
- The Kotlin example used `stripeterminal-core` and `stripeterminal-taptopay` version `5.4.1`. Terminal Tap to Pay ran in a dedicated process with a second `Application` instance. Developers could check `TapToPay.isInTapToPayProcess()` to skip application initialization in that process and avoid unexpected errors (L37–69).
- For security reasons, the app could not create the Customer or SetupIntent. The server endpoint retrieved the Customer, created a SetupIntent with the Customer ID and `card_present`, and returned its client secret to the app. Without `card_present`, the tapped card would not be saved on the customer’s account (L71–99).
- The guide named the required callback `createCardPresentSetupIntentCallback`. The Kotlin builder example used `.createCardPresentSetupIntent` and returned `Result.success` with the client secret or `Result.failure` with the exception. After the tap, Stripe attached the payment method to the resulting SetupIntent and saved the card for future use (L101–121).
- On a supported device, simulated-reader testing used a sandbox API key and a debuggable app build. Real NFC reader testing used a production app build and physical test cards (L123–128).
- Customers could optionally enroll in Link after saving the tapped card (L130–134).

## Related

- [[stripe]]
- [[stripe-inapp-payments]]

## Raw Sources

- [[raw/stripe-payments-mobile-tap-to-add-2026-11-07|payments/mobile/tap-to-add · 2026-11-07]]
