---
title: "Stripe — App for Oracle Opera"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/opera/overview"
raw_files:
  - "stripe-use-stripe-apps-oracle-opera-overview-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 overview described how hotels using Oracle Opera as their property management system could accept in-person payments through Stripe Terminal. After installation and configuration in Opera, transactions linked directly to the hotel’s Stripe account (L5–L9).

## Key takeaways and detail locators

- Hotels needed a Stripe account and a supported internet-connected reader. The guide listed Stripe Reader S700, S710 and T600, WisePOS E and Verifone readers. A simulated reader allowed testing without physical hardware. Hotels were to set up Terminal before installing and configuring the app (L13–L15).
- The documented capabilities included sales, refunds, customer information collection, incremental authorizations, payment in customers’ local currencies and secure corporate payment identification (L18–L27).
- Minimum versions were Oracle Payment Interface 22.0 on-premises, Opera V5 5.5.0.24.4 on-premises, Opera V5 Hosted 5.5.0.25.8, Opera Cloud 1.20.16 and legacy Opera Cloud 19.4. Properties running earlier versions were to confirm backward compatibility and correct configuration with their Oracle representative before installation (L31–L39).
- Hotels were to contact their Stripe account executive or Stripe Support at project start so Stripe could enable the necessary account features before launch. Required capabilities included server-driven payment collection and confirmation, expired-card tokenization for card updater and bulk payment method creation. Depending on the use case, Stripe might also need to enable unlinked refunds, mail or telephone orders, dynamic currency conversion (DCC) or the secure corporate payment exemption for online travel agency virtual card numbers (L16, L64–L66).
- The app added Opera context to PaymentIntent metadata for reconciliation. The app generated a unique `RRN` for each transaction. For refunds and reversals, `OriginalRRN` identified the original transaction. The metadata table also covered guest, reservation, property, operator and workstation details (L43–L57).
- `IsDCC` indicated whether DCC applied. Only transactions using DCC included `SettleAmount`, `MerchantMarkUp`, `ConversionRate` and `FXTimestamp` (L58–L62).
- If a booking site saved payment methods to Opera, the hotel was to integrate that site with Stripe Checkout or the Payment Element before switching payment service providers. This included sites connected through Oracle Hospitality Integration Platform. When saving Stripe payment method IDs to Opera, the hotel was to replace the `pm_` prefix with `pmu` because Opera did not accept underscores (L68–L72).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-opera-overview-2026-11-07|use-stripe-apps/oracle/opera/overview · 2026-11-07]]
