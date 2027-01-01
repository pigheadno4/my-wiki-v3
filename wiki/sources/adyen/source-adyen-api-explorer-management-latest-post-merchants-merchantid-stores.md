---
title: "POST /merchants/{merchantId}/stores — Create a store | Adyen"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/merchants/(merchantId)/stores"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/stores/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/stores/2026-11-03.md"
tags: [adyen, management-api, stores, point-of-sale]
---

## Overview

The 2026-12-27 Management API reference documents POST /merchants/{merchantId}/stores for creating a store under the merchant account identified by the required path parameter. The caller’s API credential needs the Management API—Stores read and write role. The listed server is TEST v3. Live rate limits apply, with no values given here (lines 5–23).

## Key takeaways

The request table requires address, description, phoneNumber and shopperStatement. Address requires country. Regional requirements and business-line defaults and exceptions appear at lines 29–39. Japan requires both ja-Hani and ja-Kana shopper statements. Optional localStoreName and localizedAddress arrays support Japanese payment method onboarding (lines 40–47).

The phone number must start with + and the country code. Both examples omit + (lines 48, 67, 112, 249). An omitted reference defaults to the generated store ID. shopperStatement allows up to 22 characters and cannot be all numbers. Split settings and standalone-terminal sub-merchant requirements appear at lines 49–58.

Success can return store data with 200 or no content with 204. Creation assigns active automatically. Inactive blocks new terminal transactions but permits outstanding captures. Closed is irreversible and returns terminals to merchant inventory (lines 82–127). Errors appear at lines 130–227. The example self-link uses v1 despite the v3 server (lines 16, 254).

> [!warning] Contradiction
> Conflict identified by the wiki between the 2026-12-27 phone descriptions and the unchanged examples. On 2026-11-03, the request and 200 response descriptions said Adyen converted and validated other formats against E.164 (lines 44, 104). On 2026-12-27, the request explicitly rejects numbers lacking a leading + and country code, allows spaces, hyphens or brackets and permits a phone country different from the store address. The response describes E.164 with + and the country code without the conversion statement (lines 48, 112). Both examples still show 13123456789 without + (2026-11-03 lines 63, 241 and 2026-12-27 lines 67, 249). They establish neither acceptance nor actual response formatting. The captures do not establish whether or when runtime validation changed.
>
> The 2026-11-03 wiki summary overstated the optionality of Japanese shopper statements by making the two-script requirement conditional on choosing the localized field. Both captures mark localizedInformation optional but expressly require both ja-Hani and ja-Kana shopper statements for Japan. Neither states an exemption for omitting the parent (2026-11-03 lines 40–43, 99–102 and 2026-12-27 lines 40–43, 103–106).
>
> December adds script-specific shopper statement character rules and optional localStoreName and localizedAddress arrays for Japanese payment method onboarding in both tables. Each array may be empty. Each supplied localStoreName entry requires script and value. For Japanese stores, a nonempty localizedAddress must include both ja-Hani and ja-Kana addresses (2026-11-03 lines 40–44, 99–104 and 2026-12-27 lines 40–48, 103–112).
>
> The operation, credential role, TEST v3 server, live-limit notice, other request conditions, success and error codes and status meanings remain unchanged (2026-11-03 lines 5–39, 45–54, 76–98, 105–219 and 2026-12-27 lines 5–39, 49–58, 80–102, 113–227). The wiki also identifies a persistent discrepancy between the listed v3 server and the example v1 self-link (2026-11-03 lines 16, 246 and 2026-12-27 lines 16, 254). Neither example establishes the versioned route for a subsequent call.

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03 Management API reference describes `POST /merchants/{merchantId}/stores` on the listed `https://management-test.adyen.com/v3` server. It creates a store for the merchant account identified by required path `merchantId`. The API credential needs the `Management API—Stores read and write` role. The page flags live rate limits without stating values. The store, merchant account, optional business lines, balance account and split profile have distinct identifiers. See [[adyen]], [[adyen-pos-store-management]] and [[adyen-platforms]].

### Key takeaways · 2026-11-03

- The request-body table marks `address`, `description`, `phoneNumber` and `shopperStatement` required. Inside `address`, `country` is required; `stateOrProvince` is additionally required for Australia, Brazil, Canada, India, Mexico, New Zealand and the US. The page does not separately state whole-body requiredness.
- `businessLineIds` is optional when the merchant account has one business line, which is then used by default; it becomes required when the merchant has multiple business lines. `externalReferenceId` is required for Brazil CNPJ, with the stated format, and optional for France SIRET and Australia Zip. Optional `reference` is the store code; if omitted, Adyen populates it from the generated store `id`. `shopperStatement` is limited to 22 characters and cannot consist only of numbers.
- Optional `localizedInformation`, `splitConfiguration` and `subMerchantData` have nested conditions. Japan requires `ja-Hani` and `ja-Kana` local shopper statements when using the localized field. The split configuration can name a balance account and split profile; these settings are not evidence that any amount was split or booked. Registered payment facilitators using standalone terminals may supply sub-merchant data, whose listed children are required within that optional object.
- The page documents `200` with an optional store `id`, `merchantId`, `reference`, `status`, address and other store fields, and also lists `204` with no additional content. It says `active` is assigned automatically upon creation; `inactive` blocks terminals under the store from new transactions while outstanding captures remain possible, and `closed` is irreversible and reassigns those terminals to merchant inventory. A creation response does not itself show terminal assignment, payment-method activation, authorization, capture or settlement.
- Listed errors are `400`, `401` authentication required, `403` insufficient permissions, `422` validation and `500`. The reference does not state an idempotency contract, propagation timing, or an asynchronous approval step for store creation.

> [!warning] Contradiction
> The listed API server is `/v3`, but the `200` example's `_links.self.href` uses `/v1/stores/`. The example does not resolve the version mismatch or establish the route to use for subsequent calls.

### Detail locators · 2026-11-03

- Purpose, required credential role, live-limit notice and TEST v3 server: raw lines 5–16.
- Path merchant identity and request body, including conditional address, business line, tax-reference, local statement, split and sub-merchant fields: raw lines 18–54.
- Illustrative request: raw lines 56–75.
- `200` response fields and store status meanings: raw lines 76–115; bodyless `204`: lines 118–119.
- `400`, `401`, `403`, `422`, `500` schemas: raw lines 122–219. Illustrative `200` response and v1 self-link: lines 221–249.

### Related · 2026-11-03

- [[source-adyen-api-explorer-management-latest-post-stores]] — Separate company-scoped store creation reference with body `merchantId`.
- [[source-adyen-docs-platforms-manage-stores]] — Platform store-management guidance.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/stores/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/stores/2026-11-03|Pinned Adyen merchant-scoped store creation reference (2026-11-03)]]
