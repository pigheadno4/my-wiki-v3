---
title: "Adyen ManagementNotification latest: paymentMethod.created"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/ManagementNotification/latest/post/paymentMethod.created"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethod.created/2026-12-27.md"
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethod.created/2026-09-15.md"
tags: [adyen, webhooks, management, payment-methods]
---

## Overview

The 2026-12-27 ManagementNotification latest reference describes the incoming POST paymentMethod.created webhook when a request to add a payment method completes. Required data.status distinguishes success (method added), failure (request failed) and capabilityPending (receivePayments capability is not allowed). Adyen describes a success webhook as the last webhook for that payment method (lines 5–7, 21).

## Key takeaways

The request table requires createdAt, data, environment (test or live) and the notification type. Within data it requires the resource id, merchantId, status and payment method variant type. For cartebancaire, the variant description points to cartesBancaires in the linked Management paymentMethodSettings response (2026-12-27, lines 11–26).

Optional data.allowed and data.verificationStatus are returned only in webhooks containing your merchant account screening results. Adyen sets allowed to true after screening. Optional data.enabled is reliable only in webhooks containing those results. The test Visa success example omits all three fields, so success alone does not establish permission to receive payments, enablement or verification status (lines 16–17, 24, 28–44).

The receiver can accept the webhook with any HTTP 2xx code. The response table lists 200 Success and an optional notificationResponse string. Acknowledgement concerns delivery, while data.status reports the add-request outcome (lines 21, 45–53).

> [!info] Documentation changes
> On 2026-09-15, lines 16–17 and 24 described optional allowed, enabled and verificationStatus without specifying which webhooks contain or reliably report them. On 2026-12-27, lines 16–17 and 24 limit the return of allowed and verificationStatus and the reliability of enabled to webhooks containing your merchant account screening results. December line 21 adds that a success webhook is the last for that payment method. December line 23 adds the cartebancaire reference to cartesBancaires in the linked Management response. September lines 21 and 23 contained neither qualification. The 2026-10-31 wiki called data.reference merchant-supplied, but both captures describe it only as your optional reference for the payment method (2026-09-15 and 2026-12-27, line 20). Both captures retain the same event, field types, required markers, listed values, test example and 2xx acceptance instructions (lines 5–7, 11–26, 28–53 in each). The additions do not establish when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 snapshot of Adyen's ManagementNotification `latest` `paymentMethod.created` reference describes an incoming webhook after a request to add a payment method has completed. It is a notification contract, not the request to add a method or proof that the method can receive payments. [[adyen]] [[adyen-webhooks]]

### Key takeaways · 2026-09-15

- The required `data.status` reports the add-request outcome: `success` means the method was added; `failure` means the request failed; `capabilityPending` means the `receivePayments` capability is not allowed. Keep this request status separate from optional `data.enabled`, `data.allowed`, and `data.verificationStatus`. The reference says Adyen sets `allowed` to true after merchant-account screening.
- Required identifiers include `data.id` for the payment-method resource and `data.merchantId` for the merchant account. `data.storeId` and merchant-supplied `data.reference` are optional. `data.type` is the payment-method variant; the outer `type` is the notification type.
- The sample is for `environment: test` and `type: paymentMethod.created`, with `data.status: success`. It does not illustrate `allowed`, `enabled`, or `verificationStatus`, so sample success alone does not establish those states.
- The response section says any `2xx` HTTP status code accepts the webhook. That response concerns receipt, not the add-request status or permission to receive payments.

### Detail locators · 2026-09-15

- Request body requiredness, statuses and identifiers: pinned raw lines 9–26. `createdAt` is the webhook creation timestamp; `environment` is `test` or `live`.
- Example payload: pinned raw lines 28–44.
- `200 Success` and optional `notificationResponse` response-body field: pinned raw lines 45–53. The page gives no delivery ordering, retry, deduplication, or signature rule.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-webhooks]]

## Raw Sources

- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethod.created/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethod.created/2026-09-15|Adyen ManagementNotification paymentMethod.created reference (2026-09-15)]]
