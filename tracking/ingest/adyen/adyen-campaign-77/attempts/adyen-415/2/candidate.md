---
title: "Adyen · Raise a dispute for cancelled goods or services"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/raise-disputes/cancelled"
raw_files:
  - "adyen/docs/issuing/raise-disputes/cancelled/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

Adyen’s December 27, 2026 Issuing guide explains how to raise a dispute on a cardholder’s behalf for goods or services cancelled by the cardholder or merchant. It covers creating an API draft, collecting supporting evidence, obtaining the cardholder’s confirmation, submitting the dispute to the card scheme and reconciling subsequent balance changes.

## Key takeaways

The cardholder can ask you to raise the dispute after trying to contact the merchant without resolving the issue. Check that the merchant has not already refunded the transaction and consult the separate Raise disputes requirements before proceeding (lines 19–27).

Find the transaction ID in the Balance Platform Accounting Report, Customer Area or transfer webhooks. POST /disputes with transactionId, type set to cancelled and cancelledInfo containing goodsOrServices and descriptionOfIssue. The issue description must cover the purchase, reason for cancellation and applicable cancellation or return attempts, with a 2,500-character limit. The separate optional description is a reference limited to 50 characters and must exclude personally identifiable information. Omitting disputedAmount disputes the entire transaction. If supplied, it requires a three-character ISO currency code and a value in minor units no greater than the transaction amount (lines 31–46, 58–69, 87–88). The request example uses the Balance Platform test endpoint under /btl/api/v4 (lines 90–115).

For goods, indicate whether the cardholder received them and, if received, whether they returned them. A completed return requires the return method, return date and date the merchant received the goods. If didCardholderReturn is false, specify attemptedToReturn. An unsuccessful return attempt requires the attempt date, merchantRefuseAdvise and an account of the attempt and what happened to the goods. If the cardholder cancelled before shipment, include the cancellation date and explain the attempt (lines 47–48, 53–67, 71–79).

For services, specify serviceType. A timeshare requires timeshareDate. Both other services and guaranteed reservations require dateOfService. Guaranteed reservations additionally require certificationGuaranteedReservation, with dateOfCancellation required for GR or RC. Supply whoCancelled for guaranteed reservations, goods the cardholder did not receive or purchases the cardholder cancelled before shipment (lines 49–56, 80–86).

Save the returned dispute id for subsequent requests and tracking. Adyen sends balancePlatform.dispute.created with draft status (lines 118–126, 150–155). Supporting documents are optional and recommended. Tell cardholders that JPEG, PDF and TIFF are supported. Base64-encode each file and POST it to /disputes/{disputeId}/attachments with attachmentType, fileName and content. The maximum file size is 2 MB and filenames must contain 4–17 characters including the extension. Retain attachmentId for retrieval or deletion (lines 179–198, 214–218).

GET /disputes/{id} and present the details for cardholder review. If the cardholder requests edits, PATCH the draft without resending the complete dispute and show the updated response. A draft can move to submitted or closed (lines 228–251, 296–298). After the cardholder confirms submission, PATCH /disputes/{id} with status set to submitted. Submission prevents further edits, attachment uploads or deletions and closure. A successful response and the balancePlatform.dispute.updated webhook show submitted. Notify the cardholder (lines 300–320, 344).

Monitor balancePlatform.dispute.updated for status changes. On chargeback or secondPresentment, inspect balancePlatform.transfer.created webhooks for the matching Acquirer Reference Number (arn) and reconcile the cardholder’s balance account (lines 346–353).

> [!info] Scope and limitations
> The December 27 guide distinguishes submission for card-scheme review from a successful chargeback. A submitted response confirms submission only. When the dispute changes to chargeback or secondPresentment, use the matching arn in balancePlatform.transfer.created webhooks to reconcile the cardholder’s balance account (lines 302–320, 346–350).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/raise-disputes/cancelled/2026-12-27|December 27, 2026 snapshot]]
