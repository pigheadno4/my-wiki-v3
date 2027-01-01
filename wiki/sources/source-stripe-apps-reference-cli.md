---
title: "Stripe — Apps CLI reference"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/cli"
raw_files:
  - "stripe-stripe-apps-reference-cli-2026-12-29.md"
  - "stripe-stripe-apps-reference-cli-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · Stripe Apps CLI reference

The Stripe Apps CLI lets developers create, develop, configure and upload apps. `update-public-id` changes the app’s ID without uploading anything or changing installed versions and, with Apps plugin 1.29.0 or later, updates the local manifest in the directory where it runs (Upload and install your Stripe App, December 29, 2026, L82).

- Use Stripe CLI 1.8.11 or newer, sign in to the CLI and Dashboard with the same account, and install the Apps plugin with `stripe plugin install apps`. Enable local network access before viewing the app in the Dashboard.
- Pass the requested app ID as `<public_id>`. `update-public-id` uses test credentials by default. Use `--live` for live credentials and `--yes` to skip confirmation. Non-interactive and JSON runs require `--yes`. The separate Apps plugin 1.25.0 minimum applies only to subsequent uploads of versioned custom objects with an existing group under an earlier app ID (Upload and install your Stripe App, December 29, 2026, L90–92).

The November 7, 2026 command table omitted `update-public-id` (L41–53). The December 29, 2026 table added it with credential, confirmation and installation details (L53). Upload and install your Stripe App, December 29, 2026, L82, qualifies the local manifest update with Apps plugin 1.29.0 or later. Setup, development, configuration and upload instructions stayed the same in both CLI references (L11–52).

Evidence — [[raw/stripe-stripe-apps-reference-cli-2026-12-29|Stripe Apps CLI reference, December 29]] · Before you begin L11–23, plugin installation and upgrade L25–39, Command overview L41–54, especially L53. Upload and install your Stripe App, December 29, 2026, L82 and L90–92.

Related December 29 guidance — [[source-stripe-apps-upload-install-app#December 29, 2026 · Upload and install your Stripe App|Upload and install your Stripe App]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Stripe Apps CLI reference documented plugin installation, upgrades and terminal commands for creating full-page apps, developing them locally, managing configuration and uploading apps for review.

## Key takeaways and detail locators

- The reference required Stripe CLI 1.8.11 or newer and the same account for Dashboard and CLI login. This minimum applied to the documented CLI workflow. The reference did not specify a minimum Apps plugin version (L11–23).
- The installation and upgrade commands were `stripe plugin install apps` and `stripe plugin upgrade apps`. The plugin’s `version` command reported its own version (L25–39, L53).
- `create` created a full-page app. `start` launched a development server for Dashboard viewing and accepted `--manifest` to load an extended manifest. Stripe instructed developers to enable local network access before viewing the app (L45–46).
- `add` and `remove` managed building blocks, with `remove` deleting a building block from `stripe-app.json`. `grant` and `revoke` controlled configuration access, and `set` changed a manifest configuration value (L47–51).
- `upload` uploaded the app for subsequent submission for review (L52).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-cli-2026-12-29|December 29, 2026 · Stripe Apps CLI reference]]

- [[raw/stripe-stripe-apps-reference-cli-2026-11-07|stripe-apps/reference/cli · 2026-11-07]]
