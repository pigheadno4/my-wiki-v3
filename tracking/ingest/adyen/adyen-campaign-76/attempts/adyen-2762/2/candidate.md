---
title: "PATCH /merchants/{merchantId}/stores/{storeId} — update a store | Adyen"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(storeId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(storeId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(storeId)/2026-11-03.md"
tags: [adyen, management-api, point-of-sale, stores, store-status]
---

## Overview

The 2026-12-27 Adyen Management API reference documents PATCH /merchants/{merchantId}/stores/{storeId} on the v3 TEST server. The caller needs both path IDs and an API credential with the Management API—Stores read and write role. Only selected store parameters can change. Live rate limits apply, with no figure specified here (lines 5–24).

## Key takeaways

The request table marks all eight top-level properties optional and leaves whole-body requiredness unstated. Country cannot change. Address and external identifier requirements vary by country. A supplied phone number must begin with + and the country code, which may differ from the store address country (lines 27–40).

For registered payment facilitators using standalone terminals, supplying subMerchantData requires email, a caller-created id, a four-digit mcc and name. The wiki flags a space in the example name despite the alphanumeric specification (lines 45–49, 80, 317).

Stores start active. The caller can make an active store inactive, then reactivate or permanently close it. Inactivity blocks new transactions while permitting outstanding captures. Closure returns terminals to merchant inventory and prevents them from processing payments (lines 44, 124).

A 200 describes success with a store response, including optional Japanese localization data. A 204 confirms processing without additional content (lines 88–133). The wiki flags the unexplained v1 store self-links in all three 200 examples alongside the listed v3 TEST server (lines 16, 260, 291, 324).

> [!warning] Contradiction
> Conflict between the alphanumeric subMerchantData.name specification and the example “Test Merchant” remains apparent to the wiki. Both request tables specify an alphanumeric name of up to 22 characters, yet both request and response examples include a space (2026-11-03, lines 49, 80, 125, 313 and 2026-12-27, lines 49, 80, 129, 317). The examples establish neither a documented exception nor runtime acceptance.
>
> The 2026-11-03 wiki summary described conversion of differently formatted phone numbers too broadly. The earlier request and response descriptions specified E.164 with + and the country code and described conversion and validation of other formats. They did not guarantee acceptance of numbers missing that prefix (2026-11-03, lines 40, 114). The 2026-12-27 request explicitly rejects numbers missing the prefix, permits spaces, hyphens and brackets, and allows the phone and store address countries to differ. The response retains E.164 and drops the conversion wording (2026-12-27, lines 40, 118). The captures establish neither whether runtime validation changed nor when any change took effect.
>
> On 2026-11-03, the optional 200 response object localizedInformation required localShopperStatement with script and value per entry and both ja-Hani and ja-Kana for Japan (lines 109–112). On 2026-12-27, those requirements remain. The response adds script-specific character rules for statement values and optional localStoreName and localizedAddress arrays for payment method onboarding in Japan. Both arrays may be empty. Name entries require script and value with distinct character rules. Nonempty Japanese address arrays require both scripts (lines 109–116). Neither request table lists localizedInformation (both dates, lines 27–49).
>
> The operation, credential role, required path IDs, country restriction, status transitions and request examples remain unchanged (both dates, lines 5–39, 41–85). Success and error codes and the three response examples also remain unchanged (2026-11-03, lines 88–89, 128–324 and 2026-12-27, lines 88–89, 132–328). The wiki's version concern persists. Both captures list a v3 TEST server at line 16 but show v1 store self-links in the examples (2026-11-03, lines 256, 287, 320 and 2026-12-27, lines 260, 291, 324).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This 2026-11-03-captured [[adyen]] Management API store-update reference describes `PATCH /merchants/{merchantId}/stores/{storeId}` on the listed TEST `https://management-test.adyen.com/v3` server. The API credential needs the **Management API—Stores read and write** role, and both the merchant-account ID and the Adyen store ID are required path parameters. The operation updates only some store parameters. See [[adyen-pos-store-management]]. [Raw: lines 5–24]

### Key takeaways · 2026-11-03

- The request-body table marks `address`, `businessLineIds`, `description`, `externalReferenceId`, `phoneNumber`, `splitConfiguration`, `status` and `subMerchantData` optional. It does not mark the whole body as required. A store's country cannot be updated. Within an address, `stateOrProvince` is required for Australia, Brazil, Canada, India, Mexico, New Zealand and the United States. [Raw: lines 27–45]
- `externalReferenceId` is required for a Brazil CNPJ in the stated format, optional for France SIRET (up to 14 digits) and Australia Zip (up to 50 digits). The documented phone input is E.164 with country code, with conversion and validation if a different format is passed. `splitConfiguration` names separate balance-account and split-profile IDs; those settings describe booking rules, not a completed split or payment. [Raw: lines 37–43]
- `subMerchantData` is an optional parent for registered payment facilitators transacting on standalone terminals, but its `email`, scheme-facing `id`, four-digit `mcc` and `name` are marked required within it. Its `id` is created by the caller and is distinct from the path's Adyen store ID; the field table gives length/format limits and says `name` overwrites the shopper statement on the card statement. [Raw: lines 45–49]
- Status starts `active` on creation. This PATCH permits `active` → `inactive`, and `inactive` → `active` or `closed`. An inactive store blocks new transactions while captures of outstanding transactions remain possible. Closing is irreversible and reassigns its terminals to merchant inventory, where they cannot process payments. The page does not specify when every device reflects the change. [Raw: lines 44, 120]
- A `200` is a succeeded request with a store response whose fields include optional store/merchant IDs, address, business-line IDs, references, status, split configuration and sub-merchant data. The response table marks `address.country` required within an optional address and describes business-line fallback/conditional multiplicity; these response statements do not override the request table's optional top-level fields. A separate `204` says processing succeeded with no additional content. Neither response proves terminal boarding, payment authorization, capture settlement or bank receipt. [Raw: lines 88–129]
- The page lists `400`, `401`, `403`, `422` and `500` errors with structured problem fields, and links to live rate limits without stating a number. It gives no idempotency, retry or propagation guarantee. [Raw: lines 13, 132–229]

> [!warning] Contradiction
> The listed TEST server uses `/v3`, while all three `200` response examples put a `/v1/stores/` URL in `_links.self.href`. The snapshot does not reconcile those versions; an example link is not proof of the endpoint's v3 route or current live behavior. [Raw: lines 15–16, 235–320]

### Detail locators · 2026-11-03

- Credential role, environment and required path IDs: raw lines 5–24.
- Request fields, conditional children and status transition rules: raw lines 27–49.
- Three request examples: raw lines 51–85.
- `200` response fields, nested requiredness and separate `204`: raw lines 86–129.
- Error statuses and problem-body fields: raw lines 132–229.
- Three `200` examples and their `/v1/stores/` self links: raw lines 231–323.

### Related · 2026-11-03

- [[adyen-pos-store-management]] — primary store administration concept
- [[adyen-terminal-management]] — terminal assignment and boarding context

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(storeId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/merchants/(merchantId)/stores/(storeId)/2026-11-03|Management API store PATCH — captured 2026-11-03]]
