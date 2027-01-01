---
title: "Adyen POS Store Management"
type: concept
category: technology
tags: [adyen, point-of-sale, management-api, stores]
---

## Definition

Adyen POS store administration is distinct from Terminal API payment messaging. Merchants can create stores in the Customer Area, or automate store retrieval, creation, updates, status changes and payment-method settings through Management API. The two setup routes have their own credential and configuration requirements; see the respective source guides.

## Operational boundary

**Requesting payment methods.** The earlier wiki made the merchant account the requester. In the test or live Customer Area a user requests additional payment methods for the account. December 27 also allows one or more selected stores when the account has stores. The guide requires a POS integration, Change payment methods and View payments roles and lists a Payment method webhook subscription. September 15 named Change payment methods and did not describe the store selector. [[source-adyen-docs-point-of-sale-what-we-support-payment-methods-add-payment-methods]]

Adding a payment method to a store is asynchronous. Adyen sends the Management `paymentMethod.created` webhook after adding the method to the store. The method must be activated automatically or by Support, depending on the method, before the terminal receives and applies the configuration. A request or webhook alone does not establish terminal readiness. For Customer Area requests, correct immediate errors before resubmission. The October 13 wiki blurred an absent subscription with a missing alert. On both dates the 24-hour wait before retrying applies when the request fails after submission and the user lacks a webhook subscription. Silence alone does not establish failure. [[source-adyen-docs-point-of-sale-what-we-support-payment-methods-add-payment-methods]]


**Management API.** A store created through the API starts active without payment methods. Assign and board terminals before processing. Use the platform-unique store ID for store PATCH requests. The human-readable reference is unique within the merchant account. The October 13 wiki summary of the September automation guide said PATCH takes only intended changes. Both captures instruct the caller to include only intended changes, including nested parameters. Neither establishes automatic filtering. [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]]

**Customer Area.** The December guide moves merchant account requests from Account to Settings > Merchant accounts. In both captures store creation shows regional defaults and lets users select additional payment methods. December specifies a POS integration and the Merchant POS Terminal Management Admin role for creating, editing or closing stores. [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure]]

> [!warning] Permanent closure through either channel
> Both December guides require operators to stop terminal use and verify `unconfirmedBatchCount` is zero in each terminal’s diagnosis response. If positive, defer closure, check connectivity to Adyen and repeat until zero. Closing a store loses unsent store-and-forward payments, prevents initiating payments or refunds on its terminals and returns them unassigned to inventory. Reassign and board terminals before reuse. Reports remain available and past data is retained. [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure]] [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]]
>
> **API.** The October 13 wiki summary omitted the channel when it said to make the store inactive first. The September procedure concerned Management API status changes. December explicitly requires separate PATCH requests to `inactive` and then `closed`. Inactivity is reversible and blocks new transactions while permitting outstanding captures. September specified immediate return to inventory on closure. December leaves the timing unspecified. [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]]
>
> **Customer Area.** After the terminal checks, select one or more stores under Devices > Stores, choose Close store, review the impact and confirm. This procedure does not prescribe an inactive-first step. [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Store phone numbers.** The earlier Management v3 TEST POST and PATCH request descriptions discussed E.164 conversion and validation. They did not guarantee acceptance without an initial `+` and country code. December 27 explicitly rejects supplied numbers lacking that prefix, permits spaces, hyphens and brackets and allows a phone country different from the address country. The merchant-scoped POST examples still omit the plus sign. The examples do not establish acceptance or actual response formatting. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-stores]] [[source-adyen-api-explorer-management-latest-post-stores]] [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-storeid]] [[source-adyen-api-explorer-management-latest-patch-stores-storeid]]
>
> The November 3 wiki understated the Japan requirement for merchant-scoped POST. Both captures mark `localizedInformation` optional yet require both `ja-Hani` and `ja-Kana` shopper statements for Japan. The optional marker establishes no exemption. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-stores]]
>
> The wiki found v1 links in the listing and single-store examples for both merchant-scoped and direct store GET operations on both dates, despite the TEST v3 server. The examples also show spaces outside the documented store reference character set. Both listings illustrate two records with `pageSize=1` and page 2 links with `pagesTotal=1`. Use the documented operation and check actual pagination. The examples do not establish valid input or runtime behavior. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores]] [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-storeid]] [[source-adyen-api-explorer-management-latest-get-stores]] [[source-adyen-api-explorer-management-latest-get-stores-storeid]]

