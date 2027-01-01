---
title: "Adyen ManagementNotification latest paymentMethodRequest.scheduledForRemoval"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.scheduledForRemoval"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.scheduledForRemoval/2026-12-27.md"
  - "adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.scheduledForRemoval/2026-09-15.md"
tags: [adyen, webhooks, management, payment-methods]
---

## Overview

The 2026-12-27 ManagementNotification latest POST paymentMethodRequest.scheduledForRemoval webhook warns that a request to add a payment method will be removed in 30 days. Provide the missing KYC information to have the method added. The warning concerns future removal of the request, not removal of an enabled method (lines 5–7).

## Key takeaways

The request table marks createdAt, data, environment (test or live) and notification type as required. Within data, id, merchantId, status and type are required. The inner type identifies the payment method variant. For cartebancaire, the reference points to cartesBancaires in the linked Management API response (2026-12-27, lines 11–26).

Adyen returns optional data.allowed and data.verificationStatus only in webhooks containing your merchant account screening results. Rely on optional data.enabled only in those webhooks (lines 16–17, 24).

A data.status of success means the method was added and identifies the last webhook for that method. Failure means the request failed, and capabilityPending means receivePayments is not allowed (line 21).

The receiver can accept delivery with any HTTP 2xx status despite the 200 Success heading. The notificationResponse string is optional. Acknowledgement does not establish that the method was added (lines 21, 28–36).

> [!info] Documentation changes
> On 2026-09-15, lines 16–17 and 24 described optional screening and enablement fields without limiting their presence or reliability to webhooks containing screening results. On 2026-12-27, lines 16–17 and 24 say data.allowed and data.verificationStatus are returned only with your merchant account screening results and data.enabled is reliable only with those results. The September status and variant descriptions (2026-09-15, lines 21 and 23) gained two qualifications on 2026-12-27 (lines 21 and 23). A success webhook is the last for that payment method, and cartebancaire details appear in the linked Management API response’s cartesBancaires object. The 2026-10-31 wiki summary at line 20 incorrectly attributed data.reference to the merchant. Both captures describe it as your optional payment-method reference without assigning you a merchant role (2026-09-15, line 20 and 2026-12-27, line 20). Both retain the same event heading, 30-day warning, KYC direction, field types, required markers, listed values and 2xx acceptance rule (2026-09-15 and 2026-12-27, lines 5–7, 11–26 and 28–36). The additions clarify the documentation without dating a runtime change.

## Related

- [[adyen]] · [[adyen-webhooks]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 API Explorer ManagementNotification `latest` POST paymentMethodRequest.scheduledForRemoval snapshot describes an incoming notification that a request to add a payment method will be removed in 30 days. The page says to provide missing KYC information to make sure the payment method is added. It describes scheduled future removal of the request, not completed removal of an enabled payment method. See [[adyen]], [[adyen-webhooks]], and [[adyen-payment-method-variants]].

### Key takeaways · 2026-09-15

- The required body fields are `createdAt` (webhook creation timestamp), `data` (event details), `environment` (`test` or `live`), and outer `type` (notification type). Within `data`, `id` is the resource ID, `merchantId` the merchant-account ID, `status` the add-method request status, and inner `type` the payment-method variant; all four are marked required. The page supplies no request example or exact outer `type` value beyond the POST heading.
- `data.status` values are `success` (method added), `failure` (request failed), and `capabilityPending` (the `receivePayments` capability is not allowed). Optional `allowed` concerns receiving-payments permission after screening; optional `enabled` concerns whether the payment method is enabled. Optional `verificationStatus` has `valid`, `pending`, `invalid`, and `rejected` values. These fields describe different states; this notification's heading alone proves none of them has reached a final approved or enabled state.
- Optional `reference` is the merchant's payment-method reference; optional `storeId` identifies a store if present. The 30-day statement gives a removal horizon for the add request, but the page supplies no exact removal timestamp, remediation deadline calculation, or later removal event contract.
- The response lists `200 Success`, an optional `notificationResponse` string, and acceptance by any `2xx` HTTP status. That is webhook receipt, separate from adding the method, completing KYC, gaining `receivePayments`, or enabling payments. No delivery, ordering, retry, deduplication, signature, or payment-processing guarantee is stated here.

### Detail locators · 2026-09-15

- Notification purpose, 30-day horizon and KYC direction: raw lines 5–7.
- Body requiredness and nested state/identity fields: raw lines 11–26.
- Receiver response and 2xx acceptance: raw lines 28–36.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-webhooks]]
- [[adyen-payment-method-variants]]

## Raw Sources

- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.scheduledForRemoval/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/ManagementNotification/latest/post/paymentMethodRequest.scheduledForRemoval/2026-09-15|ManagementNotification scheduled-for-removal reference (2026-09-15)]]
