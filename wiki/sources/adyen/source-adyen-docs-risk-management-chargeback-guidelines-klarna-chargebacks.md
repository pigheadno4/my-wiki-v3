---
title: "Klarna chargebacks | Adyen Docs"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/risk-management/chargeback-guidelines/klarna-chargebacks"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/risk-management/chargeback-guidelines/klarna-chargebacks/2026-12-27.md"
  - "adyen/docs/risk-management/chargeback-guidelines/klarna-chargebacks/2026-09-15.md"
tags: [adyen, klarna, disputes, chargebacks, risk-management]
---

## Overview

Adyen’s December 27, 2026 guide covers Klarna disputes through the Disputes API or Customer Area. For physical goods, Klarna pays upfront and assumes shopper non-payment risk only if the merchant meets its fulfillment rules. Scheme violations can lead to chargebacks (lines 19, 39–42).

## Key takeaways

The November flow starts with a Request for Information (RFI). Disputes opened around November 2026 or earlier can still start with the deprecated Dispute Notification. Look for notification in the webhook reason code or NOTIFICATION in the Customer Area description (lines 37, 50–62).

Merchants must upload requested information within 96 hours for high_risk_order, 7 days for unauthorized_purchase or 21 days otherwise. A late response can lead to a deduction from the next payable batch (lines 79–87). To defend, submit all evidence once using the applicable template through the Disputes API or Customer Area. Only PDFs up to 7 MB each are allowed. Documents cannot be amended (lines 27, 111–125).

INFORMATION_SUPPLIED confirms forwarding. Klarna decides the case. Under the November flow, acceptance ends journal activity. Rejection leads to a final, indefensible chargeback and account debit (lines 129–139). For March 2027, the guide announces an immediate debit at RFI receipt, including the dispute fee. Winning restores only the disputed amount. Losing or missing the deadline leaves the debit in place (lines 29–33).

> [!warning] Contradiction
> Conflict between the earlier wiki’s categorical November cutoff and the transition described on 2026-12-27. The 2026-09-15 wiki summary treated direct entry into RFI from November 1 as applying to every dispute. The 2026-09-15 guide announced removal of Dispute Notification but did not establish how pending cases would migrate (lines 21–31, 42–46). The 2026-12-27 guide first explicitly labels that stage deprecated from November 1 and says Adyen supports both routes during transition. Disputes opened around November or earlier still start with notification (lines 21–25, 37, 48–56).
>
> The earlier wiki also described RFI as a mandatory stage after a complaint. Both captures make escalation in the notification flow conditional on failure to resolve the complaint in time. Uploading information is mandatory once Klarna requests it (2026-09-15 lines 44–46, 69 and 2026-12-27 lines 54–56, 79). The physical-goods condition qualifies Klarna’s payment guarantee in both captures. It does not establish eligibility for the dispute channels (2026-09-15 lines 19, 33–36 and 2026-12-27 lines 19, 39–42).
>
> The 2026-09-15 guide announced a 21-day standard RFI window and a 7 MB PDF limit while its detailed instructions still gave 14 days and required PDF conversion (lines 25–27, 71–77, 115–117). The 2026-12-27 instructions now give 21 days and 7 MB per PDF. Both retain 96 hours for high_risk_order, 7 days for unauthorized_purchase and one immutable defense submission (lines 25–27, 81–87, 111–125 and 2026-09-15 lines 73–75, 102).
>
> The 2026-09-15 guide mentioned March 2027 without giving the financial changes (line 21). The 2026-12-27 guide announces immediate debit of the disputed amount and fee at RFI receipt, reversal of the amount alone on a win and no second debit on loss or timeout (lines 29–33). Its November decision and debit sequence remains separate (lines 37, 129–139 and 2026-09-15 lines 121–131).
>
> The 2026-12-27 guide newly states that Adyen does not expose Klarna pre-arbitration or arbitration (line 37). It marks notification_pandemic_impact deprecated and omits pandemic_impact and its defense template from the RFI lists (lines 73, 99–107, 115–121 versus 2026-09-15 lines 63, 96, 111). It also drops the earlier stop-request email notice and points to Klarna’s v4 documentation instead of v3 (2026-09-15 lines 137–145 and 2026-12-27 lines 141–159). These omissions do not establish that emails resumed or that Klarna rejects the omitted code.

## Related

- [[adyen]] · [[adyen-risk-management]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide describes the Klarna dispute route for merchants using Klarna for physical-goods business models: shopper complaint, Dispute Notification in the pre-November 2026 flow, mandatory Request for Information (RFI), defense submission, Klarna review, and possible first chargeback. Klarna's upfront-payment and non-payment-risk protection is conditional on meeting its order-fulfillment rules; failure to follow Klarna scheme rules can lead to a chargeback. This is a 2026-09-15 documentation snapshot, not proof of a merchant's current Klarna eligibility, a live dispute, or current scheme terms.

### Key takeaways · 2026-09-15

- The captured guide announces a phased Klarna dispute-system change: from **1 November 2026**, Dispute Notification is removed and disputes go directly to RFI; the standard RFI response window rises from **14 to 21 days for most reason codes**, while `unauthorized_purchase` remains **7 days** and `high_risk_order` **96 hours**. It also announces PDF-only evidence files, at most **7 MB per file**. Further changes are described as coming in March 2027. The later sections still describe the earlier Dispute Notification and 14-day standard RFI flow, so these dated instructions must be selected by the applicable phase rather than combined.
- In the earlier flow, a Dispute Notification gives the merchant **21 days** to contact the shopper and resolve the complaint, or **7 days** for returns; unauthorized-purchase and high-risk-order complaints can move to RFI much sooner. At RFI, Klarna requires the requested information. The guide's earlier standard RFI deadline is **14 days**, with the same 7-day and 96-hour exceptions. An unanswered RFI can cause a chargeback deducted from the next payable batch.
- A merchant defending an RFI has **one attempt** to submit all necessary evidence. The guide routes the merchant to reason-specific templates, PDF conversion, and submission through the Disputes API or Customer Area; submitted documents cannot later be changed.
- At Information Supplied, Adyen forwards the documents and sends an `INFORMATION_SUPPLIED` webhook. Klarna decides the case: if it accepts the defense, the guide says no further journals are booked and that is final; if it rejects it, the first Chargeback journal and webhook follow, the merchant account is debited, and that chargeback cannot be defended. The page also says stop-request emails were discontinued from 1 May 2023 and routes `high_risk_order` cases through RFI instead.

### Detail locators · 2026-09-15

- Introductory paragraphs and `Key changes from November 2026` — conditional guarantee, phased timing, removed notification, revised RFI windows and PDF/7 MB evidence rule.
- `## Dispute Notification` — earlier-phase shopper contact windows, expedited reasons, webhook and Customer Area labels, and reason codes.
- `## Request for Information`, `### Request for Information reason codes`, and `### Respond to an RFI` — mandatory information, earlier-phase deadlines, one-shot defense, templates and PDF submission.
- `## Information Supplied` and `## 1st Chargeback` — Adyen forwarding, Klarna decision, journals, webhooks, account debit and finality.
- `## Managing chargebacks` — API and Customer Area routes and discontinued stop-request email notice.

### Related · 2026-09-15

- Company: [[adyen]]
- Provider concept: [[adyen-risk-management]]
- Generic background: [[disputes]]

## Raw Sources

- [[raw/adyen/docs/risk-management/chargeback-guidelines/klarna-chargebacks/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/risk-management/chargeback-guidelines/klarna-chargebacks/2026-09-15|2026-09-15 snapshot — Klarna chargebacks and phased dispute changes]]
