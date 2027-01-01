---
title: "Stripe — Manage organization sandboxes in the Dashboard"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/organizations"
raw_files:
  - "stripe-sandboxes-dashboard-organizations-2026-12-29.md"
  - "stripe-sandboxes-dashboard-organizations-2026-11-07.md"
tags: [stripe, sandboxes]
---

## December 29, 2026 · Manage organization sandboxes

Create an organization sandbox from the live Stripe organization to test integrations across account sandboxes. The Dashboard lets you copy the organization and accounts by default, move eligible existing sandboxes except the legacy test mode sandbox or start empty.

- Sandbox Administrators, Administrators, Developers and Sandbox Users in the live organization can create an organization sandbox. The creator receives Super Administrator privileges within that sandbox. User access is managed at the live organization.
- Pre-activation accounts might be ineligible for a move. Administrators and Sandbox Administrators can delete an organization sandbox, as can its owner. Confirming deletion irreversibly removes all associated data from the organization sandbox and its contents and revokes access.

On November 7, 2026, Stripe listed test mode workspaces as an example of possible ineligibility for a move (L44). On December 29, 2026, Stripe explicitly ruled out moving the legacy test mode sandbox (L44). Both captures retained possible ineligibility for pre-activation accounts and the same three setup options (L43–50 in both).

Evidence — [[raw/stripe-sandboxes-dashboard-organizations-2026-12-29|Manage organization sandboxes, December 29]] · Create an organization sandbox, L37–53, especially L44. Delete an organization sandbox, L74–80.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-sandboxes-dashboard-organizations-2026-12-29|December 29, 2026 · Manage organization sandboxes]]

- [[raw/stripe-sandboxes-dashboard-organizations-2026-11-07|sandboxes/dashboard/organizations · 2026-11-07]]
