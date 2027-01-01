---
title: "Adyen Management API v3 overview"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/overview/2026-09-15.md"
tags: [adyen, management-api, api-access, merchant-accounts, stores, terminals]
---

## Overview

The 2026-12-27 Management API v3 overview covers company and merchant accounts, stores and payment terminals. It documents authentication, URL versioning and a catalog of methods, paths and purposes (lines 5–38, 39–204).

## Key takeaways

The caller must send an API key in the X-API-Key header on every request. Servers lists https://management-test.adyen.com/v3. For live requests, generate a new key in the live Customer Area and use https://management-live.adyen.com/v3 (2026-12-27 lines 9–25, 31–32).

The catalog covers credentials, allowed origins, users, webhooks, merchant settings, stores, terminal operations and donation campaigns (lines 39–177). Merchant activation and payment method POSTs submit requests. Their summaries do not confirm approval (lines 94, 106–107).

Company client certificate routes cover retrieving valid certificates and generating a certificate (lines 178–179). Company and merchant terminal theme routes include managing themes and assets, applying themes and removing their application. Store and terminal rows list only apply and unapply operations (lines 181–204). The table supplies no operation-specific schemas, response codes, roles or execution guarantees (lines 34–204).

> [!info] Documentation changes
> The 2026-09-15 and 2026-12-27 captures retain Management API v3, API-key requirements, test and live URLs and the company webhook URL example (both lines 5–32). The earlier wiki summary overstated the absence of examples. Both captures illustrate URL versioning with a test endpoint (both lines 17–19), although neither supplies payload examples. The earlier wiki also drew a broader distinction from Balance Platform objects than the overview establishes. Both catalogs include a company route for retrieving an account holder’s donation campaigns (both line 174), without defining Balance Platform APIs.
>
> All September method/path pairs remain. The Android certificate upload summary changes only capitalization (both line 46). The nonprofits POST moves from 2026-09-15 line 178 to 2026-12-27 line 180. Compared with the September catalog (lines 34–178), December adds two company client certificate rows (lines 178–179) and 24 terminal theme rows across company, merchant, store and terminal scopes (lines 181–204). These are catalog additions. Neither capture establishes when the operations became available or whether their underlying contracts changed.

## Related

- [[adyen]] · [[adyen-api-access]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer snapshot introduces Management API v3 for configuring and managing Adyen company and merchant accounts, stores and payment terminals. It gives API-key authentication, test/live base URLs, URL-based versioning and a broad endpoint catalog. This is the **Management API**, distinct from the Balance Platform Configuration API and its account-holder/balance-account objects. See [[adyen]], [[adyen-api-access]], [[adyen-account-structure]] and [[adyen-terminal-management]].

### Key takeaways · 2026-09-15

- Each Management API request must use an API key in the `X-API-Key` header. The overview says live access needs a new key generated in the live Customer Area. Its test base is `https://management-test.adyen.com/v3` and its stated live base is `https://management-live.adyen.com/v3`; the version is part of the endpoint URL.
- The `## Endpoints > ### General` table catalogs routes for company and merchant accounts, credentials and allowed origins, users, webhooks, merchant payment-method and payout settings, split configurations, stores, terminal orders/settings/actions, donation campaigns and nonprofits. Some entries describe a **request** to activate a merchant or add a payment method; listing the route does not establish approval or activation.
- This overview has no operation-specific request/response schema, required property list, role matrix, error contract or examples. Its method/path/summary rows are navigation, not evidence of each operation's prerequisites, destructive effects, timing, rate limits, or successful execution. For those, inspect the relevant operation reference or guide. The snapshot is not proof of current availability, credential permissions, merchant eligibility, terminal state, payment or payout outcome.

### Detail locators · 2026-09-15

- Purpose, API-key authentication, live-key separation, URL versioning and base hosts: pinned raw lines 5–32.
- Full endpoint catalog: `## Endpoints > ### General`, lines 34–178. Company paths and `/me`: lines 39–90; merchant paths: lines 91–157; stores, terminal and campaign paths: lines 158–178.

### Related · 2026-09-15

- [[adyen-api-access]] — credential and authentication context.
- [[adyen-terminal-management]] — terminal operation guides.
- [[adyen-account-structure]] — company and merchant account distinction.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/overview/2026-09-15|Management API v3 overview snapshot]]
