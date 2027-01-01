---
title: "Adyen Session authentication API v1 overview (API Explorer snapshot)"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/sessionauthentication/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/sessionauthentication/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/sessionauthentication/latest/overview/2026-09-15.md"
tags: [adyen, api-explorer, session-authentication, jwt, platform-components]
---

## Overview

The Session authentication API v1 lets you create and manage JSON Web Tokens (JWTs) required for component integration. The overview lists POST /sessions for creating a session token (2026-12-27, lines 5–7 and 36–41).

## Key takeaways

Adyen recommends an API key to connect. The general key-generation instruction links to the test Customer Area. Pass the API key in the X-API-Key request header. YOUR_API_KEY is a placeholder in the curl example (2026-12-27, lines 9–18).

To create a token, you must meet requirements specific to the component type. The overview points to the Onboarding and Platform Experience guides for details (2026-12-27, lines 20–22).

The test base URL is https://test.adyen.com/authe/api/v1. For live access, the overview directs you to generate a key in your live Customer Area and use it to send requests to https://authe-live.adyen.com/authe/api/v1. It gives no setup-specific exceptions (2026-12-27, lines 11 and 24–34). The endpoint table supplies only the method, path and purpose (lines 36–41).

> [!info] Documentation changes
> The earlier wiki summary of the 2026-09-15 capture incorrectly attributed live key generation to setups and integrations. The guide instructed you to generate the key. If you had either a platform or a marketplace setup, it directed you to your Customer Area for general key generation and your live Customer Area for live access. If you had an Adyen Issuing integration, it directed you to your Balance Platform Customer Area for both (2026-09-15, lines 11 and 26). The 2026-12-27 overview replaces those distinctions with direct links to the test Customer Area for general key generation and the live Customer Area for live access (lines 11 and 26). It leaves the applicability of the earlier Issuing guidance unresolved. Both captures retain the v1 component JWT purpose, API-key recommendation, header example, component-specific prerequisites, server URLs and POST /sessions listing (2026-09-15 and 2026-12-27, lines 5–7, 11–22 and 26–41). Neither supplies an operation schema or execution evidence, so whether the underlying contract or runtime behavior changed remains unknown.

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured API Explorer overview for **Session authentication API v1**, which Adyen describes as creating and managing JSON Web Tokens (JWT) needed to integrate components. It lists test `https://test.adyen.com/authe/api/v1` and live `https://authe-live.adyen.com/authe/api/v1` base URLs, and identifies `POST /sessions` as the create-session-token route. This is an overview and route catalog, not that operation's request or response schema. See [[adyen]], [[adyen-platform-components]], and [[adyen-api-access]] for separately sourced component and credential context.

### Key takeaways · 2026-09-15

- **Caller credential and environment.** Adyen recommends an API key and shows `X-API-Key` as the request header for connecting. For platform or marketplace setups, generate the key in Customer Area; for an Issuing integration, the page directs generation in Balance Platform Customer Area. For live access, platform or marketplace setups generate a key in the **live Customer Area**; Issuing integrations generate a key in **Balance Platform Customer Area**, then use the live endpoint. See raw line 26. The captured example has placeholder `YOUR_API_KEY`, not a usable credential. See raw lines 9–18 and 24–34.
- **Component permissions are conditional.** Token-creation requirements vary by component type. The overview links Onboarding and Platform Experience component guidance for those requirements, without defining particular roles, policy resources, allow-origin values, legal-entity/account identities, or token claims on this page. See raw lines 20–22.
- **Outcome boundary.** The single endpoint row names `POST /sessions` and its purpose, but supplies no request body, response body, HTTP status, token/session ID, lifetime, refresh/revocation process, error behavior, rate limit, asynchronous outcome or deprecation rule. Listing a token-creation operation and the live URL does not prove that a particular user was authenticated or authorized, a component session was issued, or an account/payment/transfer/payout state changed. See raw lines 5–7 and 28–41.

### Detail locators · 2026-09-15

- Raw opening and Authentication (lines 5–18): API v1 purpose, recommended API key and example `X-API-Key` header.
- Raw Roles and permissions / Going live (lines 20–26): component-dependent token requirements and live-key instruction.
- Raw `## Servers` and `## Endpoints` (lines 28–41): test/live base URLs and `POST /sessions` route catalog.

### Related · 2026-09-15

- [[adyen-platform-components]] — component session and UI context.
- [[adyen-api-access]] — provider credential context.
- [[adyen]] — provider context.

### Related raw API references · 2026-09-15

- [[raw/adyen/api-explorer/sessionauthentication/latest/post/sessions/2026-09-15|POST /sessions operation schema]] — pinned sibling reference for the listed token-creation operation; navigation only.

## Raw Sources

- [[raw/adyen/api-explorer/sessionauthentication/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/sessionauthentication/latest/overview/2026-09-15|Session authentication API v1 overview, fetched 2026-09-15]]
