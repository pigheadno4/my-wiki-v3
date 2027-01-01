---
title: "Stripe — Accept in-person payments without writing code"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/no-code/in-person"
raw_files:
  - "stripe-no-code-in-person-2026-12-29.md"
  - "stripe-no-code-in-person-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Accept in-person payments without writing code

Stripe’s December 29, 2026 guide explains how merchants operating in supported countries can collect in-person payments without code using the Dashboard mobile app, the dedicated Terminal app or standalone mode on a compatible Terminal reader. It lists both the Terminal app and standalone mode in public preview.

Operate in a supported country and set up and activate a Stripe account if you’re new to Stripe.

- **Terminal app** — Download the app on a supported iPhone or Android device with Tap to Pay, sign in, select the account and location, enter the amount and collect payment with Tap to Pay.
- **Dashboard** — Enable location permissions and NFC. Use a supported Android device or an iPhone XS or later with a passcode and iCloud sign-in. Choose **Charge a card or send an invoice**, enter the amount and select **Tap to Pay**. The confirmation page signals success. If you can’t accept a Tap to Pay payment in the app, you can enter the customer’s card details manually.
- **Standalone mode** — Enable the mode and reboot a compatible Stripe Reader S700/S710 or Verifone V660p. Tap the splash screen, enter one or more amounts and collect payment by card, digital wallet or another supported method.

Online minimum and maximum charge amounts also apply to in-person payments. Limits vary by currency and payment method. The guide states that Strong Customer Authentication is required for customer-initiated electronic payments within the European Economic Area.

The November 7, 2026 guide described the Terminal app as a private preview with access requested by email and compared only Dashboard and standalone mode (lines 11–15, 24–41). The December 29, 2026 guide labels the app public preview, adds it to the comparison table and gives instructions for downloading it, signing in, selecting the account and location and collecting payment (lines 11–13, 22–27, 49–51). Dashboard collection and manual entry, standalone reader collection, charge limits and authentication guidance remain unchanged (November 7, lines 47–71, 85–91 and December 29, lines 33–47, 53–61, 75–81).

Evidence — [[raw/stripe-no-code-in-person-2026-12-29|Accept in-person payments without writing code, December 29]] · December 29, 2026, Before you begin, lines 15–31, and Stripe Terminal app, lines 49–51. See lines 33–47 for Dashboard, 53–61 for standalone mode and 75–81 for charge limits and authentication.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-no-code-in-person-2026-12-29|December 29, 2026 · Accept in-person payments without writing code]]

- [[raw/stripe-no-code-in-person-2026-11-07|no-code/in-person · 2026-11-07]]
