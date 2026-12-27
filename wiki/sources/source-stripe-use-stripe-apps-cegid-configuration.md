---
title: "Stripe — Configure the Stripe app for Cegid Y2 Back Office"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/cegid/configuration"
raw_files:
  - "stripe-use-stripe-apps-cegid-configuration-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide described how to configure the installed Stripe app for Cegid in Y2 Back Office for a Stripe Terminal integration. It covered payment methods, register and reader settings, refunds, receipts, service configuration and optional offline payments (L5–L13, L53–L61, L147–L176, L193–L206, L262–L291).

## Key takeaways and detail locators

- Create a bank card payment method with a unique three-character code. Select **mixed** to allow refunds, enable **Send amount to EPT**, set the required **General** accounting field to `41100000` and enable the method at the register in the store’s base currency (L19–L47).
- Configure the register’s electronic payment terminal (EPT) with DLL `MWC.EFT.Stripe` and driver `StripeCPOSModule`. Communication settings include the local directory, Stripe API secret key, location ID and device serial number as the **Stripe Terminal ID**. The Dashboard lookup table lists the reader ID separately and advises periodic secret key rotation (L53–L78, L275–L285).
- **Off** means trading through a standalone Stripe account. **Direct** pairs a Standard connected account with direct charges. **Destination** pairs Express or Custom connected accounts with destination charges. The guide distinguished the connected trading account ID from the Connect platform’s account ID and showed **Destination** as an example (L79–L83).
- Merchant options included Interac in Canada only, WeChat Pay and dynamic currency conversion. Enabling currency conversion automatically applied an exchange rate to the amount payable in the cardholder’s currency (L85–L97).
- Enable **Use a payment method trigger** and select an existing trigger or create one using `MP_ENVOIPEFO` equal to `X`. Authorize each payment method on each register before creating its sales-screen button. Enable authorization on entry and payment modification, allocate a transaction number and set its length to `6` (L135–L155, L168–L191).
- For receipt refunds using tokens, **Automatic** refunds the original payment method. **With confirmation** lets the cashier choose the original or an alternative method. **No** disables referenced refunds (L157–L166).
- Export register settings for every reader in the store and repeat after any EPT setting changes to connect the POS to the reader and support offline mode. The confirmation message indicates that the export finished. It provides no evidence of payment success (L193–L202).
- **Off** suppresses the cardholder receipt. **Integrated** includes it in the register receipt while the merchant receipt prints as usual. **Separated** prints both separately. Match the configured width to the receipt template. The printing example used 40 characters, while the template field’s default length was 42. The guide directed users to work with a qualified Cegid consultant to amend the SQL query and add the print fields in the same band (L115–L127, L204–L241, L243–L260).
- The service defaulted to localhost on port `13233`. The read timeout determines how long to wait before returning an error, and the poll interval determines how often the module checks for a response. The guide gave 60 seconds and 3 seconds respectively as examples. Settings that differ from the defaults require service configuration in `MWCStripeDriverService.exe.config` (L106–L113, L262–L273).
- For optional offline acceptance, enable **Offline mode** in the Dashboard at each intended Terminal location so readers can store payments during connectivity disruptions. The EPT limits use major currency units per transaction and per offline session. The session total resets when connectivity returns. The guide showed `100` and `2000` as examples (L99–L104, L287–L291).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-cegid-configuration-2026-11-07|use-stripe-apps/cegid/configuration · 2026-11-07]]
