---
title: "Stripe — Configure the Payment Sidecar app for Aptos One"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/aptos/aptos-one/configuration"
raw_files:
  - "stripe-use-stripe-apps-aptos-aptos-one-configuration-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide described post-installation configuration of the Stripe Payment Sidecar app for Aptos One. It covered registering the app as a payment device in Aptos One Solution Builder, configuring Stripe API keys and setting up a physical Terminal reader or simulated mode for testing.

## Key takeaways and detail locators

- Registration in Aptos One Solution Builder was required before the app could communicate with the Aptos One SSA. Under **Peripherals** > **Payment Application Device**, the guide specified Device Type `Payment Application Device`, Description `Payment Sidecar App Stripe`, ID `payment-psa-stripe` and Vendor Class `PaymentApplicationDevice`. (L16–L28)
- The device’s `urlScheme` setting was `aptos-payment-sidecar-payment-stripe` for launching and communicating with the Stripe Payment Sidecar app. If unset, it defaulted to `aptos-payment-sidecar`. (L30–L34)
- For Interac payments in Canada only, the guide specified setting both **Custom card type** and **Payment Method Keys** to `Interac` under **vendorConfiguration** > **Custom card type to payment method mapping**. (L36–L46)
- Before configuring the app, the person performing setup needed to enable Terminal on their Stripe account and verify that they had administrator permissions to access API keys. The app guided them through setup on first launch. (L48–L59)
- Test mode used a `pk_test_` publishable key and an `rk_test_` restricted key. Live mode used `pk_live_` and `rk_live_`, respectively. The app checked the publishable key’s format before saving, then tested the Stripe API connection before the user saved the restricted key. An invalid restricted key produced an error and could be entered again. (L61–L81)
- Saving both keys opened **Terminal Setup**. For a physical reader, the user registered it in the Stripe Dashboard, entered its `Terminal ID` and `Location ID` in the app and tapped **Save**. For testing, the user could instead enable **Simulated mode** and tap **Save**. (L83–L97)
- After setup, the main screen showed API key configuration status, Terminal connection status and physical or simulated mode. The app saved the configuration automatically and went directly to the main screen on subsequent launches only if everything was properly configured. Users could reconfigure through **Reset Keys** in **Settings** or the **Terminal** menu. (L99–L107)

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-aptos-aptos-one-configuration-2026-11-07|use-stripe-apps/aptos/aptos-one/configuration · 2026-11-07]]
