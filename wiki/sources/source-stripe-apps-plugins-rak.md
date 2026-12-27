---
title: "Stripe — Migrate a plugin to a restricted API key app"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/plugins/rak"
raw_files:
  - "stripe-stripe-apps-plugins-rak-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how plugin developers could migrate existing plugins and users to restricted API key (RAK) authentication through Stripe Apps. It stated that since September 30, 2024, all new and existing plugin developers had been required to use restricted API keys, OAuth 2.0 or Stripe Connect. The guide covered app creation, testing, distribution, retirement of previous secret keys and conditional payment security requirements.

## Key takeaways and detail locators

- **Account restrictions.** Developers using Connect who wanted to migrate an existing plugin through Stripe Apps had to create a new Stripe account. Marketplace publication required an activated account without Connect enabled. Each account could have one public app alongside multiple private apps. Publishing another public app required another account. (L9–17, L48–50)
- **Development prerequisites.** This migration guide specified Stripe CLI 1.12.4 or newer, Node.js 14 or newer and the Apps CLI plugin 1.19.0 or newer. It recommended an Active LTS Node.js release of 18 or later. It used `stripe apps create <app-name> --template restricted-api-key-app`. These instructions were specific to the migration guide, which did not reconcile them with the separate app creation tutorial. (L39–76)
- **Authentication choice.** Developers were instructed to follow the naming restrictions, add required permissions and provide setup instructions in the template’s settings view. Uploading the RAK app made its API authentication method irreversible. (L79–86)
- **General sandbox testing.** For private apps, developers logged in to the sandbox with the CLI, uploaded the app there and installed or changed versions in its Dashboard. For public apps, they enabled general sandbox support, uploaded the updated app to their live account and opened that version’s external test link in a general sandbox. Both paths used the installed app’s settings to retrieve the restricted key for testing. (L88–96)
- **Public app testing.** Before publication, the guide directed developers to test with other live accounts and allowed invitations to up to 25 users. Installation required Apps administrator rights, after which all account members could use the test app. Changing the selected test version updated all current test users. Marketplace publication followed review and approval. (L98–115)
- **Existing users.** Developers had to migrate existing users after migrating the plugin. The guide advised using the same install link across onboarding, documentation and communications. Users installed the app and pasted their restricted key into the website or plugin configuration. Developers were to delete each user’s previous secret API key only after installation and receipt of the new restricted key, track progress where possible and follow up with remaining users. (L117–132)
- **Payment data.** For apps helping users process payments, the guide identified Stripe users’ PCI obligations for storing, processing and transmitting card data. Developers making API calls on their behalf had to use client-side tokenization. Customers submitted information directly to Stripe from their browser or mobile app, and Stripe returned a token to the developer so sensitive card data stayed off the Stripe user’s server. The guide recommended Elements or Checkout for browser forms and directed backend-only plugins to document how users should tokenize payment details with either option. (L142–159)
- **HTTPS.** Plugins presenting browser payment forms had to verify that the form was served over HTTPS and show a clear error if it was insecure. Plugins with a frontend were directed to check HTTPS from the browser. The Express and browser JavaScript snippets were examples. (L171–199)
- **Other migration routes.** The guide linked to the Stripe Apps or Stripe Connect migration decision guide and the separate OAuth app migration guide. (L201–204)

> [!warning] Contradiction
> This migration guide and the [[source-stripe-apps-create-app|app creation tutorial]] gave different minimum tool versions and app creation commands. The November 7 captures did not reconcile those instructions.

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-plugins-rak-2026-11-07|stripe-apps/plugins/rak · 2026-11-07]]
