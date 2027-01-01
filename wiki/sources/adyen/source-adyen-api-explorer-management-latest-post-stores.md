---
title: "Adyen Management API POST /stores — create store"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/stores"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/stores/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/stores/2026-09-15.md"
tags: [adyen, management-api, stores, point-of-sale]
---

## Overview

The 2026-12-27 Management API v3 TEST reference documents POST /stores. The caller creates a store for the merchant account identified by merchantId using an API credential with the Management API—Stores read and write role. Live rate limits apply, but their values are unspecified (lines 5–16, 42).

## Key takeaways

Required request properties are address with country, description, merchantId, phoneNumber and shopperStatement. Country-specific address and externalReferenceId conditions apply. Multiple merchant business lines require businessLineIds. If omitted, the merchant account’s business line is used (lines 20–33, 42–45).

Phone numbers must begin with + and the country code. Spaces, hyphens and brackets are allowed. Optional localizedInformation requires localShopperStatement with both scripts for Japan. Localized names and addresses have separate onboarding rules (lines 34–43).

An omitted reference defaults to Adyen’s generated store ID. The request field shopperStatement cannot exceed 22 characters or consist entirely of digits. Split and sub-merchant fields have separate conditions (lines 44–53).

HTTP 200 indicates success. Stores start active. Inactive blocks new terminal transactions but permits outstanding captures. Closed is irreversible for the store and returns its terminals to merchant inventory. Creation alone does not establish terminal readiness (lines 78–119). Errors appear at lines 122–219. The example self-link uses v1 despite the v3 server listing (lines 16, 246).

> [!info] Documentation changes
> The 2026-09-15 request and response descriptions said Adyen converts and validates differently formatted phone numbers against E.164 (lines 39, 100). On 2026-12-27 the request explicitly rejects numbers lacking the initial + and country code, permits spaces, hyphens and brackets, and allows a phone number from a different country than the store address. The optional response field retains E.164 without the conversion wording (lines 43, 108). Neither capture establishes when validation changed or whether all conversion ceased.
>
> Both captures require script and value for local shopper statement entries and specify both ja-Hani and ja-Kana for Japan. December adds script-specific character rules and optional localizedInformation.localStoreName and localizedInformation.localizedAddress arrays to both tables for payment method onboarding in Japan (2026-09-15 lines 34–37, 95–98 and 2026-12-27 lines 34–41, 99–106). Each new array accepts an empty array. Name entries require script and value and have a narrower ja-Kana symbol list than statements. Japanese stores supplying nonempty localized address arrays must include both scripts.
>
> The 2026-10-31 wiki summary overstated the business-line default by saying the merchant account’s business line is used otherwise. Both captures specify that the merchant account’s business line is used when businessLineIds is omitted and require businessLineIds when the merchant account has multiple business lines (2026-09-15 lines 31, 91 and 2026-12-27 lines 31, 95). The externalReferenceId conditions at line 33 in both captures are unchanged.
>
> The operation, credential role, v3 TEST server, live rate-limit warning, store status meanings, error schemas and examples remain unchanged, including the illustrative v1 self-link (2026-09-15 lines 5–16, 51–71, 106, 114–242 and 2026-12-27 lines 5–16, 55–75, 114, 122–250).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Management API Explorer capture documents `POST /stores` on the `/v3` test server. It creates a store under the request's `merchantId`, with the `Management API—Stores read and write` credential role. The page flags live-environment rate limits without giving their values. The store resource is distinct from its merchant account and any assigned terminal.

### Key takeaways · 2026-09-15

- The request property table requires `address`, `description`, `merchantId`, `phoneNumber` and `shopperStatement`. Within `address`, `country` is required and `stateOrProvince` is additionally required for Australia, Brazil, Canada, India, Mexico, New Zealand and the US. `businessLineIds` becomes required if the merchant has multiple business lines; otherwise the merchant account's business line is used. `externalReferenceId` is required for Brazil CNPJ and optional for the stated France/Australia uses.
- Optional `reference` is the store code with a restricted character set; if omitted, it is populated with Adyen's generated `id`. This endpoint page does not state a uniqueness scope for that reference. `shopperStatement` has a 22-character maximum and cannot be all digits. Japan local shopper statements require both listed scripts when localized information applies. Optional split configuration and registered payment-facilitator sub-merchant data have their own field conditions; consult `## Parameters`.
- A 200 response schema includes optional generated `id`, merchant ID, address, reference and `status`. The status description says new stores are assigned `active` automatically; `inactive` blocks terminals from new transactions while outstanding capture remains possible, and irreversible `closed` reassigns terminals to merchant inventory. Creating an active store alone does not establish terminal assignment, boarding, payment methods or successful payment processing.
- The success example's self link uses `/v1/stores` despite the `/v3` server. Its example values are illustrative and do not prove live store existence. Listed errors are 400, 401, 403, 422 and 500; this capture gives no detailed live rate limit, propagation timing or current `latest` version.

### Detail locators · 2026-09-15

- `## Parameters` → request requiredness, conditional country/business-line/external-reference fields, store code, localized statement, split and sub-merchant fields.
- `## Request examples` → illustrative US store request.
- `## Responses` → 200 store fields/status effects and generic error schemas.
- `## Response examples` → illustrative 200 payload and `/v1` self-link mismatch.

### Related · 2026-09-15

- [[adyen]] — provider.
- [[adyen-pos-store-management]] — store lifecycle and terminal readiness context.
- [[adyen-account-structure]] — merchant/store hierarchy.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/stores/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/stores/2026-09-15|2026-09-15 captured API Explorer reference]]
