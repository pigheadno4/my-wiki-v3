---
title: "Stripe — Manage organization sandboxes in the Dashboard"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/organizations"
raw_files:
  - "stripe-sandboxes-dashboard-organizations-2026-11-07.md"
tags: [stripe, sandboxes]
---

## Overview

The November 7, 2026 Dashboard guide described how teams could create and manage organization sandboxes from a live organization to test integrations across multiple account sandboxes, try organization features and stage changes before deployment.

## Key takeaways and detail locators

- Organization sandboxes could contain multiple account sandboxes. Sandboxes linked directly to individual live accounts did not appear in the live organization view, which displayed only organization sandboxes. Teams managed user access at the live organization. (L16–32, L62)
- Live organization members with the Sandbox Administrator, Administrator, Developer or Sandbox User role could create an organization sandbox. The creator automatically received Super Administrator privileges for all operations within that particular sandbox. (L37–41, L53)
- **Copy organization and accounts** was the default. It mirrored the live organization structure and corresponding account settings and capabilities. Creators could exclude individual accounts. (L43, L48)
- **Use sandboxes from accounts** moved selected existing sandboxes into the organization sandbox. Some might be ineligible, including test mode workspaces or pre-activation accounts. (L44, L49)
- **Create all new sandboxes** started with an empty organization. Creators could optionally add blank account sandboxes with minimal sample data by specifying a business location and name for each. (L45–50)
- Administrators and Sandbox Administrators could view all sandboxes and organization sandboxes in their live organization. Developers could view only those they created. Live organization Sandbox Administrators could update any organization sandbox’s name and details, while Developers could update only their own creations. (L57–66)
- Administrators and Sandbox Administrators could delete an organization sandbox. Otherwise, only its owner could delete it. Confirmation made deletion irreversible, removing all associated data from the organization sandbox and every sandbox within it and revoking access for team members who previously had it. (L74–80)

## Related

- [[stripe]]
- [[stripe-sandboxes]]

## Raw Sources

- [[raw/stripe-sandboxes-dashboard-organizations-2026-11-07|sandboxes/dashboard/organizations · 2026-11-07]]
