---
title: "Manage payment methods in Customer Area | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/payment-methods/customer-area"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/payment-methods/customer-area/2026-12-27.md"
  - "adyen/docs/platforms/payment-methods/customer-area/2026-09-15.md"
tags: [adyen, platforms, payment-methods, customer-area, account-holders]
---

## Overview

The December 27, 2026 Adyen for Platforms guide covers Customer Area payment-method requests for users’ stores under a merchant account. Methods must support the currency and integration. Some may require the Management API. Use that API if live Customer Area lacks Request payment methods (lines 21–29, 41–46, 49–66).

## Key takeaways

Customer Area requires an online or point-of-sale integration, Change payment methods and View payments roles, a payment method webhook subscription, and an existing business line and store. Adyen sends paymentMethod.created after asynchronous addition (lines 37–47, 68–72).

Despite default enablement, pending methods are hidden, unusable and unavailable for activation or deactivation. After review, Adyen adds them automatically when the account holder’s receivePayments is enabled, allowed and valid. Updating documents cannot reverse rejected verification (lines 99–115, 215–230).

Customer Area supports country edits. Discover and Diners Club International must be activated or deactivated together. Deactivated methods remaining inactive and unused for 90 days are deleted automatically. Store closure makes linked methods inactive and triggers deletion after 90 days (lines 241–265).

Currency changes require the Management API—Payment methods read and write role on the API credential. Select the merchant account’s payment method configuration and verify that storeIds includes the intended store for store-level changes. Read currencies, PATCH the complete replacement list and verify it by GET. An empty list accepts all supported currencies. PATCH the method’s enabled field to false to stop acceptance (lines 267–319).

> [!warning] Contradiction
> Conflict between the October 18, 2026 wiki summary and its September 15, 2026 evidence. The wiki called both account-holder payloads test examples. Only the account-holder webhook explicitly identifies the test environment. Neither capture specifies an environment for the GET response. The separate Visa creation webhook explicitly identifies test in both captures (September 15 lines 66–83, 105–155, 157–201 and December 27, 2026 lines 74–91, 117–167, 169–213).
>
> September 15 listed Change payment methods and described requests in test or live Customer Area. December 27 adds View payments and directs platforms without the live request option to the Management API. Both retain currency, integration and method-specific API limitations. The revised wording does not establish withdrawal of test access (September 15 lines 35–47 and December 27 lines 37–53).
>
> September 15 mentioned currency updates in the introduction but directed operators to Support for changes to method defaults. December 27 documents Management API updates using a credential with the Payment methods read and write role. The platform must identify the correct configuration, check storeIds for store-level changes and replace the complete currency list. An empty list accepts all supported currencies. Customer Area country editing remains separate (September 15 lines 21–27, 42, 221–232 and December 27 lines 23–29, 46, 254–319).
>
> Both captures require receivePayments verificationStatus valid, enabled true and allowed true. December 27 explicitly describes pending methods as hidden and unavailable for activation or deactivation, explains remediation and provides for automatic addition after review when all three conditions hold. Updating data or documents cannot change rejected verification (September 15 lines 91–103 and December 27 lines 99–115, 215–230).
>
> Both distinguish immediate submission errors from rare post-submission failures without a webhook subscription and retain the 90-day deletion rules. December 27 adds early permanent deletion through Support after deactivation and the Discover and Diners Club International activation constraint (September 15 lines 85–89, 212–219 and December 27 lines 93–97, 241–252). These documentation changes do not establish when operational behavior changed.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-last-modified [[adyen]] for Platforms guide explains how a platform requests and manages payment methods for users' stores through Customer Area under a merchant account. It distinguishes method request/addition and enabled configuration from the account holder's ability to use the method. After Adyen enables a method, the page says its variants are accepted by default, subject to method, currency, integration and account-holder conditions. This snapshot is not proof of a live method grant, authorized payment, legal seller or merchant-of-record role, or funds movement. [[adyen-platforms]]

### Requirements and request state · 2026-09-15

- The stated prerequisites are an Adyen online or point-of-sale integration, the Customer Area **Change payment methods** role, a payment-method webhook subscription, and an already-created business line and user store. A method must be supported for the currency and integration; some, such as SEPA Direct Debit, may only be available through the Management API. These conditions do not establish a given merchant/store's actual eligibility. See raw lines 29–43.
- In test or live Customer Area, the operator switches to the merchant account, chooses **Payments > Payment methods**, filters and selects a method, applies it to a user's store, supplies prompted details and submits the request. Addition is asynchronous. The `paymentMethod.created` Management webhook follows when a method has been added to the store; the sample `SUCCESS` event is a test example, not evidence of the user's usable acceptance state. The guide says availability typically appears within a day and recommends requesting at least a day before opening, rather than promising activation by then. See raw lines 45–83 and 38–41.
- If **Submit request** immediately shows an error, the page says to correct the information before resubmitting. In the rare case of a post-submission failure without webhook subscription, no automated failure alert arrives; in that case it instructs waiting **24 hours** before retrying. This is a conditional retry instruction, not a general request delay or a guarantee of success. See raw lines 85–89.

### Usability, management and removal · 2026-09-15

- A requested payment method is enabled for the user by default, but only verified account holders can use configured methods. For `receivePayments`, the page requires `verificationStatus: valid`, `enabled: true` and `allowed: true`; it also says a user cannot use a requested method when `allowed` is not true. A legal-entity or account-holder update after verification may disable methods until reverification. Check the account holder through GET `/accountHolders/{id}` or `balancePlatform.accountHolder.updated`; sample account-holder payloads are test examples. See raw lines 91–201.
- The Customer Area list is at merchant-account scope and supports filtering/table columns and a method detail panel. The operator can select methods and **Activate** or **Deactivate** them. Methods marked **Inactive** and unused for **90 days** are automatically deleted; methods linked to a closed store become Inactive and are deleted after 90 days. See raw lines 203–220.
- The page's introduction lists currency updates, but its detailed Customer Area edit steps only change **Country/Region**, including an **ANY** choice without a country restriction. Its requirements text says to contact Support when a nondefault currency is needed. Do not infer an in-page currency edit or universal country/method eligibility from the country selector. See raw lines 21–27, 38–43 and 221–233.

### Detail locators · 2026-09-15

- **Variant default, page scope, role/webhook and store/business-line prerequisites:** raw lines 19–43.
- **Merchant-account request steps, asynchronous addition and test `paymentMethod.created` example:** raw lines 45–83.
- **Immediate error versus conditional 24-hour retry:** raw lines 85–89.
- **Account-holder `receivePayments` states, reverification and GET/webhook status routes:** raw lines 91–201.
- **Merchant-scope listing, activation/deactivation, 90-day deletion and country/region edit:** raw lines 203–233.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[source-adyen-docs-platforms-payment-methods-api]] — separate Management API route with its own request/status rules

## Raw Sources

- [[raw/adyen/docs/platforms/payment-methods/customer-area/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/payment-methods/customer-area/2026-09-15|Adyen Platforms Customer Area payment-method guide — collected 2026-09-15]]
