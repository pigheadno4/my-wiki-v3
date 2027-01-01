---
title: "Adyen for Platforms: Manage payment methods with API"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/payment-methods/api"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/payment-methods/api/2026-12-27.md"
  - "adyen/docs/platforms/payment-methods/api/2026-09-15.md"
tags: [adyen, platforms, payment-methods, management-api, account-holders]
---

## Overview

The 2026-12-27 Adyen for Platforms guide explains how a platform uses the Management API to add and maintain payment methods for users’ stores. Adyen processes additions asynchronously. Availability requires the account holder’s receivePayments capability to be enabled, allowed and verification-valid (lines 21–29, 62–71, 680–686).

## Key takeaways

The platform needs an online or in-person Adyen integration and a Management API credential with the Management API—Payment methods read and write role. Configure the user’s store and business lines first. If the live Customer Area lacks Request payment methods, use the API (lines 37–45).

POST /merchants/{merchantId}/paymentMethodSettings requires type, storeIds and businessLineId. Send the supported scheme or wallet type, check method-specific requirements and select an eligible business line associated with the store. Save the returned resource ID and check verificationStatus (lines 49–51, 62–69, 77–87, 590–593).

Pending methods cannot be used or toggled. An unresolved allowed=false issue on a pending method triggers automatic activation-request removal after 60 days. Disabled methods are deleted after 90 days, including those automatically disabled on store closure (lines 641–651, 680–694, 1329).

Check pagination and wallet scope when listing methods. For every currency change, identify the intended configuration ID. Only for a store-level configuration, verify that storeIds contains the intended store ID. Read current currencies, PATCH the complete desired supported list and verify it by GET. An empty list accepts all supported currencies (lines 813–835, 1596–1638).

> [!warning] Contradiction
> Conflict identified by the wiki. On 2026-09-15 the POST table called type a payment method variant, although the introduction distinguished Visa from its variants and the request sent visa (lines 19, 50, 56–76). On 2026-12-27 the guide explicitly instructs the platform to send the scheme or wallet type and distinguishes the variants Adyen adds or reports (lines 49–56, 83). The September list instructions named storeIds while examples used storeId (lines 482–495, 528). December specifies singular storeId for the GET filter and retains plural storeIds for POST (lines 84, 821–822).
>
> The wiki summary ingested on 2026-10-16 overstated store scope for individual reads and implied that failure to attain the full set of capability states established the 60-day removal trigger. The 2026-09-15 individual GET used merchant account and payment method IDs, with store filtering described only for the list (lines 478–483, 650). Its removal wording said the capability did not reach any of the listed states within 60 days (line 337). The 2026-12-27 individual GET path is unchanged (lines 813–822, 1140). December ties automatic activation-request removal specifically to an unresolved allowed=false issue on a pending request (lines 641–651). Both versions require enabled=true, allowed=true and verificationStatus=valid on the account holder’s receivePayments capability for availability (September lines 366–376, December lines 680–694).
>
> Both pending examples have a Visa caption but show type mc in the payload (2026-09-15 lines 315–330, 2026-12-27 lines 619–634). Neither establishes Visa-specific behavior. Both POST tables require storeIds despite omissions in some SDK examples, including September’s Java v28.3.1 and December’s earlier Java v28.3.1 to v37.0.0 example. December’s Java v38.0.0 to latest example supplies it (September lines 51, 83–102, December lines 84, 118–145, 386–405).
>
> Both captures require the payment methods read and write role on the platform’s Management API credential (2026-09-15 line 36, 2026-12-27 lines 38, 1598). December adds explicit business-line eligibility checks, a live Customer Area fallback, named removal notifications, pending-request remediation, pagination and wallet visibility rules (December lines 39–45, 85, 648–651, 794–809, 815–835). September already described additional configuration, asynchronous addition, currency updates and automatic deletion of disabled methods after 90 days (lines 50–54, 341–343, 798–808). December retains those principles (lines 62–69, 1319–1329) and explains that a currency update replaces the list. Identify the configuration ID in every case, check storeIds only for a store-level configuration and verify the result by GET (lines 1596–1638). These documentation differences do not establish when production behavior changed.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms guide describes Management API requests to add, list, inspect and update payment-method settings for a user's store under a merchant account. It distinguishes a configured or enabled method from one the user's account holder can actually use. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- A platform first needs an Adyen online or in-person payments integration, a configured user store and business line, and a Management API credential with the Payment methods read and write role. The page calls for a payment-method webhook subscription and limits configuration to methods supported for the currency and integration. External factors can delay availability; the page says methods typically appear within a day and recommends requesting at least a day before opening, not a guaranteed activation time.
- POST `/merchants/{merchantId}/paymentMethodSettings` requests a method for a user's store, using the merchant account ID in the path and method `type`, `storeIds`, and `businessLineId` in the body. Optional countries and currencies can restrict supported coverage. Some methods need additional configuration. After Adyen enables a method, its variants are accepted by default; the Visa variant list is illustrative and is not proof of card-method eligibility on an account.
- Addition is asynchronous. The request response includes a payment-method ID; a `paymentMethod.created` Management webhook follows addition. If the account holder's `receivePayments` capability is not allowed, the user cannot use the method even when the method shows `enabled`. The page requires `receivePayments` to be enabled, allowed and verification-valid for availability, with `balancePlatform.accountHolder.updated` or GET `/accountHolders/{id}` as status routes. If the capability does not reach the stated states within 60 days, the activation request is automatically removed.
- GET list and GET detail routes inspect configured methods at merchant/store scope. PATCH can change countries, currencies or `enabled`. Disabled methods are automatically deleted after 90 days; closing a store automatically disables its linked methods and deletes them after 90 days. Updating a verified user's legal-entity or account-holder information may disable methods pending renewed verification.
- The examples use the test Management endpoint and version-specific server API libraries. They demonstrate request and response shapes, not a live method grant, a completed configuration change, an authorized payment, a split booking or payout. The guide does not assign merchant-of-record or legal-fund ownership.

### Detail locators · 2026-09-15

- Raw `Requirements` (lines 29–40): integration, credential role, webhook, supported-method and store/business-line prerequisites.
- Raw `Request payment methods` (lines 42–288): merchant/store/business-line request fields, countries/currencies, test endpoint and language-specific library examples.
- Raw `Payment method added`, `Payment method pending`, `Webhooks`, and `Troubleshooting` (lines 289–475): `allowed` versus `enabled`, verification status, 60-day request removal, asynchronous webhook and re-verification effect.
- Raw `Get a list of all payment methods` and `Get the details of a specific payment method` (lines 476–795): merchant/store-scoped read routes.
- Raw `Update a payment method` (lines 796–1039): PATCH parameters, 90-day deletion and update example.

### Related · 2026-09-15

- [[adyen-platforms]] — platform and user account context.
- [[source-adyen-docs-platforms-manage-stores]] — store configuration context.
- [[source-adyen-docs-platforms-verification-overview-capabilities]] — capability and verification-status context.
- [[source-adyen-docs-platforms-online-payments]] — separate split-booking and liable-account route.

## Raw Sources

- [[raw/adyen/docs/platforms/payment-methods/api/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/payment-methods/api/2026-09-15|Adyen Manage payment methods with API webpage snapshot (2026-09-15)]]
