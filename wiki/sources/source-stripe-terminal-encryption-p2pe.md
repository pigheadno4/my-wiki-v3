---
title: "Stripe — Use point-to-point encryption (P2PE)"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-terminal]
canonical_url: "https://docs.stripe.com/terminal/encryption/p2pe"
raw_files:
  - "stripe-terminal-encryption-p2pe-2026-12-29.md"
---

## December 29, 2026 · Use point-to-point encryption (P2PE)

The December 29, 2026 Stripe Terminal guide explains how to enable point-to-point encryption (P2PE) in the Dashboard and apply it by rebooting readers. Connect users must first verify charge type and reader ownership compatibility, and existing Apps on Devices users must resolve noncompliant deployments before enablement.

- Go to **Settings** > **Terminal** > **Encryption** and select **Enable P2PE**. Reboot readers after enablement.
- For Apps on Devices, Stripe must manually review and approve each compliant app version. For each app with a previously auto-approved version, upload a new version and submit it for manual review. After approval, make each deployment mandatory so readers install it the next time they turn on. Roll it out to every reader in its deploy group. Once all deployments finish, select **Re-check and enable** in the encryption settings.
- Once you request enablement, Stripe manually reviews all new app versions and blocks noncompliant versions from new deployments.
- Select **Disable** in the encryption settings to cancel an enablement request or disable P2PE for the account. Terminal continues using end-to-end encryption after P2PE is disabled.

Evidence — [[raw/stripe-terminal-encryption-p2pe-2026-12-29|Use point-to-point encryption (P2PE), December 29]] · December 29, 2026 capture, Connect integrations L9–11, Enable P2PE L13–19, Make your deployments P2PE compliant L21–28, Disable P2PE L30–32.

## Related

[[stripe]] · [[stripe-terminal]]

## Raw Sources

- [[raw/stripe-terminal-encryption-p2pe-2026-12-29|December 29, 2026 · Use point-to-point encryption (P2PE)]]

