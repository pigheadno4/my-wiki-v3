---
title: "Stripe — Migrating a plugin to Stripe Apps or Stripe Connect"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/plugins/decide-migration"
raw_files:
  - "stripe-stripe-apps-plugins-decide-migration-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide covered third-party plugins that required users’ secret API keys. It stated that from September 30, 2024, all new and existing plugin developers had to switch to OAuth 2.0, restricted API keys or Stripe Connect. Integrations already using Stripe Apps or Connect and their users were exempt. The guide compared migration paths by account ownership, hosting, authentication and webhook needs (L9–23).

## Key takeaways and detail locators

- **Choosing a platform.** The guide favored Connect for centralized platforms and marketplaces onboarding new businesses, embedding payments or managing money movement. It favored Apps for third-party tools serving existing merchants, including users of other platforms. It said Apps could be installed on most Stripe accounts regardless of other platform connections (L19–36).
- **Connect account and server constraints.** The guide said a business could connect to only one Connect platform at a time and that businesses with existing Stripe accounts needed new accounts to join the developer’s platform. Developers needed a hosted web service to store their API key securely and manage connected accounts. Requests using the platform key had to originate on the developer’s servers and identify the connected account with `Stripe-Account` (L56–60).
- **Connect tokens.** For per-account access tokens, this guide directed developers to use the Accounts v1 API instead of OAuth 2.0. It said either the developer’s or the customer’s servers could make requests using those tokens (L58).
- **Apps platform authentication and OAuth 2.0.** The guide recommended both for security and streamlined onboarding. Both supported central webhook configuration and required gated-feature access to be granted only once to the developer’s account. Platform authentication was the default and required a central backend using the developer’s key and account header. OAuth required a central backend to start the flow and receive tokens, account tracking and storage of each account’s access and refresh tokens (L70–98, L107).
- **Self-hosted plugins.** Platform authentication was unsuitable for self-hosting. OAuth required extra work, including a central service to register users, store their backend URLs and proxy tokens. The guide favored Apps restricted API keys for this case because developers could avoid storing their secret key on untrusted servers (L38–41, L86–97).
- **Apps restricted API keys.** Installation automatically generated a unique, permission-limited key for each app. Users still had to copy it into the integration and configure their own webhooks if needed. Central webhook management was unavailable with this method, and each installing account needed separate approval for gated features (L74, L99–105).
- **Manual fallback.** The guide limited manual setup to custom functionality unsupported by both Connect and Apps. For access through another platform to its connected accounts, it identified manually created restricted keys as the only supported option and required users to grant the relevant connected-account permissions. Developers had to document minimum permissions and validate that supplied keys began with `rk_` rather than `sk_`. Documenting webhook setup was optional (L23, L49–50, L114–124).
- **Migration instructions.** The guide linked separately to [Migrate a plugin to an OAuth app](https://docs.stripe.com/stripe-apps/plugins/oauth.md) and [Migrate a plugin to a RAK app](https://docs.stripe.com/stripe-apps/plugins/rak.md) (L109–112).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-plugins-decide-migration-2026-11-07|stripe-apps/plugins/decide-migration · 2026-11-07]]
