---
title: "Metronome API Authentication"
type: source
date_ingested: 2026-08-29
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/api-reference/authentication"
original_format: webpage
raw_files:
  - "metronome/api-reference/authentication-2026-12-29.md"
  - "metronome/api-reference/authentication-2026-08-28.md"
  - "metronome/api-reference/authentication-2026-07-13.md"
tags: [metronome, api-authentication, bearer-tokens, api-security]
---

## December 29, 2026 · API Authentication

The first Metronome API request with a Stripe secret key creates a Metronome account linked to that Stripe account. If your company already has a Metronome account, contact Metronome support before using a Stripe secret key because Metronome does not connect existing accounts automatically.

- Both routes use the `Bearer` scheme in the `Authorization` header. Metronome API tokens keep working. The guide shows an empty customer list for the first `GET /v1/customers` request made with a secret key for a Stripe account.
- `sk_test_...` grants full Metronome sandbox API access. `sk_live_...` selects production. Accounts created with a Stripe key start with production access disabled. With a live key, product requests such as `POST /v1/ingest` return `403` until the account goes live. Complete the go-live flow in the Metronome app in the Stripe Dashboard. Production access can take up to 5 minutes to update after activation.
- Metronome does not support Stripe restricted keys `rk_test_...` or `rk_live_...`. A secret key grants full access to the Stripe account. Store it in an environment variable or secrets manager and keep it out of code.
- In the Metronome app, open **Developer** → **API tokens** → **+ Add**, enter a descriptive name and click **Create new token**. Copy the token to secure storage before clicking **Done**. You cannot view the full token again. Its name helps trace calls in audit logs.
- Metronome API tokens inherit the creator's permissions by default according to this guide. Contact support to adjust access level, environment or endpoint scope. The Trash control permanently archives a token. Metronome recommends removing unused tokens and rotating active ones regularly.
- The guide describes a valid Metronome token returning data when the endpoint finds records or a `404` JSON error when it finds none. It lists `401` or `403` for an invalid token.

> [!warning] Contradiction
> The 2026-08-28 and 2026-12-29 authentication guides use **Developer** → **API tokens**. The earlier wiki chapter attributes **Connections** → **API tokens & webhooks** to the 2026-07-13 capture and the quickstart and RBAC summaries. The two later captures leave the discrepancy unresolved.
>
> The earlier wiki chapter also reports that the RBAC guide describes choosing an immutable built-in role at token creation. The 2026-12-29 authentication guide leaves open how that role relates to default permission inheritance or support-mediated scope changes.

On 2026-08-28, the guide documented Metronome bearer tokens, app-based creation, SDK and Postman setup, permissions and irreversible archival (lines 11–112). On 2026-12-29, it retained that guidance (lines 19–120) and added Stripe secret-key authentication, first-request account creation, the warning for existing customers, key-specific environments and production activation limits (lines 21 and 122–165).

Evidence — [[raw/metronome/api-reference/authentication-2026-12-29|API Authentication, December 29]] · The 2026-12-29 guide covers **Developer** → **API tokens** and audit attribution at lines 23–39, SDK examples and responses at lines 41–90, Postman at lines 92–100, permissions and archival at lines 102–120, Stripe account creation and the existing-account warning at lines 122–130, key types and storage at lines 132–141, the request example at lines 143–157 and production activation at lines 159–165. The earlier wiki chapter records **Connections** → **API tokens & webhooks** for the 2026-07-13 route.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This API overview documents Metronome customer bearer-token creation, request authentication, SDK and Postman configuration, permission scoping, and irreversible archival. It is an operational credential guide rather than a complete token-lifecycle, authorization-policy, or error contract.

## Query-critical facts

- Metronome API requests use bearer tokens. The 2026-08-28 authentication page's app flow creates a descriptively named token under **Developer** → **API tokens** → **+ Add**; the full token must be copied to secure storage before completing the flow because it cannot be viewed again.
- Metronome says a token's name is associated with API calls made using it, which can help attribute changes and requests in audit logs.
- Direct calls provide the token through the `Authorization` header. The Python, Node.js, Ruby, and Go examples accept a token explicitly and document `METRONOME_BEARER_TOKEN` as the default environment-variable source when it is omitted.
- On this page, a valid token can yield endpoint data or a `404` JSON error when no resource is found; an invalid token yields `401` or `403`. These statements do not replace endpoint-specific success and error contracts.
- Tokens inherit the creating user's permissions by default. This page documents restriction by access level, environment, or endpoint and directs permission adjustments to Metronome's support portal.
- Tokens that are no longer used can be archived with the Trash control in the Metronome UI; the page says archival cannot be undone and recommends removing unused tokens and rotating active ones regularly.

## Material boundaries

- This page does not specify token format, expiry, automatic rotation, recovery after loss, rotation overlap, a self-service scope-change flow, or API endpoints for token creation, permission changes, or archival. It documents app-based creation and archival and a support-mediated permission route.
- Environment is a documented scope dimension, but this page does not define environment selection for API base URLs or establish that a token is valid in any particular environment unless its actual scope is known.
- The separate security-principles authority's 12-hour credential lifetime applies to credentials minted by Metronome engineers. This authentication page states no lifetime for customer-created bearer tokens, so the two credential classes must not be assigned the same lifecycle.

> [!warning] Authorization-model conflict
> This authentication page says tokens inherit the creating user's permissions by default and can be restricted by access level, environment, or endpoint through the support portal. The linked RBAC source separately documents selecting a built-in role when creating a token and says that role cannot later be changed. The sources do not define precedence between default inheritance and explicit role assignment, or say whether support-mediated scope adjustment changes an assigned immutable role; treat them as separate source-scoped statements rather than one reconciled permission model.

> [!warning] Token-creation UI route conflict
> The 2026-08-28 authentication snapshot routes token creation through **Developer** → **API tokens**. The retained 2026-07-13 snapshot and the linked quickstart and RBAC source summaries instead route it through **Connections** → **API tokens & webhooks**. The newer path is current evidence only for this authentication page; the related older instructions are not reconciled, so verify the route in the actual account UI.

## Raw-detail coverage map

Use the complete raw page for the exact 2026-08-28 **Developer** and **API tokens** creation steps; compare the retained 2026-07-13 raw and dedicated quickstart and RBAC sources for the unresolved **Connections** and **API tokens & webhooks** route; the one-time token-display warning; token naming and audit-log association; Python, Node.js, Ruby, and Go initialization examples; page-local `404`, `401`, and `403` statements; OpenAPI import and Postman bearer-variable setup; permission-scope examples and support route; and the irreversible archival control and rotation guidance. Dedicated endpoint references remain authoritative for each operation's complete success and error behavior, and dedicated security and RBAC sources remain authoritative for broader credential and authorization policy.

## Related

- Company: [[metronome]]
- Primary concept: [[metronome-security-principles]]
- Related sources: [[source-metronome-guides-platform-configuration-security-principles]], [[source-metronome-guides-platform-configuration-role-based-access-rbac]], [[source-metronome-guides-platform-configuration-audit-logs]], [[source-metronome-guides-get-started-developer-sdks]], [[source-metronome-api-reference-api-quickstart]]

## Raw Sources

- [[raw/metronome/api-reference/authentication-2026-12-29|December 29, 2026 · API Authentication]]

- [[raw/metronome/api-reference/authentication-2026-08-28|2026-08-28 snapshot - bearer-token creation, use, permissions, errors, Postman setup, and archival]]
- [[raw/metronome/api-reference/authentication-2026-07-13|2026-07-13 snapshot - prior immutable API-authentication reference]]
