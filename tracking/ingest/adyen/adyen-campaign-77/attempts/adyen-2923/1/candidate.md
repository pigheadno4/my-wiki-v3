---
title: "Adyen ManagementNotification paymentMethodRequest.removed webhook"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.removed"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.removed/2026-12-27.md"
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.removed/2026-09-15.md"
tags: [adyen, management, webhooks, payment-methods]
---

## Overview

The 2026-12-27 ManagementNotification `latest` reference describes the incoming `POST paymentMethodRequest.removed` webhook. A request to add a payment method has been removed. You must make another request to add the method. The event does not establish removal of an enabled payment method (lines 5–7).

## Key takeaways

The webhook requires `createdAt`, `data`, `environment` (`test` or `live`) and notification `type`. Required fields within `data` are `id`, `merchantId`, `status` and `type`, the payment method variant (2026-12-27, lines 11–26).

`data.status` describes the add request. `success` means the method was added and marks the last webhook for that method. `failure` means the request failed. `capabilityPending` means `receivePayments` is not allowed. No status is specified for removal itself (line 21).

Optional `data.allowed` and `data.verificationStatus` are returned only in webhooks containing your merchant account screening results. Optional `data.enabled` is reliable only in those webhooks (lines 16–17, 24). For `cartebancaire`, the variant description points to `cartesBancaires` in the linked payment method settings response (line 23).

The receiver can accept the webhook with any HTTP `2xx` status. The reference lists `200 Success` and marks `notificationResponse` optional (lines 28–36).

> [!info] Documentation changes
> On 2026-09-15, lines 16–17 and 24 described optional allowance, enablement and verification fields without screening-result restrictions. The 2026-10-31 wiki summary was too broad if read as assurance that `enabled` reliably establishes enablement whenever present. The September description gave its boolean meaning without that guarantee. On 2026-12-27, lines 16–17 and 24 restrict the return of `allowed` and `verificationStatus` and the reliability of `enabled` to webhooks containing your merchant account screening results. Compared with 2026-09-15 lines 21 and 23, 2026-12-27 lines 21 and 23 add the last-webhook rule for `success` and the `cartebancaire` response pointer. The earlier wiki's statement that there was no example value for the nested variant applied to September only. Both captures retain the removal and resubmission instruction, requiredness, listed status values, environments and acceptance rule (2026-09-15 and 2026-12-27, lines 5–7, 11–26 and 28–36). Neither assigns a specific status to removal or demonstrates a runtime change.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured ManagementNotification `latest` reference describes the incoming `POST paymentMethodRequest.removed` notification: a request to add a payment method was removed. The page says another add-payment-method request must be made. This event concerns the request resource; it does not itself say that an enabled payment method was removed or that a payment was reversed.

### Key takeaways · 2026-09-15

- The request body requires `createdAt`, `data`, `environment`, and top-level `type`. Within required `data`, it marks `id` (resource ID), `merchantId`, `status`, and nested `type` (payment-method variant) required. Top-level notification `type` and nested payment-method `type` have different meanings; this page shows no example value for either.
- `data.status` is the status of the request to add a payment method, with listed values `success`, `failure`, and `capabilityPending`. The description says `success` means the payment method was added, `failure` means the request failed, and `capabilityPending` means `receivePayments` is not allowed. This is the general field vocabulary; the page gives no removed-event example status or timing, so it does not identify which value accompanies removal.
- Optional `data.allowed` indicates whether receiving payments is allowed and is set true by Adyen after merchant-account screening. Optional `enabled` reports payment-method enablement, `verificationStatus` can be valid/pending/invalid/rejected, and optional `storeId` scopes a store if present. None of these optional fields is a required consequence of removal in this reference.
- The response section labels `200 Success` and says the request has succeeded. Its optional `notificationResponse` row instructs a receiver to return any `2xx` status to accept the webhook. That is event-receipt acceptance, separate from the add-request status, payment-method enablement, screening allowance, or payment outcomes. No delivery, ordering, retry, deduplication or signature rule is specified here.

### Detail locators · 2026-09-15

- Raw lines 5–7: event meaning and need for another add-method request.
- Raw lines 11–26: body requiredness, identities, status vocabulary and optional capability/enablement fields.
- Raw lines 28–36: receiver response and `2xx` acceptance.

### Related · 2026-09-15

- [[adyen]] — company route.
- [[adyen-webhooks]] — webhook family and receipt distinctions.
- [[adyen-payment-method-variants]] — variant vocabulary, separate from merchant setup eligibility.

## Raw Sources

- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.removed/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.removed/2026-09-15|paymentMethodRequest.removed reference, captured 2026-09-15]]
