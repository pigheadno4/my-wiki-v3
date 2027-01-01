---
title: "Stripe — Migrate a plugin to an OAuth 2.0 app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/plugins/oauth"
raw_files:
  - "stripe-stripe-apps-plugins-oauth-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how plugin developers could replace user-supplied standard API keys with a public Stripe app using OAuth 2.0. It documented a September 30, 2024 requirement for all existing and new plugin developers to use restricted API keys, OAuth 2.0 or Stripe Connect. It covered app configuration, testing, publication, migration of existing users and safeguards for plugins that process payments.

## Key takeaways and detail locators

- Developers using Connect had to create a new Stripe account to migrate an existing plugin through Stripe Apps. Marketplace publication required an activated account without Connect enabled. Each account could have one public app alongside multiple private apps. Publishing another public app required another account (L17–19, L50–52).
- The guide specified Stripe CLI 1.12.4 or later, Node.js 14 or later and Apps CLI plugin 1.19.0 or later. It recommended an Active LTS Node.js release of 18 or later and used `stripe apps create` for app creation (L41–75).

> [!warning] Contradiction
> The separate [[source-stripe-apps-create-app|app creation tutorial]] specified newer minimum CLI and Node.js versions and a different generation command. The migration guide did not reconcile those instructions with its own setup steps (L41–75).

- The manifest required `stripe_api_access_type` set to `oauth`, `distribution_type` set to `public` and `allowed_redirect_uris` with the default redirect first. Developers had to grant the necessary permissions. UI extensions were optional. Uploading the OAuth app fixed its API authentication method permanently (L81–110).
- The manifest callback had to receive the authorization code. The developer had to use their secret key to exchange that code for access and refresh tokens for the user’s account, then periodically use the refresh token to obtain a new access token (L112–117).
- External testing allowed open or invitation-only link access. Installing the test version required Apps administrator rights, after which all account members could use it. Changing the selected test version updated all current test users (L119–131).
- Marketplace publication followed review and approval. Developers had to use the OAuth install link for the target environment consistently across their product and communications. General sandbox installation required enabling general sandbox support first and then using the sandbox link (L133–147).
- Developers had to notify existing users to reconnect through the OAuth install link and delete each user’s previous secret API key only after that user installed the app and completed OAuth. The guide encouraged tracking migration where possible and following up with remaining users (L149–155).
- For plugins helping users process payments, Stripe users remained subject to PCI compliance. The guide required client-side tokenization of card data. Customers submitted information directly to Stripe through their browser or mobile app, and the plugin received a token so sensitive data stayed off the Stripe user’s server. Stripe recommended Elements or Checkout for browser forms. Backend-only plugins were to document how users should tokenize payment details with Elements or Checkout (L165–182).
- Browser payment forms had to check for HTTPS and present a clear error if the connection was insecure. Plugins with a front end were to check HTTPS from the browser. The guide included Express and browser JavaScript examples (L194–222).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-plugins-oauth-2026-11-07|stripe-apps/plugins/oauth · 2026-11-07]]
