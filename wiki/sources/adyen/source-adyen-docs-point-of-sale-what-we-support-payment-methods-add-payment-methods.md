---
title: "Adyen Add POS Payment Methods"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/point-of-sale/what-we-support/payment-methods/add-payment-methods"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/point-of-sale/what-we-support/payment-methods/add-payment-methods/2026-12-27.md"
  - "adyen/docs/point-of-sale/what-we-support/payment-methods/add-payment-methods/2026-09-15.md"
tags: [adyen, point-of-sale, payment-methods, merchant-account, stores, customer-area, management-webhooks]
---

## Overview

Adyen’s 2026-12-27 POS guide describes how a Customer Area user requests additional payment methods for a merchant account or selected stores in test or live. Terminals support major global credit and debit cards out of the box (lines 19–21, 39–51).

## Key takeaways

The user needs an Adyen POS integration and both Change payment methods and View payments roles. Requirements list the Payment method webhook subscription. Availability typically takes up to a day but can take longer. Adyen recommends requesting at least a day before opening. Only supported currencies can be configured (lines 29–34).

Switch to the merchant account, open Payments > Payment methods > Request payment methods, filter by location and type, select methods and choose Add. Choose the whole account or one or more selected stores. Store appears only for accounts with stores. Supply prompted details, review and submit (lines 39–57).

Store addition is asynchronous. Adyen sends paymentMethod.created after addition. The Visa success payload is a test example (lines 61–82). Correct immediate errors before resubmitting. If a request fails after submission and you lack a webhook subscription, wait 24 hours before retrying (lines 86–88).

Activation occurs automatically or through Adyen Support, depending on the method. The terminal receives and applies the configuration afterward (lines 92–94).

> [!warning] Contradiction
> Conflict in the wiki’s description of the requester. The earlier store-management summary made the merchant account the actor. The user requests payment methods for the account in the 2026-09-15 guide (lines 36–46) and for the whole account or selected stores in the 2026-12-27 guide (lines 39–57). September already described asynchronous store addition (lines 50–52), but did not document the store selector. December makes it conditional on the account having stores (lines 48–51). The 2026-10-13 wiki summary also described the 24-hour retry condition as having no webhook failure alert (line 19). Both captures specify a failed post-submission request without a webhook subscription, so silence alone does not establish that condition (2026-09-15 lines 75–77, 2026-12-27 lines 86–88).
>
> September listed Change payment methods and directed users to Support to change method-specific default currencies (lines 27–31). December also requires View payments and directs users to currency settings, limiting configuration to supported currencies (lines 29–34). The POS prerequisite, webhook subscription instruction, timing advice and store addition event remain (2026-09-15 lines 27–30, 50–52, 2026-12-27 lines 29–33, 61–63). September described the next maintenance call or a manual configuration update after addition (line 81). December explicitly places automatic or Support-assisted activation before the terminal applies the change (lines 92–94). It does not establish that either earlier update option was withdrawn.

## Related

- [[adyen]] · [[adyen-pos-store-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide describes how an in-person payments merchant requests additional payment methods in test or live Customer Area and observes their asynchronous addition to a store. It covers Customer Area role, request submission, a Management `paymentMethod.created` webhook, post-submission failure handling, and when terminal configuration picks up an added method. It is a 2026-09-15 webpage snapshot, not a merchant-specific approval, live availability catalog, or proof that a terminal has already updated.

### Key takeaways · 2026-09-15

- The guide says major global credit and debit cards are supported out of the box. Additional methods must be requested for the merchant account through **Payments > Payment methods > Request payment methods** in test or live Customer Area, filtering by location and type, providing any prompted information, reviewing and submitting. The requirement is a POS integration and the **Change payment methods** Customer Area role. The guide does not enumerate scheme, region, account-contract or terminal-model eligibility for each method; the filtered list and any prompted information are context-specific.
- Adding a method to a store is asynchronous. The requirements table says to subscribe to the **Payment method webhook**, and the Webhooks section recommends Management webhooks so `paymentMethod.created` can report that the method was added. The Visa JSON is explicitly an example with `environment: test`, a store ID and `result: SUCCESS`; it is not a result for the reader's request. An immediate submission error calls for correcting the entered information before resubmitting. In the guide's rare case where a request fails after submission and the merchant has no webhook failure alert, it says to wait **24 hours** before trying again; this is a condition-specific retry instruction, not permission to submit duplicates while a request is pending.
- External factors can delay availability. The guide says methods typically appear within a day and recommends requesting at least a day before opening; neither is a service guarantee. Payment-method currency defaults vary by method type, and the guide directs a merchant with different currency needs to Support.
- Once added, a terminal uses the method after its next configuration maintenance call, or after a manual configuration update for immediate use. Store addition and terminal readiness are separate transitions. This page does not itself describe terminal assignment or boarding, and no success should be inferred for an unboarded or offline terminal.

### Detail locators · 2026-09-15

- `## Requirements` — POS integration, Customer Area role, payment-method webhook subscription, timing/currency qualifications.
- `## Request payment methods` — test/live Customer Area route, merchant-account switch, location/type filters, prompted details, review and submit.
- `## Webhooks` — asynchronous store addition and `paymentMethod.created` example including test environment, merchant ID, store ID and result.
- `## Troubleshooting` — immediate validation error versus rare post-submission failure and its no-webhook 24-hour wait.
- `## When changes take effect` — terminal maintenance call versus manual configuration update.

### Related · 2026-09-15

- Company: [[adyen]]
- Store and terminal administration context: [[adyen-pos-store-management]]
- Variant identifiers and method-specific adding table: [[adyen-payment-method-variants]]

## Raw Sources

- [[raw/adyen/docs/point-of-sale/what-we-support/payment-methods/add-payment-methods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/point-of-sale/what-we-support/payment-methods/add-payment-methods/2026-09-15|2026-09-15 Adyen Add payment methods snapshot]]
