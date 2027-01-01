---
title: "Adyen Docs: Automate store management"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/design-your-integration/determine-account-structure/automate-store-management"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/design-your-integration/determine-account-structure/automate-store-management/2026-12-27.md"
  - "adyen/docs/point-of-sale/design-your-integration/determine-account-structure/automate-store-management/2026-09-15.md"
tags: [adyen, point-of-sale, management-api, stores, payment-methods]
---

## Overview

Adyen’s 2026-12-27 guide covers POS merchants managing stores and payment methods through the Management API. Manual store management is available in Customer Area. API access requires a POS integration and a credential with an API key and both read and read/write roles for Stores and Payment methods. Cloud-based Terminal API integrations may reuse their key. Live store-related endpoints have rate limits (lines 19–41).

## Key takeaways

Store references are unique within a merchant account. For PATCH, use Adyen’s unique store ID and include only intended changes, including within nested objects. The country cannot be changed (lines 45–49, 2808–2833).

New stores start active without payment methods. Assign and board terminals and add supported methods individually. The POST table marks businessLineId required despite its omission from the American Express curl example. Check enablement by GET with the store ID in the query. Update settings using the method/store-specific payment method ID (lines 55, 1460–1481, 1492–1503, 1959–1975, 2351–2361).

Before permanent API closure, stop terminal use and diagnose every terminal. If unconfirmedBatchCount exceeds zero, check connectivity to Adyen and repeat until zero. Unsent store-and-forward payments are lost at closure. PATCH the store to inactive, then separately to closed. Inactivity blocks new transactions but permits outstanding captures. Closure prevents initiating payments or refunds on the store’s terminals, returns them to inventory and preserves reports and past data. Reuse elsewhere requires reassignment and boarding (lines 57–59, 2818–2819, 2833, 3144–3165).

> [!info] Documentation changes
> The 2026-09-15 guide already documented reversible inactivity, outstanding captures during inactivity, permanent closure from inactive and immediate terminal reassignment to merchant inventory (lines 53–57, 1723). The 2026-12-27 guide retains those transitions and adds explicit closure precautions. Stop terminal use, diagnose each terminal and verify unconfirmedBatchCount is zero. If positive, check connectivity to Adyen and repeat until zero before requesting inactive and then closed separately. Closure loses unsent store-and-forward payments, prevents initiating payments or refunds on the store’s terminals and preserves reports and past data. December describes unassignment and return to inventory without specifying timing (lines 55–59, 2833, 3144–3165).
>
> The earlier wiki summary of the 2026-09-15 guide overstated the scope of the inactive-first instruction by leaving the channel unspecified. September documented Management API status changes and mentioned manual management separately (lines 19, 57, 1706–1723). December explicitly scopes the two-step closure procedure to the API (2026-12-27 lines 21, 59, 3163–3165). Neither capture establishes the Customer Area procedure.
>
> The earlier wiki’s 2026-09-15 summary also overstated API behavior by saying store PATCH “takes only intended changes.” Both captures instruct the caller to include only parameters it intends to update, including nested parameters. An empty address.line3 removes that line in the example. Neither guide establishes that the API detects or filters unintended changes (2026-09-15 lines 1698–1700, 1725–1743, 2026-12-27 lines 2808–2810, 2835–2853).
>
> Credential roles, conditional cloud-based key reuse and live rate limits remain unchanged (2026-09-15 lines 34–39, 2026-12-27 lines 36–41). December separates latest and earlier payment-method examples. Its Node JavaScript v30.0.0 to latest POST example uses storeIds, while v16.2.0–v27.0.0 retains September’s singular storeId. The wiki identifies an unresolved discrepancy in both captures between the required businessLineId table entry and its omission from the American Express curl examples. The examples do not establish permission to omit it (2026-09-15 lines 1042–1048, 1059–1070, 1156–1169, 2026-12-27 lines 1473–1479, 1492–1503, 1616–1632, 1747–1758, 1844–1857).

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 point-of-sale documentation snapshot explains how a POS integrator uses the Management API to retrieve, create, and update stores and to add or update a store's payment methods. Stores can also be managed manually in Customer Area. This page concerns merchant/store administration, not Terminal API payment messages or proof that an account is currently enabled. [[adyen]] · [[adyen-pos-store-management]]

