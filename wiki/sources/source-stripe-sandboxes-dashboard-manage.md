---
title: "Stripe — Manage sandboxes in the Dashboard"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/manage"
raw_files:
  - "stripe-sandboxes-dashboard-manage-2026-11-07.md"
tags: [stripe, sandboxes]
---

## Overview

The November 7, 2026 guide documented how teams could create, view, update and delete sandboxes in the Stripe Dashboard and authorize CLI access to a selected sandbox.

## Key takeaways and detail locators

- Sandbox Administrators, Administrators, Developers and Sandbox Users could create sandboxes, with a limit of five per account. Each sandbox required a unique name. (L20–25)
- Creation copied live account settings and capabilities by default. Disabling copying created a blank sandbox. Users could choose an API version under **Show options**. The default inherited the live account’s version when copying settings and used the latest API version for a blank sandbox. (L26–28)
- Stripe automatically assigned each creator the Super Administrator role, granting all operations within that particular sandbox. (L30)
- Sandbox Administrators could view all sandboxes and update their names and details. Developers could view and update only sandboxes they had created. Sandbox roles left test mode access unchanged for all team members. (L34–47)
- Administrators and Sandbox Administrators could delete a sandbox. Otherwise, only its owner could delete it. Confirming deletion permanently removed all associated data and revoked other team members’ access to that sandbox. (L51–56)
- To authorize CLI access, users ran `stripe login`, pressed Enter to open a browser, selected the sandbox and clicked **Allow access**. (L58–68)

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-dashboard-manage-2026-11-07|sandboxes/dashboard/manage · 2026-11-07]]
