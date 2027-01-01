---
title: "Manage payment methods in your account"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/add-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/add-payment-methods/2026-12-27.md"
  - "adyen/docs/payment-methods/add-payment-methods/2026-09-15.md"
tags: [adyen, payment-methods, customer-area, merchant-account, management-webhooks]
---

## Overview

Adyen’s December 27 guide covers payment method requests for merchant accounts and selected stores in the test or live Customer Area, plus Management API currency updates. Submission alone does not establish activation or payment success (lines 21, 40–68, 130–182).

## Key takeaways

The guide requires an online payments integration, a checkout UI and both Customer Area roles, Change payment methods and View payments. It lists a Payment method webhook subscription as a requirement and recommends Management webhooks for asynchronous store additions. Adyen sends paymentMethod.created after store addition (lines 29–32, 64–68).

Store selection requires an account with stores. Methods typically appear within a day. Without a French legal entity, merchants can request Cartes Bancaires without supplying a SIRET. It stays Pending for up to five business days while Adyen obtains a virtual SIRET, then Adyen activates it automatically (lines 33–34, 40–62).

Discover and Diners Club International are always bundled. Deactivated methods remaining Inactive and unused for 90 days are automatically deleted. Contact Support for earlier permanent deletion (lines 104–115).

Currency changes require the Management API—Payment methods read and write role on the API credential. Verify that storeIds contains the intended store ID for a store configuration. PATCH replaces the complete currency list. An empty list accepts all supported currencies. Set enabled to false to stop acceptance through the method. Read back the configuration to verify currencies (lines 130–182).

> [!info] Documentation changes
> On 2026-09-15, the guide listed only Change payment methods, instructed users to apply requests to This merchant account and referred changes to method-specific default currencies to Support (lines 27–31, 36–47). On 2026-12-27, it also requires View payments and offers selected-store requests when the merchant account has stores (lines 29–35, 40–62). December documents supported-currency updates through the Management API with a separate API credential role. For store configurations, verify the intended store in storeIds. PATCH replaces the list, so omitting a currency from a non-empty list ends its acceptance. An empty list accepts all supported currencies (lines 130–182). December adds the virtual SIRET process for Cartes Bancaires applicants without a French legal entity, early permanent deletion through Support and the requirement to activate or deactivate Discover and Diners Club International together (lines 42–44, 111–115). Both captures retain the usual one-day estimate, asynchronous store addition, immediate error correction, the conditional 24-hour retry, automatic deletion after 90 days both Inactive and unused, and ANY for unrestricted country/region settings (2026-09-15 lines 29–30, 49–78, 89–109 and 2026-12-27 lines 32–34, 64–93, 104–128). The revised guidance does not establish when the API capability began or whether Support stopped handling currency requests.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2024-modified, 2026-09-15-captured [[adyen]] Customer Area guide describes requesting, viewing, activating, deactivating and changing country/region settings for **merchant-account payment methods**. It routes through [[adyen-online-payments]]. A request or configured status is separate from Adyen's later store-level creation event and from an actual payment outcome.

### Key takeaways · 2026-09-15

- Before requesting a method, the page calls for an Adyen **online payments integration and checkout UI**, the Customer Area **Change payment methods** role, and a Payment method webhook subscription in its requirements table. Its later webhook section phrases Management webhook subscription as a recommendation for the asynchronous add-to-store process. Preserve that wording difference rather than assuming a completed subscription or that one notification proves payment capability.
- In **test or live Customer Area**, switch to the merchant account, select methods, apply them to **This merchant account**, supply prompted information, review and submit the request. Adyen may contact the merchant about additional requirements before adding the method. Availability can be delayed by external factors; “typically within a day” and requesting at least one day before opening are estimates/recommendation, not a service guarantee. Default currencies depend on method type; a different currency implementation is routed to Support.
- The page says `paymentMethod.created` is sent **after the method has been added to a user's store**. Its Visa example reports `result: SUCCESS`, `merchantId`, `storeId`, method type and `environment: test`. That example is not proof that a particular merchant account, store, channel, country or live checkout has the method enabled, nor proof of authorization/capture/settlement.
- An immediate **Submit request** error calls for correcting information before resubmitting. In the rare post-submission failure described by the page, an unsubscribed merchant gets no automated failure alert, and the page says to wait **24 hours** before retrying. This is a conditional retry instruction, not evidence that a request failed or succeeded.
- Customer Area also lists configured merchant-account methods, supports **Activate/Deactivate**, and lets users edit country/region including **ANY** for no selected regional restriction. A method marked **Inactive** and unused for **90 days** is automatically deleted. Activation or ANY selection changes configuration; it does not establish actual method eligibility, shopper presentation or successful payment.

### Detail locators · 2026-09-15

- [[raw/adyen/docs/payment-methods/add-payment-methods/2026-09-15|Pinned raw]], lines 15–31: purpose, prerequisites, role/webhook wording, availability and currency caveat.
- Same raw, lines 34–47: separate test/live Customer Area request and merchant-account application sequence.
- Same raw, lines 49–71: asynchronous store addition and example `paymentMethod.created` payload.
- Same raw, lines 74–78: immediate versus post-submission error and 24-hour retry boundary.
- Same raw, lines 80–109: viewing configured methods, activate/deactivate, 90-day deletion and country/region edit.

### Related · 2026-09-15

- [[source-adyen-docs-payment-methods]] — catalog/navigation of methods and filters.
- [[adyen-payment-method-variants]] — method type/variant context.

## Raw Sources

- [[raw/adyen/docs/payment-methods/add-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/add-payment-methods/2026-09-15|Manage payment methods in your account]]
