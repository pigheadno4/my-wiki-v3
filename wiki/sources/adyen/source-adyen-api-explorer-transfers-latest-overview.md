---
title: "Adyen Transfers API v4 overview"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/transfers/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/transfers/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/transfers/latest/overview/2026-09-15.md"
tags: [adyen, transfers-api, platforms, payouts, balance-platform]
---

## Overview

The December 27, 2026 Transfers API v4 overview covers payouts to transfer instruments for marketplaces and platforms, third-party transfers for users with business bank accounts, grant-offer payout requests, business bank account transaction queries and outstanding grant balances. Versions 1 and 2 are deprecated. Adyen directs new implementations to the latest version (lines 5–9).

## Key takeaways

Each request requires an API key in the X-API-Key header. The authentication section links to the test Customer Area for key generation. You need an additional role for your API credential, and transfers must be enabled for the source balance account. Your Adyen contact sets up roles and permissions. The overview does not name the role (lines 11–24).

Endpoint URLs use a vXX version suffix. The test example ends in /btl/v4/transfers. For live requests, generate a key in the live Customer Area and use https://balanceplatform-api-live.adyen.com/btl/v4 (lines 26–39).

The catalog lists grant, transaction, transfer and cashout operations. Approval and cancellation refer to initiated transfers. Returning a transfer has a separate route. The table supplies method, path and summary only (lines 41–57).

> [!info] Documentation changes
> On 2026-09-15, authentication directed platform and marketplace integrations to Customer Area and Issuing integrations to Balance Platform Customer Area (lines 13–15). The October 30 wiki summary obscured the live distinction by referring only to a live Customer Area key. The September guide specifically directed Adyen for Platforms integrations to live Customer Area and Issuing integrations to live Balance Platform Customer Area (line 38). On 2026-12-27, the overview links to test and live Customer Areas without those product distinctions (lines 13 and 36). This omission does not establish that Issuing credentials migrated or that earlier access paths closed.
>
> Both captures already label API versions 1 and 2 deprecated, with no individual operation marked deprecated (2026-09-15 lines 5–9 and 43–59, 2026-12-27 lines 5–9 and 41–57). The use cases, API key and header requirements, credential role, source balance account enablement, version format, test example, environment bases and endpoint catalog remain unchanged (2026-09-15 lines 9–41 and 43–59, 2026-12-27 lines 9–39 and 41–57).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Captured API Explorer overview headed **Transfers API v4**. It presents a cross-product endpoint catalog for payouts to transfer instruments, third-party sends for users with business bank accounts, grant-offer payouts, transaction queries, and outstanding grant balances. Versions 1 and 2 are stated to be deprecated; the page directs new implementations to the latest version. This is an overview and route catalog, not an endpoint request/response schema. See [[adyen]], [[adyen-platforms]], [[adyen-payouts]], [[adyen-business-accounts]], and [[adyen-capital]].

### Key takeaways · 2026-09-15

- Each Transfers API request must use an API key in the `X-API-Key` header. The page distinguishes generation in Customer Area for Platforms or Marketplace setup from Balance Platform Customer Area for Issuing. It also says an additional API-credential role is needed and transfers must be enabled for the **source balance account**, with Adyen-contact setup of roles and permissions. It does not name the role or establish that any account is enabled.
- Endpoint versioning uses a `vXX` URL suffix. The shown test base is `https://balanceplatform-api-test.adyen.com/btl/v4`; the separate going-live passage requires a live Customer Area key and identifies `https://balanceplatform-api-live.adyen.com/btl/v4`. These are documented environments, not evidence of current eligibility or a live operation.
- The catalog routes to GET/POST grants, GET transactions, GET/POST transfers, transfer approval/cancellation/returns, and POST cashouts. A listed method and short summary do not establish required fields, approval conditions, response codes, status transitions, settlement or bank receipt. Follow the exact endpoint reference and relevant product guide for those claims.

### Detail locators · 2026-09-15

- Version/deprecation, use cases, key and role prerequisites, and environment: pinned raw lines 5–41.
- Endpoint catalog: `## Endpoints` → `### General`, lines 43–59.

### Related · 2026-09-15

- [[adyen-platform-internal-transfers]] — internal balance-account movement is one narrower transfer context.
- [[adyen-api-access]] — API credential context.

## Raw Sources

- [[raw/adyen/api-explorer/transfers/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/transfers/latest/overview/2026-09-15|Captured Transfers API v4 overview (2026-09-15)]]