### Key takeaways · 2026-09-15

- The stated prerequisites are an Adyen POS integration and an API credential/API key with Management API Stores read and read/write plus Payment methods read and read/write roles. A cloud-communications Terminal API integration may reuse its existing API key. Live store-related Management API endpoints have rate limits.
- A store's human-readable reference is unique within its merchant account, while Adyen generates a platform-unique store ID. Older stores without an assigned ID cannot be updated by PATCH under this snapshot. Use the unique store ID for updates, not a reference shared across merchant accounts.
- GET can list stores accessible to the API key or scope to a merchant account; POST can create under the account-level or merchant-level store route. Know the merchant account ID first. The merchant-level POST route takes that ID in the path rather than requiring it in the body.
- A new store is active but has no payment methods. Add methods individually through merchant payment-method settings; the resulting method ID is specific to the method/store combination. A listed Management API method may be web-only and unsupported by terminals. Assigning and boarding terminals is also needed for an active store to transact.
- Inactivating an active store blocks new transactions but permits capture of outstanding transactions and sets store transaction and Store-and-Forward limits to zero. Closure requires inactive first, immediately moves its terminals to merchant inventory, and cannot be reversed; terminals need reassignment and boarding before further transactions.

### Detail locators · 2026-09-15

- **Requirements and identity:** raw headings “Requirements” and “Store identification” (lines 28–47), including credential roles, live rate limits, reference scope, and legacy stores without IDs.
- **Status transitions:** “Opening and closing stores” (lines 49–57). Treat close as an irreversible operational change, not a reversible pause.
- **Retrieve:** “Get a list of stores” and “Get the details of a specific store” (lines 66–341). GET `/stores` returns stores accessible to the API key; GET `/merchants/{merchantId}/stores` scopes to a merchant. Reference filtering on the account-level route can return matches from multiple merchants; response pagination and example SDK calls are in raw.
- **Create:** “Create a store” (lines 518–547), with account-level POST `/stores` and merchant-level POST `/merchants/{merchantId}/stores`. Consult its field table for address and shopper-statement constraints, Japan-only localized information, and the Adyen for Platforms-only split configuration. Example payloads and test URLs in the following tabs are illustrations, not eligibility or live-operation proof.
- **Payment methods:** “Manage payment methods” (lines 1027–1050) and “Update a payment method” (lines 1464–1480). GET, POST, and PATCH use merchant payment-method-settings routes; the POST example's store ID belongs in the request body, whereas GET filtering uses a store ID query parameter. The raw POST field table (lines 1046–1048) marks `businessLineId` required and names `storeIds`, yet the curl and some SDK examples omit `businessLineId`, and some examples use singular `storeId`. The store ID belongs in the POST body, but these examples do not resolve the field shape or account/business-line requirements; verify the current API Explorer request schema and applicable account scope before constructing a call. Inspect the raw for the supported-method caveat.
- **Store PATCH:** “Update a store” (lines 1696–1722). PATCH `/stores/{storeId}` or `/merchants/{merchantId}/stores/{storeId}` takes only intended changes, including nested address fields; an empty `line3` is the page's removal example. The store country cannot be updated. The raw also limits `externalReferenceId` to Zip in this PATCH table and `splitConfiguration` to Adyen for Platforms merchants.
- The page links API Explorer “latest” endpoints and shows `management-test.adyen.com/v3` curl examples plus SDK examples with differing library versions. Verify current endpoint version, roles, and eligibility before implementation.

### Related · 2026-09-15

- [[adyen-pos-store-management]] — POS store and payment-method administration concept
- [[adyen-terminal-api]] — terminal messaging boundary
- [[adyen-api-access]] — general API credential and role scope

### Related raw API references · 2026-09-15

The linked API Explorer endpoints and linked account-structure, terminal-assignment, payment-method-variant, and rate-limit pages were not read for this entry; use them as navigation only.

## Raw Sources

- [[raw/adyen/docs/point-of-sale/design-your-integration/determine-account-structure/automate-store-management/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/design-your-integration/determine-account-structure/automate-store-management/2026-09-15|Adyen Automate store management, fetched 2026-09-15]]
