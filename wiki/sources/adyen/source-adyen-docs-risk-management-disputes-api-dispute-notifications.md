---
title: "Adyen Dispute Webhooks"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/risk-management/disputes-api/dispute-notifications"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/risk-management/disputes-api/dispute-notifications/2026-12-27.md"
  - "adyen/docs/risk-management/disputes-api/dispute-notifications/2026-09-15.md"
tags: [adyen, disputes, chargebacks, webhooks, risk-management]
---

## Overview

Adyen’s December 27, 2026 guide describes Standard webhook notifications for disputed payments. Merchants can alert staff and manage disputes through the Disputes API or Customer Area. The guide requires an online payments integration and selection of all dispute events. Managing webhooks in Customer Area requires Merchant admin or Merchant technical integrator access (lines 19–46, 85–89).

## Key takeaways

The eventCode identifies the event, pspReference identifies the dispute across events, and originalReference identifies the payment when present. Most messages include additionalData.disputeStatus, except for payments processed in Brazil (lines 23–29, 93–98).

Under Additional Settings > Risk, merchants can enable NotificationRequestItem.additionalData.disputeCategory for most events except NOTIFICATION_OF_FRAUD and NOTIFICATION_OF_CHARGEBACK. A separate setting adds originalReference for CHARGEBACK_REVERSED, SECOND_CHARGEBACK, PREARBITRATION_WON and PREARBITRATION_LOST. Apply and save changes (lines 100–118).

NOTIFICATION_OF_CHARGEBACK starts the defense period. INFORMATION_SUPPLIED records document upload or automatic defense. CHARGEBACK_REVERSED reports returned funds, but issuer review can still lead to a second chargeback and loss. Only Visa allocation allows a final Won at reversal if the issuer accepts the defense in pre-arbitration (lines 58–68).

Self-handled pre-arbitration requires eligibility, a supporting flow, additional configuration and Adyen approval. See lines 69–83 and 460–573 for decisions and arbitration, and lines 120–683 for examples and event-specific qualifications.

> [!info] Documentation changes
> The 2026-09-15 guide described the optional originalReference setting for four events (lines 85–99). The 2026-12-27 guide retains that setting and adds instructions for independently enabling disputeCategory, which groups related reason codes and excludes NOTIFICATION_OF_FRAUD and NOTIFICATION_OF_CHARGEBACK (lines 87–118). This documents an option without establishing its launch date or account enablement. Both guides recommend reviewing chargeback guidelines for the schemes and payment methods used (2026-09-15 lines 42–44, 2026-12-27 lines 44–46). The 2026-10-12 wiki summary overstated the sequence by describing scheme arbitration as a later event. Although both event tables describe escalation after the merchant declines, both detailed sections say that merchants handling pre-arbitration themselves can receive SCHEME_ARBITRATION before deciding or after declining (2026-09-15 lines 74 and 544–546, 2026-12-27 lines 76 and 563–565). Neither capture makes a merchant decline a prerequisite for receiving that webhook.

## Related

- [[adyen]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] documentation snapshot catalogs dispute events delivered through a configured Standard webhook. It describes event codes and possible dispute statuses, reference fields, setup for optional reference data, and example payloads. Merchants can use the events to alert staff and manage disputes through the Disputes API or Customer Area; the page does not itself establish account-specific eligibility, a successful defense, or final funds movement. See [[adyen-risk-management]] for the provider route and [[disputes]] for cross-provider context.

### Key takeaways · 2026-09-15

- `eventCode` identifies the dispute event. `pspReference` identifies the dispute across its events, while `originalReference` identifies the disputed payment. Most messages can include `additionalData.disputeStatus`; Adyen says that status is absent for disputed payments processed in Brazil. Do not require it for every event or geography.
- The merchant must configure a Standard webhook and select dispute events; some event types need additional setup. For `CHARGEBACK_REVERSED`, `SECOND_CHARGEBACK`, `PREARBITRATION_WON`, and `PREARBITRATION_LOST`, the guide gives a Customer Area additional setting to include the payment's `originalReference` alongside the dispute `pspReference`. Do not assume the optional reference is present for those events before that setting is enabled.
- `NOTIFICATION_OF_CHARGEBACK` marks the start of the defense period: the merchant can evaluate and begin a defense then, without waiting for `CHARGEBACK`. `INFORMATION_SUPPLIED` means defense documents were uploaded or Adyen auto-defended; it is not a win signal.
- `CHARGEBACK_REVERSED` means the disputed amount was transferred back after defense, but the status can remain `Pending` while the issuer reviews, and a second chargeback can still cause a loss. The page limits a final `Won` status at that stage to the Visa allocation flow when the issuer accepts the defense in pre-arbitration.
- Self-handled pre-arbitration events depend on eligibility and a supported dispute flow. `PREARBITRATION_OPEN` says accepting or declining such a case requires additional configuration and Adyen approval. The event/status table distinguishes later issuer withdrawal, scheme arbitration, defense-period end, and issuer-response expiry; their possible status values are in the raw.

### Detail locators · 2026-09-15

- **Message identity, status field, Brazil limitation, and requirements:** raw lines 19–44.
- **Event-code meanings and possible statuses:** raw lines 46–81, including notification, reversal, pre-arbitration, arbitration, deadlines, and issuer comments.
- **Standard webhook subscription and original-reference setting:** raw lines 83–99.
- **Per-event example payloads and conditional notes:** raw lines 101–665. These are examples, not universal payload guarantees.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-risk-management]]
- [[adyen-webhooks]]
- [[disputes]]
- [[source-adyen-docs-risk-management-disputes-api-disputes-api-reference]]

## Raw Sources

- [[raw/adyen/docs/risk-management/disputes-api/dispute-notifications/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/risk-management/disputes-api/dispute-notifications/2026-09-15|Adyen Dispute webhooks — collected 2026-09-15]]
