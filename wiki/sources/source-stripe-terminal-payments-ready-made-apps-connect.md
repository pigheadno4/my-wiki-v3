---
title: "Stripe — Use standalone mode with Connect"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/payments/ready-made-apps/connect"
raw_files:
  - "stripe-terminal-payments-ready-made-apps-connect-2026-12-29.md"
  - "stripe-terminal-payments-ready-made-apps-connect-2026-11-07.md"
tags: [stripe, terminal]
---

## December 29, 2026 · Use standalone mode with Connect

Connect platforms can provision Stripe Terminal readers so connected accounts can accept in-person payments without writing code. For ready-made payments, Connect requires standalone mode on a reader. The Stripe Terminal app doesn’t support it.

- Enable standalone mode through a Configuration applied to the reader’s Location. Register the reader to the connected account for direct charges or to the platform for destination charges or separate charges and transfers (L17–28, L32–38).
- For destination charges, set `standalone[payment_settings][connect][account]` to the connected account ID and enable `use_as_transfer_destination` for automatic transfer after capture. Optionally enable `use_as_settlement_merchant` to make that account the business of record. For separate charges and transfers, the platform creates transfers after capture. Neither direct charges nor separate charges and transfers require additional standalone Connect configuration (L32, L42–47, L61).
- When the platform pays Stripe fees, Platform pricing tool availability depends on charge type, pricing model and payment method. For direct charges where the platform doesn’t pay Stripe fees, contact sales about revenue share eligibility (L67–68).

The November 7, 2026 guide routed platforms through **Manage locations** and the **Standalone mode** filter, ending with **Done** and **Apply changes** (L47–55). The December 29, 2026 guide explicitly excludes the Stripe Terminal app and describes platform Dashboard controls for default or location-specific custom settings under **Ready-made apps** > **Ready-made payments**. Both routing controls share one **Account** value, and custom settings have a separate confirmation step (L13, L49–57). Reader registration, charge routing and fee guidance stayed the same (November 7 L15–45, L57–66 and December 29 L17–47, L59–68).

Evidence — [[raw/stripe-terminal-payments-ready-made-apps-connect-2026-12-29|Use standalone mode with Connect, December 29]] · December 29, 2026 L13 for the app restriction and Destination charges → Dashboard L49–57 for platform routing controls and confirmation steps.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described how Connect platforms could provision Terminal readers for connected accounts to accept in-person payments in standalone mode without writing code. Reader registration determined which account received the charge, while the platform’s routing configuration distinguished automatic destination transfers from separate transfers after capture.

## Key takeaways and detail locators

- The platform enabled standalone mode through a Configuration applied to the reader’s Location. Connect settings belonged under `standalone.payment_settings.connect` (L9–18).
- **Direct charges** used a reader registered to the connected account. Payments were created on that account without additional standalone Connect configuration. Registration options included the `Stripe-Account` API header, Dashboard **View as**, or registration by the connected account itself (L24, L28–36).
- **Destination charges** used a platform-registered reader and created payments on the platform. The platform set `standalone[payment_settings][connect][account]` to the connected account ID and enabled `use_as_transfer_destination` for automatic transfer after capture. Enabling `use_as_settlement_merchant` was optional and made the connected account the business of record. The Dashboard configuration steps appear at L47–55 (L25, L38–45).
- **Separate charges and transfers** also used a platform-registered reader. The platform created one or more transfers after capture because the payment had no automatic transfer. No additional standalone Connect configuration was needed. The guide described optionally setting `transfer_group` on the PaymentIntent metadata after creation to associate related payments and transfers (L26, L57–59).
- **Platform fees** depended on who paid Stripe fees. The guide recommended the no-code Platform pricing tool when the platform paid them, subject to charge type, pricing model and payment method. For direct charges where the platform did not pay Stripe fees, it described revenue share as Stripe paying the platform a portion of the connected accounts’ processing fees and directed platforms to sales for eligibility (L61–66).

## Related

- [[stripe]]
- [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-payments-ready-made-apps-connect-2026-12-29|December 29, 2026 · Use standalone mode with Connect]]

- [[raw/stripe-terminal-payments-ready-made-apps-connect-2026-11-07|terminal/payments/ready-made-apps/connect · 2026-11-07]]
