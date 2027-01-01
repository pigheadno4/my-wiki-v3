---
title: "Stripe — Create Express accounts with Stripe pricing and negative balance liability in Accounts v1"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-connect-accounts]
canonical_url: "https://docs.stripe.com/changelog/endive/2026-11-18/express-accounts-v1-stripe-owned-pricing-negative-balance-liability"
raw_files:
  - "stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-12-29.md"
---

## December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v1

The November 18, 2026 release `2026-11-18.endive` documents how Connect platforms can create Accounts v1 Express connected accounts with either Stripe-owned or platform-owned pricing while Stripe manages credit and fraud risk and assumes unrecoverable negative balances on the connected account. The platform remains liable for negative balances on its own account.

- At creation, set `controller.stripe_dashboard.type=express`, `controller.requirement_collection=stripe` and `controller.losses.payments=stripe` for either pricing model.
- Set `controller.fees.payer=account` for Stripe-owned pricing, where Stripe collects fees from the connected account. This payer requires `controller.losses.payments=stripe`. Set `controller.fees.payer=application` for platform-owned pricing, where Stripe collects fees from the platform and the platform sets its own charges to connected accounts.
- These fee settings apply only to direct charges. They exclude destination charges and separate charges and transfers. Use direct charges for Managed Risk protection and consult the linked Managed Risk integration requirements.
- Accounts v1 cannot change the fee payer or negative balance liability after creation. The release also documents deletion of these accounts.
- For the upgrade, use the corresponding SDK or send `Stripe-Version: 2026-11-18.endive` without an SDK. Upgrade webhook endpoint versions and test the integration, including Connect.

Evidence — [[raw/stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-12-29|Create Express accounts with Stripe pricing and negative balance liability in Accounts v1, December 29]] · What’s new, lines 9–18. Impact, lines 22–28. Upgrade, REST API and language-specific SDK instructions, lines 32–118.

## Related

[[stripe]] · [[stripe-connect-accounts]]

## Raw Sources

- [[raw/stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability-2026-12-29|December 29, 2026 · Create Express accounts with Stripe pricing and negative balance liability in Accounts v1]]

