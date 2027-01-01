---
title: "Capital integration checklist | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/integration-checklist"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/integration-checklist/2026-12-27.md"
  - "adyen/docs/capital/integration-checklist/2026-09-15.md"
tags: [adyen, capital, platforms, integration, checklist]
---

## Overview

Adyen’s 2026-12-27 checklist covers adding Capital to an existing Adyen for Platforms integration that supports Capital. The user must operate in a supported country or region. Register interest with Adyen, design the implementation with your Adyen contact and complete the applicable marketplace or platform integration steps before integrating Capital (lines 19–30, 60–62).

## Key takeaways

Review the account structure. A grant ID is generated on request and a disbursement ID when Adyen pays out funds (lines 44–58). Test API credentials with the listed roles and configure server webhook acknowledgements, Customer Area settings and HMAC signing (lines 64–85).

For UI components, create the authentication session on the server and implement token retrieval, refresh and component mounting in the front end (lines 94–114). For API-only integration, present personalized offers and configure the selected grant on the user’s behalf. Enable digital signature of Adyen’s Terms of Service. The user must accept them after configuration for each loan or advance. Adyen pays out after acceptance and approval (lines 116–127).

Before launch, the platform can create a test offer for any of its own account holders for end-to-end testing. Recreate the test setup in live, switch credentials and endpoints, and test live requests, grant account creation, offers for users with the required capability, payouts to the corresponding balance accounts or transfer instruments and webhook receipt and acceptance (lines 129–154).

> [!warning] Contradiction
> Conflict in the API-only sequence. On 2026-09-15, lines 119–126 placed digital signature before requesting the selected grant. On 2026-12-27, lines 120–127 direct the platform to configure the selected grant first, then obtain user acceptance for each loan or advance. Adyen pays out after acceptance and approval. The Capital API table now describes grant configuration while retaining the same roles (2026-09-15 lines 69–74, 2026-12-27 lines 70–75). December explicitly requires an integration that supports Capital and directs the regional requirement to the Capital page instead of an unmatched local fragment (2026-09-15 lines 27–30, 2026-12-27 lines 27–30). December adds a separate pre-launch testing stage. The platform can create a capital offer in test for any of its own account holders. Both captures require the platform to recreate its test setup in live and check live offers for users with the required capability. Test offer creation does not establish live eligibility (2026-09-15 lines 36–41, 128–149, 2026-12-27 lines 36–42, 129–154).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] Capital checklist, last modified 2022-10-26 and captured 2026-09-15, outlines setup from an existing Adyen for Platforms integration toward a Capital launch. It is a **preparation and testing sequence**, not evidence that a platform or user is currently eligible, that a grant offer was accepted, or that financing was disbursed. See [[adyen-capital]].

### Key takeaways · 2026-09-15

- The page requires an Adyen for Platforms integration and a user in a supported country/region, plus contacting Adyen about Capital and designing the implementation with an Adyen contact. Its `#supported-countriesregions` requirement link has no matching section in this captured page; use the separate current availability authority before selecting a region. [Raw: lines 19–30]
- The six listed stages are account-structure review, completion of the platform or marketplace integration checklist, API-key testing, webhook setup, Capital-feature implementation and go-live preparation. The account-structure list distinguishes company and merchant accounts, balance platform, account holder, balance account, legal entity, verified transfer instrument, grant reference generated on request, and disbursement reference generated when funds are disbursed. These IDs identify separate stages, not equivalent funding proof. [Raw: lines 32–61]
- The API table maps Capital API grant-offer/request/disbursement operations to a balance-platform credential and Capital Configuration/Grant Initiation roles; Configuration API resource/capability tasks to a balance-platform credential with BCL role; and Legal Entity Management API legal-entity tasks to a company-scope credential. The page then calls for server webhook endpoints, acknowledgements, Customer Area configuration and HMAC security. Exact role names, credentials and API routes are in the pinned table and linked guides. [Raw: lines 63–84]
- The checklist offers two implementation paths. For UI components, create an authentication session **on the server**, install and initialize the front-end library, refresh the session token, mount and optionally customize components. For an API-only UI, show personalized offers, present Adyen Terms of Service for digital signature and request the selected grant on the user's behalf. Showing an offer or signing a UI screen is not itself a grant disbursement. [Raw: lines 86–126]
- Test setup does **not** automatically move to live. Go-live preparation calls for recreating the setup in the live account, live credentials/endpoints and end-to-end tests of credentials, grant account, offers for users with the required capability, grant payout to the corresponding balance account or transfer instrument, and webhook receipt. These are checklist tasks, not evidence they were performed. The dated checklist does not establish current regional availability, eligibility, legal terms or a particular grant's final state. [Raw: lines 128–149]

### Detail locators · 2026-09-15

- Captured provenance and prerequisite/region link: raw lines 1–30.
- Six-stage sequence and account/resource/reference identities: raw lines 32–61.
- API credentials/roles and webhook setup: raw lines 63–84.
- Component server session and front-end path versus API-only offer/terms/request path: raw lines 86–126.
- Test-to-live separation and required live checks: raw lines 128–149.

### Related · 2026-09-15

- [[adyen-capital]] — Capital product context and evidence boundary
- [[adyen-platforms]] — underlying platform integration
- [Capital get started](https://docs.adyen.com/capital/get-started) — related integration design route
- [Capital user capabilities](https://docs.adyen.com/capital/manage-user-capabilities) — linked capability guide
- [Capital Terms of Service](https://docs.adyen.com/capital/terms-of-service) — linked terms route

## Raw Sources

- [[raw/adyen/docs/capital/integration-checklist/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/integration-checklist/2026-09-15|Adyen Capital integration checklist — collected 2026-09-15]]
