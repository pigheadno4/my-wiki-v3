---
title: "Stripe — Point-to-point encryption (P2PE) and Connect"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/terminal/encryption/p2pe-connect"
raw_files:
  - "stripe-terminal-encryption-p2pe-connect-2026-12-29.md"
---

## December 29, 2026 · Point-to-point encryption (P2PE) and Connect

For Stripe Terminal Connect integrations, the charge type and reader owner determine whose point-to-point encryption (P2PE) settings apply. The platform controls whether connected accounts can configure P2PE.

- Direct charges on connected-account-owned readers use the connected account’s settings. Direct and destination charges on platform-owned readers use the platform’s settings.
- In the platform Dashboard, go to **Settings** > **Connect** > **Terminal encryption** and click **Allow P2PE enablement**. If Stripe identifies noncompliant Apps on Devices deployments, make every platform deployment P2PE compliant and resubmit the request.
- To prevent future enablement, first disable P2PE on all connected accounts, then click **Disallow P2PE enablement** in the same Dashboard section.

Evidence — [[raw/stripe-terminal-encryption-p2pe-connect-2026-12-29|Point-to-point encryption (P2PE) and Connect, December 29]] · Lines 9–17 cover charge types and reader ownership. Lines 19–25 cover platform permission and deployment compliance. Lines 27–29 cover disabling P2PE before withdrawing permission.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-encryption-p2pe-connect-2026-12-29|December 29, 2026 · Point-to-point encryption (P2PE) and Connect]]

