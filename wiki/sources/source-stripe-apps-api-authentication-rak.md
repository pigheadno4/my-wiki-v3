---
title: "Stripe — Restricted API key authentication for Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/api-authentication/rak"
raw_files:
  - "stripe-stripe-apps-api-authentication-rak-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 Stripe Apps guide described how installing users could generate a restricted API key (RAK) with the app’s predefined permissions and supply it to an integration. It covered app configuration, sandbox testing, live key visibility and recovery for installations in the developer’s own account.

## Key takeaways and detail locators

- Integrations that previously asked users for secret keys might be able to switch to a RAK app without changing backend authorization code. Users still had to select an account, accept the app’s permissions, generate the key on the app settings page and copy it to the integration. They did not need to select individual key permissions. (L9–16, L20, L25–31)
- RAK authentication supported the app settings page. UI extensions might malfunction and lacked access to additional Dashboard context. (L21)
- Developers could use the `restricted-api-key-app` template or set an existing app’s API access type to `restricted_api_key`, add the required permissions and configure the settings page. **Uploading the RAK app locked its API authentication method.** (L34–63)
- For private apps, developers logged in to a general sandbox through the CLI, uploaded the app there and installed or changed the version from the sandbox Dashboard’s **Created apps** page. For public apps, they enabled general sandbox support, uploaded the updated app to their live account and opened that version’s external test link in a general sandbox. The guide also directed public app developers to external testing for a different Stripe account. (L67–72, L90)
- Under **View API keys**, sandbox users could select **Reveal key**. In live mode, **Generate new key** displayed the key only until the dialog closed. **Roll key** replaced it. The guide instructed users to store the copied key securely, for example in an environment variable or secrets manager, and never embed it in code. (L74–84)
- Even in the account that created the app, the key carried only the permissions the app requested. If **View API keys** showed only a publishable key on an own-account installation, that installation lacked a RAK. To provision one, developers could upload and install a new version or uninstall, wait for completion and reinstall the same version. They had to use the same account or sandbox and mode as the affected installation. (L86–88)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-api-authentication-rak-2026-11-07|stripe-apps/api-authentication/rak · 2026-11-07]]