## Sources

- [[source-adyen-api-explorer-management-latest-patch-stores-storeid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference covers PATCH /stores/{storeId} for updating selected store fields and changing store status, including irreversible store closure.

> [!info] Reading the examples
> The November 3 wiki overstated the version discrepancy. For `PATCH /stores/{storeId}`, the wiki found a TEST v3 server and v1 example self-links in both the November 3 and December 27 captures. These illustrative links establish no competing operation route. [[source-adyen-api-explorer-management-latest-patch-stores-storeid]]


- [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-stores]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents POST /merchants/{merchantId}/stores for creating a store under a specified merchant account.

> [!info] Reading the examples
> For merchant-scoped store POST, the wiki found a TEST v3 server and v1 example self-links in both the November 3 and December 27 captures. These illustrative links establish no competing operation route. [[source-adyen-api-explorer-management-latest-post-merchants-merchantid-stores]]


- [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-storeid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference describes how an authorized caller updates selected store details and status through PATCH /merchants/{merchantId}/stores/{storeId}.
> [!info] Reading the examples
> For merchant-scoped store PATCH, the wiki found a TEST v3 server and v1 example self-links in both the November 3 and December 27 captures. These illustrative links establish no competing operation route. [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-stores-storeid]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /merchants/{merchantId}/stores for callers with store read or read-and-write permissions to list a merchant account’s stores by page.

> [!warning] Contradiction
> The wiki found that both merchant-store listing examples include links to page 2 despite `pagesTotal=1` and two entries despite `pageSize=1`. The v1 links do not define the v3 pagination contract. [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores]]


- [[source-adyen-api-explorer-management-latest-get-stores-storeid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /stores/{storeId} for retrieving one store’s details by ID.

> [!info] Reading the examples
> For `GET /stores/{storeId}`, the wiki found a TEST v3 server and v1 example self-links in both the November 3 and December 27 captures. These illustrative links establish no competing operation route. [[source-adyen-api-explorer-management-latest-get-stores-storeid]]


- [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-stores-storeid]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /merchants/{merchantId}/stores/{storeId} for retrieving one store’s details under a specified merchant account.


- [[source-adyen-api-explorer-management-latest-post-stores]] — 2026-12-27 · The 2026-12-27 Management API v3 TEST reference documents POST /stores for creating a store under a specified merchant account.


- [[source-adyen-api-explorer-management-latest-get-stores]] — 2026-12-27 · The 2026-12-27 Adyen Management API v3 TEST reference documents GET /stores for callers retrieving paginated store records with a qualifying Stores role.


- [[source-adyen-docs-point-of-sale-payment-facilitators]] — POS payment-facilitator guide (2026-09-15 snapshot) for sub-merchant store `subMerchantData`, Management API role and standalone store-only route; full commercial/data model belongs to [[adyen-pos-payment-facilitators]].


- [[source-adyen-docs-point-of-sale-what-we-support-payment-methods-add-payment-methods]] — 2026-12-27 · Adyen’s 2026-12-27 POS guide covers how users request additional payment methods for a merchant account or selected stores in the test or live Customer Area.


- [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure]] — 2026-12-27 · The 2026-12-27 Adyen point-of-sale guide covers account structure and Customer Area store creation, editing and permanent closure.


- [[source-adyen-docs-point-of-sale-design-your-integration-determine-account-structure-automate-store-management]] — 2026-12-27 · The 2026-12-27 Adyen POS Management API guide covers merchant store administration, store-specific payment methods and precautions for permanent store closure through the API.
