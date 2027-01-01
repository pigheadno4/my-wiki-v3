---
title: "Stripe — Create Express accounts with Stripe pricing and negative balance liability in Accounts v2"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-accounts-v2]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v2-stripe-owned-pricing-negative-balance-liability"
raw_files:
  - "stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-12-29.md"
---

## December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v2

The November 18, 2026 Endive release documents how platforms can create Accounts v2 Express connected accounts with either Stripe or the platform controlling direct-charge pricing. In both configurations, Stripe manages credit and fraud risk and assumes unrecoverable negative balances on the connected account, while the platform remains responsible for its own negative balances.

- Set `dashboard` to `express`. Under `defaults.responsibilities`, set `losses_collector` to `stripe` for both options. Choose `fees_collector` when adding the merchant configuration because responsibilities cannot be updated later.
- With `fees_collector` set to `stripe`, Stripe collects fees directly from the connected account and requires `losses_collector` to be `stripe`. With `fees_collector` set to `application`, Stripe collects payment fees from the platform, which sets its own fees for connected accounts.
- These pricing options exclude destination charges and separate charges and transfers. Managed Risk protection requires direct charges. Consult the linked Managed Risk guide for integration requirements.
- Platforms can close these accounts with `POST /v2/core/accounts/:id/close`.
- For `2026-11-18.endive`, SDK users should upgrade to the corresponding SDK version. Integrations without an SDK should include `Stripe-Version: 2026-11-18.endive` in API requests. Upgrade webhook endpoint versions and test the integration, including Connect where applicable.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-12-29|Create Express accounts with Stripe pricing and negative balance liability in Accounts v2, December 29]] · What’s new, lines 9–18. Impact, lines 22–28. Upgrade, REST API and language-specific SDK instructions, lines 32–118.

## Related

[[stripe]] · [[stripe-accounts-v2]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability-2026-12-29|December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v2]]

