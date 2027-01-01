---
title: "Adyen · Raise a not as described dispute"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/raise-disputes/not-as-described"
raw_files:
  - "adyen/docs/issuing/raise-disputes/not-as-described/2026-12-27.md"
tags: [adyen, issuing, docs]
---

## Overview

This Adyen Issuing guide explains how to raise and submit a `notAsDescribed` dispute on a cardholder’s behalf for purchased goods or services that differed from their description. It covers collecting evidence, reviewing the draft with the cardholder, submitting it to the card scheme and reconciling subsequent balance changes. The API examples use the Balance Platform v4 test endpoint (lines 19–27, 93–103, 245–260, 320–370).

## Key takeaways

The cardholder can ask you to raise a dispute after trying to contact the responsible merchant without resolving the issue. Check that the merchant has not already refunded the transaction and consult the separate Raise disputes requirements and limitations before proceeding (lines 21–27).

Find the `transactionId` in the Balance Platform Accounting Report, Customer Area or transfer webhooks. POST `/disputes` with that ID, `type` set to `notAsDescribed` and the required `notAsDescribedInfo` object. Omit `disputedAmount` to dispute the full transaction. A specified amount cannot exceed the transaction amount and requires a three-character ISO currency code and a value in minor units. Keep the optional `description` reference free of personally identifiable information and within 50 characters (lines 31–46, 90–96).

Within `notAsDescribedInfo`, provide `descriptionOfIssue` of up to 2,500 characters, `didAttemptToResolve`, `goodsOrServices` and `disputeDueTo`. The latter accepts `notAsDescribed` or `defectiveMerchandise`. Describe the purchase and mismatch, including applicable negotiations, cancellations and return attempts. If `didAttemptToResolve` is false, report whether local law prohibits an attempt in `resolutionProhibitedByLaw` (lines 54–70, 79–80).

For goods, report `didCardholderReturn`. A completed return requires the return date, merchant receipt date and method. Explain an Other method in `descriptionOfIssue`. If the cardholder did not return the goods, report `attemptedToReturn`. An unsuccessful attempt requires its date, the merchant refusal reason and an account of what happened to the goods (lines 47–49, 52–58, 61–62, 74–78, 81–86). For services, identify who cancelled in `whoCancelled`. If the cardholder cancelled, explain how. If they cancelled the service within 15 days of the current date, report `didMerchantAcceptCancellation`. Provide `dateOfCancellation` when the merchant charged the cardholder for undelivered goods or services that the cardholder cancelled (lines 50, 55–57, 63–64, 88–89, 276).

When more than 120 days have passed since both `dateReceived` and the transaction processing date, `evidenceOfNegotiationsWithMerchant` is required. If true, provide `dateOfFirstNegotiations` and describe the negotiations. The guide references `dateReceived` in this condition without listing it as a separate request field in the creation table (lines 42–91, especially 51, 56 and 67–68).

Save the returned dispute `id` for subsequent requests and tracking. Adyen sends `balancePlatform.dispute.created` with `draft` status (lines 128–136, 167–192). Supporting documents are optional and recommended. Base64-encode JPEG, PDF or TIFF files of up to 2 MB and POST them to `/disputes/{disputeId}/attachments` with an attachment type and a filename of 4–17 characters including the extension. Save `attachmentId` for retrieval or deletion (lines 196–215, 231–242).

GET `/disputes/{id}` and show the details to the cardholder for review. If they request changes, PATCH `/disputes/{id}` with updated information and present the response to them. A full dispute object is unnecessary. A draft can transition to `submitted` or `closed` (lines 245–268, 316–318).

Once the cardholder confirms they want you to submit, PATCH `/disputes/{id}` with `status` set to `submitted`. Submission prevents further edits, attachment uploads or deletions, and closure. A successful response shows `submitted` and Adyen sends `balancePlatform.dispute.updated` with the updated status. Notify the cardholder of submission (lines 320–340, 356–364).

Monitor `balancePlatform.dispute.updated` for status changes. If the dispute changes to `chargeback` or `secondPresentment`, inspect `balancePlatform.transfer.created` webhooks for the matching Acquirer Reference Number (`arn`) and reconcile the cardholder’s balance account (lines 134–136, 366–373).

> [!info] Scope and limitations
> The December 27 guide describes unresolved merchant contact as the starting point but also requires `resolutionProhibitedByLaw` when `didAttemptToResolve` is false. It does not establish that reporting no attempt automatically qualifies a dispute for submission or acceptance (lines 21–27, 59–60, 79–80).

## Related

- [[adyen]] · [[adyen-issuing]]

## Raw Sources

- [[raw/adyen/docs/issuing/raise-disputes/not-as-described/2026-12-27|December 27, 2026 snapshot]]
