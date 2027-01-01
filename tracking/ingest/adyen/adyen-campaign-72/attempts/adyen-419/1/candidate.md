---
title: "Adyen Issuing: manage a raised dispute"
type: source
date_ingested: 2026-10-20
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/raise-disputes/manage-disputes"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/raise-disputes/manage-disputes/2026-12-27.md"
  - "adyen/docs/issuing/raise-disputes/manage-disputes/2026-09-15.md"
tags: [adyen, issuing, disputes, lifecycle, api]
---

## Overview

The 2026-12-27 Adyen Issuing guide covers editing, submitting or closing a draft raised dispute through the Raise disputes API. It refers platforms to the parent guide for prerequisites and limitations, links to attachment instructions and identifies the Customer Area as a way to submit and track disputes without code changes (lines 21–27).

## Key takeaways

Use PATCH /disputes/{id} with the dispute ID and changed fields. A complete object is unnecessary (lines 31–33). The cancelledInfo table distinguishes returns, attempted returns and service cancellations, including guaranteed reservations (lines 35–80). For notAsDescribedInfo, evidenceOfNegotiationsWithMerchant is required when more than 120 days have passed since both receipt and transaction processing. If true, supply the first negotiation date (lines 107–129).

Duplicate charges must match in amount. The table labels duplicateTransactionId a boolean but describes a transaction ID (lines 86–89). Fraud reportOnly defaults to false. True requests reporting without further chargeback or fee-reversal action (line 100). Wrong-location and late-delivery conditions govern non-delivery fields (lines 157–163).

PATCH status to submitted or, if abandoning a draft, closed. Closure prevents editing, submission and reopening. On success, the response and balancePlatform.dispute.updated webhook show the changed status. Notify the cardholder in either case. The TEST close request and webhook show different dispute IDs (lines 171–257, especially 224 and 241).

> [!info] Documentation changes
> On 2026-09-15, the edit tables covered duplicate, fraud and notDelivered (lines 31–67). On 2026-12-27, the guide adds cancelled and notAsDescribed tables with conditional evidence requirements, adds a status row to duplicate and explicitly routes no-code submission and tracking to the Customer Area (lines 23, 35–90, 103–151, 264). The duplicate status row makes an existing draft transition explicit. Both captures retain partial PATCH, draft-only submission or irreversible closure, updated webhooks and cardholder notification (2026-09-15 lines 19–29, 69–155 and 2026-12-27 lines 21–33, 171–257). Both retain the ambiguous duplicate ID type and mismatched close example IDs (2026-09-15 lines 36, 122, 139 and 2026-12-27 lines 87, 224, 241). The added documentation does not establish a launch date or expanded account eligibility.

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Issuing guide covers managing a **draft** raised dispute through the Balance Platform Transfers API: edit its information, add supporting attachments through a linked procedure, or change its status to **submitted** or **closed**. It defers general requirements and limitations to the parent Raise disputes guide. A returned status and updated webhook show a lifecycle change; this page does not establish a chargeback win or returned funds.

### Key takeaways · 2026-09-15

- For a draft, `PATCH /disputes/{id}` with changed fields; the whole dispute object need not be sent. The page groups patchable information under `duplicateInfo`, `fraudInfo` and `notDeliveredInfo`. It describes fraud `reportOnly=true` as a report with no further chargeback or fee-reversal action, default false. Conditional non-delivery fields include `agreedDeliveryLocation` when the delivery location was wrong and `didCardholderReturn` when delivery was late. Use the field tables for the remaining type-specific details.
- Set `status=submitted` by PATCH to submit a draft. A successful response includes the updated dispute object, and Adyen sends `balancePlatform.dispute.updated` with the submitted status. The example uses a TEST endpoint; submission does not itself show the card scheme's final decision.
- Only a draft can be closed when the platform no longer intends to submit it. Set `status=closed` by PATCH; after closure, it cannot be edited, submitted or reopened. A successful response and `balancePlatform.dispute.updated` show closed status, and the guide instructs the platform to notify the cardholder.
- The duplicate-info PATCH table calls `duplicateTransactionId` a boolean even while describing it as a transaction ID; the sibling duplicate-creation field table calls it a string. The close example sends one dispute ID in the PATCH path but shows a different ID in its webhook. Treat these samples as illustrations, not proof of a valid field type or correlated record.

### Detail locators · 2026-09-15

- `## Requirements`, `## Edit dispute information`: parent prerequisite link, draft-only scope, partial PATCH and type-specific field tables.
- `### Tab: duplicate`, `### Tab: fraud`, `### Tab: notDelivered`: type fields and conditional values; note the duplicate-ID type inconsistency.
- `## Submit a dispute`: `status=submitted` PATCH, TEST example and updated webhook.
- `## Close a dispute`: draft-only close, no reopening, PATCH and mismatched example IDs.

### Related · 2026-09-15

- [[adyen-issuing]] — main Issuing concept.
- [[adyen]] — provider context.
- [[source-adyen-docs-issuing-raise-disputes-duplicate]] — duplicate-creation field table for the transaction-ID type conflict.

### Related raw API references · 2026-09-15

- [[raw/adyen/docs/issuing/raise-disputes/2026-09-15|Raise disputes]] — parent guide for general requirements and lifecycle; navigation only for this entry.

## Raw Sources

- [[raw/adyen/docs/issuing/raise-disputes/manage-disputes/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/raise-disputes/manage-disputes/2026-09-15|Manage disputes guide (fetched 2026-09-15)]]
