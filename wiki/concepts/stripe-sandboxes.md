---
title: "Stripe sandboxes"
type: concept
category: technology
tags: [stripe, sandboxes, testing]
---

## Overview

A Stripe sandbox is an isolated environment for testing account functionality and features without affecting a live integration. The November 7, 2026 guides cover environment setup and access.

## Sources

- [[source-stripe-sandboxes]] — Sandbox overview covering environment selection, isolation, team access, Dashboard management and testing limitations.
- [[source-stripe-sandboxes-claimable-sandboxes]] — Private-preview guide to platform-created claimable sandboxes, credential separation, expiry recovery and installation on the live owner account.
- [[source-stripe-sandboxes-dashboard-manage]] — Dashboard management guide covering sandbox creation, API version defaults, role permissions, deletion and CLI authorization.
- [[source-stripe-sandboxes-dashboard-manage-access]] — Dashboard guide to sandbox API keys, account and organization role inheritance, access revocation, and SAML provisioning.
- [[source-stripe-sandboxes-dashboard-organizations]] — Dashboard guide to organization sandbox setup, account sandbox membership, role-based access and deletion.
- [[source-stripe-sandboxes-dashboard-sandbox-settings]] — Dashboard guide to sandbox creation choices, API version precedence, and product-specific settings copied from live accounts.

## Related

- [[stripe-automated-testing]]
- [[stripe-api-keys]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms#December 29, 2026 · Adds the Claimable Sandboxes API for platforms|Adds the Claimable Sandboxes API for platforms]] — Stripe `2026-11-18.endive` release note for app-building platforms covering API v2 claimable sandbox creation, retrieval, onboarding link renewal and upgrade steps.

- [[source-stripe-api-v2-core-claimable-sandboxes-create#December 29, 2026 · Create a Claimable Sandbox|Create a Claimable Sandbox]] — Stripe API v2 operation reference for platforms creating claimable sandboxes, with a `2026-12-16.endive` example, app channel defaults and provisioning errors.
- [[source-stripe-api-v2-core-claimable-sandboxes-event-types#December 29, 2026 · Claimable Sandbox event types|Claimable Sandbox event types]] — Stripe API v2 reference for Claimable Sandbox thin event processing and the distinction between the seven-day warning and expiry.
- [[source-stripe-api-v2-core-claimable-sandboxes-object#December 29, 2026 · The Claimable Sandbox object|The Claimable Sandbox object]] — Stripe API v2 Core object reference for interpreting claimable sandbox status, owner onboarding, mode and field availability.
- [[source-stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link#December 29, 2026 · Renew a Claimable Sandbox Onboarding Link|Renew a Claimable Sandbox Onboarding Link]] — Stripe API v2 reference for platforms renewing claimable sandbox onboarding links, illustrated with `2026-12-16.endive`.
- [[source-stripe-api-v2-core-claimable-sandboxes-retrieve#December 29, 2026 · Retrieve a Claimable Sandbox|Retrieve a Claimable Sandbox]] — Stripe API v2 retrieval reference for platforms looking up a claimable sandbox by ID and requesting API key details, illustrated with `2026-12-16.endive`.

- [[source-stripe-sandboxes-claimable-sandboxes#December 29, 2026 · Create claimable sandboxes for your app-building platform's users|Create claimable sandboxes for your app-building platform's users]] — Stripe guide to creating claimable sandboxes for app-building platform users, managing onboarding and tracking live app authorization.
- [[source-stripe-sandboxes-dashboard-sandbox-settings#December 29, 2026 · Sandbox settings|Sandbox settings]] — Stripe Dashboard guide to sandbox configuration, live settings copied at creation and changing an existing sandbox’s default API version.
- [[source-stripe-sandboxes-dashboard-organizations#December 29, 2026 · Manage organization sandboxes|Manage organization sandboxes]] — Stripe Dashboard guide to organization sandbox creation, move eligibility, role permissions and irreversible deletion.
- [[source-stripe-sandboxes-dashboard-manage#December 29, 2026 · Manage sandboxes|Manage sandboxes]] — Stripe Dashboard and CLI guide to account-owned sandbox creation, API version defaults, session access and permanent deletion.
- [[source-stripe-sandboxes#December 29, 2026 · Sandboxes|Sandboxes]] — Stripe Sandboxes guide covering environment selection, anonymous coding-agent setup, CLI management under an existing live account and testing limits.
