---
title: "Stripe — Manage sandboxes in the Dashboard"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/sandboxes/dashboard/manage"
raw_files:
  - "stripe-sandboxes-dashboard-manage-2026-12-29.md"
  - "stripe-sandboxes-dashboard-manage-2026-11-07.md"
tags: [stripe, sandboxes]
---

## December 29, 2026 · Manage sandboxes

Stripe’s December 29, 2026 guide documents how to create, list and delete account-owned sandboxes in the Stripe CLI and manage them in the Dashboard. CLI management requires selecting the parent live account after login. A sandbox API key alone is insufficient.

- Sandbox Administrators, Administrators, Developers and Sandbox Users can create up to five sandboxes per account. Stripe copies live settings by default. For a blank CLI sandbox, use `--create-blank` with `--country` and a two-letter country code. Creation survives skipped or failed authorization. Use `stripe login` to authorize access. `--non-interactive` skips authorization prompts, and `stripe sandboxes list` shows only sandboxes authorized for that session under the selected account.
- Administrators, Sandbox Administrators and the sandbox owner can delete it. CLI deletion requires permission to administer the sandbox. Write access alone is insufficient. Use the sandbox account ID and confirm deletion, passing `--confirm` only for explicitly approved scripted deletion. Deletion permanently removes sandbox data and other team members’ access while leaving the live account intact.

November 7, 2026 documented Dashboard management and CLI sandbox login (L16–28, L58–68). December 29, 2026 adds CLI creation, session-scoped listing and deletion under a live account (L60–140) and retains sandbox login (L142–152). The Dashboard creation roles, five-sandbox account limit and API version defaults remain unchanged. December clarifies that choosing a sandbox version leaves the live default unchanged (November L20–27, December L20–27). December omits November’s assurance about continued test mode access without documenting an access change (both L34).

Evidence — [[raw/stripe-sandboxes-dashboard-manage-2026-12-29|Manage sandboxes, December 29]] · L20–30, L34–49, L53–58, L60–78, L80–106, L108–120, L122–140, L142–152

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-sandboxes-dashboard-manage-2026-12-29|December 29, 2026 · Manage sandboxes]]

- [[raw/stripe-sandboxes-dashboard-manage-2026-11-07|sandboxes/dashboard/manage · 2026-11-07]]
