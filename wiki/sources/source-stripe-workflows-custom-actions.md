---
title: "Stripe — Custom actions in Workflows"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/workflows/custom-actions"
raw_files:
  - "stripe-workflows-custom-actions-2026-11-07.md"
tags: [stripe, workflows]
---

## Overview

The November 7, 2026 guide described how Dashboard users could add custom actions from third-party Stripe Apps to workflows without writing code. It also outlined how developers could build and package their own actions as Stripe App extensions.

## Key takeaways and detail locators

- Users could browse **Add action** → **Apps** in the workflow builder or look for apps in the Stripe App Marketplace. To use a third-party action, they first had to install the app and authorize it on their Stripe account. Installed actions appeared alongside built-in actions (L19–L32).
- If the app required an external integration, users needed an account with that service and had to enter their third-party credentials in the app’s Dashboard settings. The guide said the app stored those credentials securely and used them when the action ran (L34–L39).
- After installation and any required setup, users selected the action, configured its app-specific parameters and published the workflow. The action ran as part of the workflow and could produce values for downstream steps to reference (L43–L50).
- Developers could package an extension for `extend.workflows.custom_action` in a Stripe App. They could use a TypeScript script on Stripe’s managed runtime or a remote HTTP endpoint on their own infrastructure. The guide invited developers to request early access to extensions by email. It did not list that request as a prerequisite for using installed actions (L54–L68, L28–L48).

## Related

- [[stripe]]
- [[stripe-workflows]]

## Raw Sources

- [[raw/stripe-workflows-custom-actions-2026-11-07|workflows/custom-actions · 2026-11-07]]
