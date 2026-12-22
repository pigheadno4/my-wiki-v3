---
title: "Stripe — Accept in-person payments without writing code"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/in-person"
raw_files:
  - "stripe-no-code-in-person-2026-11-07.md"
tags: [stripe, terminal]
---

## Overview

The November 7, 2026 guide describes three no-code options for accepting in-person payments in supported countries. Merchants can use Tap to Pay in the Stripe Dashboard mobile app, standalone mode on a compatible Terminal reader (public preview), or the dedicated Stripe Terminal app for iPhone and Android (private preview). The guide explains how to collect payments through Dashboard and standalone mode and how to request Terminal app access.

## Key takeaways and detail locators

- **Account and country requirements** (`Before you begin`). New Stripe users must set up and activate an account. The guide describes the iOS and Android Dashboard app as available wherever Tap to Pay is supported and standalone mode as available wherever Terminal readers are supported.
- **Dashboard setup** (`Accept in-person payments without writing code`, `Before you begin`, `Enable NFC`). Download the Dashboard app, sign in with a Stripe account, grant location permissions and enable NFC. Use a supported Android device or an iPhone XS or later with a passcode and iCloud sign-in. The requirements table links to supported iOS versions and Android devices.
- **Dashboard payment and fallback** (`Tap to Pay with Stripe Dashboard`). From any tab, tap **+**, select **Charge a card or send an invoice**, enter the amount and choose **Tap to Pay**. When the symbol appears, prompt the customer to tap their card. The confirmation page signals successful completion. If Tap to Pay cannot be used, return to **Charge a card or send an invoice** and enter the customer’s card information manually.
- **Standalone reader setup and collection** (`Before you begin`, `Standalone mode`). The guide lists Stripe Reader S700/S710 and Verifone V660p as compatible readers. Enable standalone mode and reboot the reader, then tap the splash screen. Enter one amount or use **+** to add multiple amounts. The customer can tap, insert or swipe a card, tap a digital wallet or use another supported payment method.
- **Dedicated Terminal app** (`Accept in-person payments without writing code`). The private preview supports Tap to Pay on iPhone and Android. Request access by emailing `terminal-ready-made-apps@stripe.com`.
- **Charge limits and authentication** (`Standalone mode`, `Charge limits`, `Strong Customer Authentication`). The guide says in-person payments have the same minimum and maximum charge amounts as online payments. Limits vary by currency and payment method. It states that Strong Customer Authentication is required for customer-initiated electronic payments within the European Economic Area.
- **Payment Links** (`Other ways to accept in-person payments`). Merchants can also create a payment link and have customers scan its QR code to pay.

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-no-code-in-person-2026-11-07|no-code/in-person · 2026-11-07]]
