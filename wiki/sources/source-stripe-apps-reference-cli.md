---
title: "Stripe — Apps CLI reference"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/cli"
raw_files:
  - "stripe-stripe-apps-reference-cli-2026-11-07.md"
tags: [stripe, apps]
---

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

- [[raw/stripe-stripe-apps-reference-cli-2026-11-07|stripe-apps/reference/cli · 2026-11-07]]
