---
title: "Stripe — App for Salesforce Platform installation"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/stripe-app-for-salesforce/installation-guide"
raw_files:
  - "stripe-use-stripe-apps-stripe-app-for-salesforce-installation-guide-2026-11-07.md"
tags: [stripe, salesforce]
---

## Overview

The November 7, 2026 guide covered installation of the Stripe app for Salesforce Platform in test and production environments, mandatory first-use setup, extension installation and migration from OAuth for existing users.

## Key takeaways and detail locators

- The guide offered separate test and production installation options through Salesforce AppExchange, with AppExchange Japan also available to users in Japan. Installers had to enable `Lightning Web Security` and sign in to the intended Salesforce organization. (L13–L19)
- Stripe recommended `Install for Admins Only` so access and permissions could be managed after installation. Installers had to approve third-party access to allow data exchange between the Salesforce organization and the Stripe PBO. (L20–L21)
- On first access, users had to complete the setup wizard to authorize the Salesforce organization, add a Stripe account using its publishable key and restricted access key, and configure sync preferences. After setup, Account Management became the landing page for adding more accounts. (L25–L35)
- Cleanup of Stripe Events and Sync Logs was optional. If enabled, users had to specify how many records to retain in the Salesforce organization. (L36–L38)
- The wizard directed users to select `2025-04-30` under Stripe API Version, click `Install Package`, complete the extension installation in a separate window and click `Finish`. (L39–L41)
- For existing users considering an upgrade, the guide stated that the Salesforce Platform app stopped offering OAuth authentication as of app version `1.17`. To migrate a Stripe account, users selected `Reauthorize using API key` under Account Management and entered their Stripe API keys. (L9)

## Related

- [[stripe]]
- [[stripe-salesforce]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-stripe-app-for-salesforce-installation-guide-2026-11-07|use-stripe-apps/stripe-app-for-salesforce/installation-guide · 2026-11-07]]
