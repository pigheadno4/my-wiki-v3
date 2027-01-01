---
title: "Adyen Management API v3: update a store"
type: source
date_ingested: 2026-11-03
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/patch/stores/(storeId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/patch/stores/(storeId)/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/patch/stores/(storeId)/2026-11-03.md"
tags: [adyen, management-api, point-of-sale, stores]
---

## Overview

The 2026-12-27 Management API reference documents PATCH /stores/{storeId} for updating selected store parameters. The caller needs the unique store ID in the path and an API credential with the Management API—Stores read and write role. The listed TEST server uses v3. Live rate limits apply without a stated numeric limit (lines 5–24).

## Key takeaways

The request table marks all top-level properties optional, subject to conditions. Country cannot change. State or province is required in seven countries and externalReferenceId is required for Brazilian CNPJ. Phone numbers must start with + and the country code. Spaces, hyphens, brackets and a different phone country from the store address are allowed (lines 27–40).

Adyen for Platforms merchants can update split settings. Registered payment facilitators using standalone terminals must supply email, ID, MCC and name within subMerchantData if included (lines 41–49).

Inactivity blocks new transactions while permitting outstanding captures. An inactive store can reactivate or close. A closed store cannot reopen. Its terminals return to merchant inventory and cannot process payments at that store (lines 44, 124).

HTTP 200 confirms request success. The response includes optional Japanese localization data absent from the request table (lines 88–129). Errors cover 400, 401, 403, 422 and 500 (lines 132–229). Both example self links use TEST v1 despite the listed v3 server (lines 17, 256, 289).

> [!warning] Contradiction
> Conflict inferred by the wiki between the earlier broad conversion wording and the later explicit phone restrictions. On 2026-11-03, the request and response descriptions said Adyen would convert and validate differently formatted numbers against E.164. Neither guaranteed acceptance without the leading + and country code (lines 40, 114). On 2026-12-27, the request explicitly rejects numbers missing that prefix, permits spaces, hyphens and brackets, and allows a phone country different from the store address (line 40). The response retains E.164 wording but omits the conversion statement (line 118). The captures do not establish whether or when runtime validation changed or whether all normalization ceased.
>
> On 2026-11-03, the 200 response already required localShopperStatement within optional localizedInformation, with both ja-Hani and ja-Kana statements for Japan (lines 109–112). On 2026-12-27, the response adds script-specific character restrictions for statement values and optional localStoreName and localizedAddress arrays for Japanese payment-method onboarding. Both arrays may be empty. Name entries require script and value. Nonempty Japanese address arrays require both scripts (lines 109–116). Neither request table lists these localization fields (both dates, lines 27–49).
>
> The 2026-11-03 wiki overstated optionality when it said all top-level request fields were optional. Both captures mark externalReferenceId optional in the table but require it for Brazilian CNPJ (2026-11-03 line 39 and 2026-12-27 line 39). Neither establishes whether callers may omit the body itself (both dates, lines 27–49).
>
> The 2026-11-03 wiki also overstated the example version discrepancy by calling it a contradiction. Both captures list TEST v3 at line 17 and illustrate TEST v1 self links (2026-11-03 lines 252, 285 and 2026-12-27 lines 256, 289). The examples establish no competing PATCH route. The operation, credential role, status transitions, error contracts and example payloads remain unchanged (2026-11-03 lines 5–24, 44, 51–85, 120, 128–289 and 2026-12-27 lines 5–24, 44, 51–85, 124, 132–293).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-11-03

The following summary and its line numbers refer to the 2026-11-03 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-03

This captured Management API v3 reference describes `PATCH /stores/{storeId}`: update supported parameters of the store identified by the required, unique path `storeId`. The listed server is `https://management-test.adyen.com/v3`. The API credential needs the **Management API—Stores read and write** role; the page flags Live rate limits without giving a numeric limit. See [[adyen-pos-store-management]] and [[adyen]].

### Key takeaways · 2026-11-03

- Request body fields are optional at the top level. Supported fields include address details (country cannot be changed), business-line IDs, description, external reference, phone number, split configuration, status, and standalone-terminal registered-payment-facilitator `subMerchantData`. If `subMerchantData` is provided, its email, ID, MCC and name are required within that object. The address's `stateOrProvince` is marked optional in the table but described as required for seven listed countries. The external reference has conditional country/payment-method uses and formats.
- `status` permits active → inactive and inactive → active or closed. Inactive blocks new transactions while outstanding captures can still occur. Closing reassigns terminals to merchant inventory and is irreversible; it is not a reversible pause. A 200 store response is not terminal boarding, payment-method readiness, a successful transaction, split booking, or payout.
- The 200 response schema includes store, merchant, address, business-line, status and optional split/sub-merchant fields. `businessLineIds` defaults to the merchant-account business line when unspecified and is required when multiple business lines exist under that account, according to the **response** description; the request field itself is marked optional. The response examples' `self.href` uses `/v1/stores/` while this reference lists a `/v3` server; do not use the example as v3 route evidence.

> [!warning] Contradiction
> This reference lists the TEST server as `/v3` (raw line 17), but both 200 example `self.href` values point to `/v1/stores/` (raw lines 252–253 and 285–286). Those examples do not establish a v3 self-link route, and neither value establishes the correct Live route.

### Detail locators · 2026-11-03

- Purpose, role, Live limit notice, TEST server and path: raw lines 5–24.
- Request schema and conditional fields: raw lines 27–49; three illustrative requests: lines 51–85.
- 200 response schema and status effects: raw lines 86–125.
- Error contracts: raw lines 128–225 (400, 401, 403, 422, 500). The error schema's `requestId` analogy to `pspReference` does not make this a payment response.
- Illustrative 200 responses and older-version `self.href`: raw lines 227–289.

### Related · 2026-11-03

- [[source-adyen-api-explorer-management-latest-post-stores]] — store creation.
- [[adyen-pos-store-management]] — store administration and terminal-readiness context.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/patch/stores/(storeId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/patch/stores/(storeId)/2026-11-03|PATCH /stores/{storeId} captured 2026-11-03]]
