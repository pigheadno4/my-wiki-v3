---
title: "Stripe — Sandbox settings"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/sandbox-settings"
raw_files:
  - "stripe-sandboxes-dashboard-sandbox-settings-2026-12-29.md"
  - "stripe-sandboxes-dashboard-sandbox-settings-2026-11-07.md"
tags: [stripe, sandboxes]
---

## December 29, 2026 · Sandbox settings

Choose whether to copy selected live account settings and capabilities or start with a blank Stripe sandbox. You can set the sandbox’s default API version at creation or change it later without changing the live account’s default.

- Copied settings and capabilities can diverge from live at any time. Some capabilities cannot be disabled once enabled. For a different country, disable **Copy live account to sandbox** and set the country under **Business settings** → **Account details** (L13–23, L52–64).
- To change an existing sandbox’s default, you need permission to manage its account settings. Switch to that sandbox, open **Settings** → **Developers** → **Preferences**, and click **Change** under **Default API version**. Select an available version, review compatibility guidance and click **Change**. For an older version, confirm **Downgrade version**. Verify the displayed default after the Dashboard refreshes (L36–46).

November 7, 2026 documented version selection at creation (L25–31). December 29, 2026 adds instructions for changing an existing sandbox’s default and clarifies that inheritance occurs during setup and a blank sandbox uses the latest version available at creation (L25–46). The default choices and explicit request overrides remain the same. The Stripe Sigma name change leaves copying and sandbox usage terms unchanged (November 7 L138–140, December 29 L153–155).

Evidence — [[raw/stripe-sandboxes-dashboard-sandbox-settings-2026-12-29|Sandbox settings, December 29]] · L9–23 for starting configuration and country, L25–46 for API version selection and changes, L48–165 for capabilities and product-specific copying rules.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 Dashboard guide described how to create a blank sandbox or copy selected live account settings and capabilities, how API versions were selected, and which products required separate sandbox setup. Copied settings and capabilities could diverge from the live account at any time because Stripe did not synchronize them.

## Key takeaways and detail locators

- Leaving **Copy live account to sandbox** enabled supplied placeholder business data in the live account’s country. Disabling it copied nothing and allowed a different country to be set under **Business settings** → **Account details** (L9–23).
- A copied sandbox inherited the live account’s default API version, while a blank sandbox defaulted to the latest version. Choosing another version at creation changed only the sandbox default. An explicit SDK or `Stripe-Version` request version took precedence (L25–31).
- The guide listed seven copied account capabilities and warned that some capabilities could not be disabled after activation. It did not identify which were permanent (L37–49).
- With copying enabled, Stripe copied all Capital and Financial Connections settings. Copied payout settings included enabled currencies, minimum balances, payout schedule, custom start of day, and instant payout settings and thresholds (L73–75, L90–92, L120–132).
- Billing automations and their states were excluded. Customer portal and custom domains required new domains for testing. Stripe supplied placeholder domains for public business details (L51–71).
- Connect onboarding Tax options and tax reporting settings copied only if Tax was enabled on the live platform. Testing OAuth redirects and email domains required adding a redirect URI and a new email domain. The separate Tax settings required a new head office address for testing (L77–88, L142–150).
- Issuing settings copied only if Issuing was enabled on the live platform. Testing authorization webhooks and personalization designs required new endpoints and designs. Issuing digital wallets were unavailable in sandboxes (L94–104).
- Stripe enabled payment methods that were enabled or pending on the live account, plus unspecified additional methods for testing. Payment method domains required fresh setup. The Checkout and Payment Links conversion testing setting was excluded, and enrollment was handled in the live account (L106–118).
- Stripe copied no Radar or Sigma settings. The guide described sandbox Sigma use as free and unlimited without an active Sigma plan (L134–140).

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-dashboard-sandbox-settings-2026-12-29|December 29, 2026 · Sandbox settings]]

- [[raw/stripe-sandboxes-dashboard-sandbox-settings-2026-11-07|sandboxes/dashboard/sandbox-settings · 2026-11-07]]
