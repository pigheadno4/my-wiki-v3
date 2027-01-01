---
title: "Stripe — Terminal app deployments across an organization"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/terminal/fleet/organization-deployments"
raw_files:
  - "stripe-terminal-fleet-organization-deployments-2026-11-07.md"
tags: [stripe, terminal-apps-on-devices]
---

## Overview

The November 7, 2026 guide described a private preview for deploying Terminal apps across multiple Stripe accounts from the organization Dashboard. A single organization deployment triggered deployments for selected Deploy Groups, with centralized monitoring and rollout controls. Users could submit an email address to request preview access (L9–25).

## Key takeaways and detail locators

- Stripe configured at least one Account Group for Terminal app sharing during onboarding. That group determined which accounts and Deploy Groups could participate. Users also needed to create the target Deploy Groups for each account and upload at least one device asset version to an account (L27–33).
- In the organization Dashboard under **Payments → Terminal**, users could select Deploy Groups and choose asset versions from any account in their Account Group. They could configure rollout stages, mandatory installation timelines and launch app preferences. On confirmation, Stripe created a deployment for each selected Deploy Group with those assets and settings (L35–44).
- Deployment details showed the configuration, rollout stage, aggregate counts of readers served, updated or failed, and each account’s deployment status. Users could advance a healthy stage, pause to investigate failures and resume after resolving the issue (L46–62).
- **Retry** repeated a failed creation or state transition without changing the rollout configuration. **Eject** was for an account that could not proceed and blocked the wider rollout, such as an account whose deployment had been paused independently or needed corrective action (L64–69).
- **Archive** hid a deployment from primary views without uninstalling apps, changing rollout stages or affecting deployment status on readers (L71–75).

## Related

- [[stripe]]
- [[stripe-terminal-apps-on-devices]]

## Raw Sources

- [[raw/stripe-terminal-fleet-organization-deployments-2026-11-07|terminal/fleet/organization-deployments · 2026-11-07]]
