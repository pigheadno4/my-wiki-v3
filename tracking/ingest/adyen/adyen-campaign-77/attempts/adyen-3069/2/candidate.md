---
title: "Session Authentication API v1 component session token | Adyen API Explorer"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/sessionauthentication/latest/post/sessions"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/sessionauthentication/latest/post/sessions/2026-12-27.md"
  - "adyen/api-explorer/sessionauthentication/latest/post/sessions/2026-09-15.md"
tags: [adyen, session-authentication, platforms, components, api-explorer]
---

## Overview

The 2026-12-27 Session Authentication API v1 reference documents POST /sessions for Adyen for Platforms Onboarding and Platform Experience components. The front end uses encrypted session data from the response to make component-related server calls. Token prerequisites vary by component. Lines 5–19 give the purpose and test and live server bases.

## Key takeaways

The request table marks top-level policy and product required. It marks top-level allowOrigin optional, but the description requires it for both component families and warns that omission produces an unusable token. In live, the component URL must use HTTPS and have an SSL certificate (lines 23–31).

For product onboarding, use the legal entity that contracts with the platform, or the individual owner's legal entity for a sole proprietorship. For product platform, use the account holder associated with the displayed balance account. The table marks policy.resources, policy.roles and resource type optional. The resource description requires the corresponding identifier. Examples show the ID keys and roles (lines 27–73).

HTTP 200 indicates successful token creation. Both examples include id and token, which the table marks optional. The 400, 401 and 403 schemas mark invalidFields optional but require message, name and value in each item. The 400 example omits value (lines 74–140 and 142–206).

> [!warning] Contradiction
> Conflict between the requiredness marker and the instructions for allowOrigin. On 2026-09-15, line 26 marked this top-level property Yes. The earlier wiki accurately reported that table. On 2026-12-27, line 26 marks it No but explicitly requires it for Platform Experience and Onboarding and warns that omission produces an unusable session token. Both versions require an SSL-protected HTTPS URL in live. The operation, server bases, policy and product fields, request examples, response schemas and examples are unchanged (2026-09-15 and 2026-12-27, lines 5–25 and 27–206). Both 400 examples omit the required invalidFields item value (both dates, lines 95–98 and 173–178). The revision does not establish whether runtime behavior changed or which HTTP status an omitted origin would produce.

## Related

- [[adyen]] · [[adyen-platform-components]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot documents Session Authentication `POST /sessions` to create a token for Adyen for Platforms **Onboarding** or **Platform Experience** UI components. It lists Test `https://test.adyen.com/authe/api/v1` and Live `https://authe-live.adyen.com/authe/api/v1` server bases. The component front end uses the returned session data to make component-related server calls. This is a component authorization session, distinct from the Checkout API `POST /sessions` payment-session contract.

### Key takeaways · 2026-09-15

- The request-body table requires `allowOrigin`, `policy`, and `product`. `allowOrigin` is the URL where the component appears; in live, the page requires an SSL-protected `https://` URL. `product` is `onboarding` for Onboarding components or `platform` for Platform Experience components. The page says requirements vary by component type and routes to their guides.
- `policy` describes allowed resources and roles. Its `resources` and `roles` arrays, and resource `type`, are marked **No** in the table; do not rewrite those marks as universal schema-required fields. The prose says the relevant resource has a type and corresponding unique identifier. For Onboarding, use the legal entity with a contractual platform relationship (the individual owner's legal entity for sole proprietorships); for Platform Experience, use the account holder associated with the balance account shown. Examples pair `legalEntity`/`legalEntityId` and `accountHolder`/`accountHolderId` with component roles. The ID keys are visible in examples but absent from the table's listed property rows.
- HTTP `200 Success` is a successful token-creation operation. The response body lists `id` (session identifier) and `token` as **not required** properties, while both success examples contain them. Introductory prose describes encrypted session data in the response. Token/session creation alone does not establish completed onboarding, legal-entity verification, a payment, transfer, payout, or bank receipt.
- The page documents `400` bad request, `401` unauthorized, and `403` forbidden error bodies. The 400 example reports invalid `product`; the 403 example says the user lacks access to all token-policy resources. Error bodies have optional `requestId` and conditional `invalidFields` data. The table marks `invalidFields.value` required inside an item, but the 400 example's item omits it; treat that example/schema mismatch as unresolved. The page gives no token expiry, renewal/revocation, authentication header, idempotency, async outcome, reversal, deprecation, or current component-version rule.

### Detail locators · 2026-09-15

- Component-token purpose, server bases, and component-specific prerequisite route: raw lines 5–19.
- Request `allowOrigin`, product/policy resource types and examples: raw lines 21–73.
- 200 token response properties and 400/401/403 error schemas: raw lines 74–140.
- Success and error examples, including missing `invalidFields.value` and policy-access denial: raw lines 142–206.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platform-components]] — embedded Platforms component context and outcome boundary.
- [[source-adyen-api-explorer-checkout-latest-post-sessions]] — separate Checkout API payment-session operation; same path name does not mean the same product contract.

## Raw Sources

- [[raw/adyen/api-explorer/sessionauthentication/latest/post/sessions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/sessionauthentication/latest/post/sessions/2026-09-15|Adyen API Explorer Session Authentication POST /sessions (2026-09-15 snapshot)]]
