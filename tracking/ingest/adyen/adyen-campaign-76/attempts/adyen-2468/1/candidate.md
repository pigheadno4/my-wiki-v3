---
title: "Adyen Disputed transactions report"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/disputed-transactions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/disputed-transactions/2026-12-27.md"
  - "adyen/docs/reporting/disputed-transactions/2026-09-15.md"
tags: [adyen, reporting, disputes, chargebacks]
---

## Overview

Adyen’s Dispute transaction details report helps merchants review dispute events in their account time zone. Alongside the daily report, merchants can generate the Monthly variant for a selected calendar month in one file. Before generating either report in the Customer Area, they can select CSV (default), XLS_GEN or TSV. The daily filename date reflects when the included disputes were recorded (2026-12-27, lines 19–27).

## Key takeaways

Each line below the header is a separate entry. Psp Reference identifies the original authorisation and Dispute PSP Reference identifies the dispute. Record Date gives the event time as recorded in Adyen’s accounting system. The disputed amount can be lower than the original authorisation amount and the currencies can differ (lines 39–68, 76–81).

If formal chargeback coding is unavailable and CB Reason Code is blank, consult Dispute Reason. The 3D Authentication Response applies to payments processed using 3D Secure with directory response Y. Auto-defense records Adyen’s action, without establishing success. Optional RDR covers Visa only and Status gives the latest chargeback status (lines 69–73, 96–100, 106–122).

Column changes can affect automated consumers. The Customer Area procedure and qualifying merchant roles appear on lines 124–144.

> [!warning] Contradiction
> Conflict in the wiki’s configuration guidance across captures. On 2026-09-15, users went to Settings > Report columns and selected Configure for the report (lines 133–139). On 2026-12-27, users go to Reports > Reports overview, select the report and open Column configuration (lines 137–144). Both guides require one of the same four roles for column configuration and warn about effects on automated systems (2026-09-15, lines 120–129, 2026-12-27, lines 124–133). December explicitly describes daily and selected-calendar-month reporting and pre-generation format choices where September supplied a dated CSV example (2026-09-15, lines 19–29, 2026-12-27, lines 19–33). The earlier wiki summary of the 2026-09-15 capture overstated Record Date as the time of entry into accounting. Both captures define it as the time the event took place as recorded in accounting (2026-09-15, line 50, 2026-12-27, line 54). Dispute Date remains the date the dispute was first entered (2026-09-15, line 76, 2026-12-27, line 80).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Dispute transaction details report lists dispute details that can help a merchant manage disputes. Its filename date is the date the included disputes were recorded, and the report follows the account time-zone setting. This is a 2026-09-15 captured description of report data, not proof of a dispute's current outcome. See [[adyen]] and [[adyen-reporting]].

### Key takeaways · 2026-09-15

- Each line after the header is a separate **entry**. The original payment's **Psp Reference** and the separate **Dispute PSP Reference** identify different objects. **Record Type** denotes a dispute accounting event, with examples from request for information and chargeback to reversal and pre-arbitration outcomes; an entry should not be treated as one complete dispute or a final financial result.
- **Record Date** is when a dispute event was entered into Adyen's accounting system. **Payment Date** is the original authorisation date; **Dispute Date** is when the dispute was first entered; **Dispute End Date** is when the defense period ended. Each date has a separately listed account-time-zone field. The report filename date refers to recorded disputes, not the original payment date.
- **Dispute Currency/Amount** and **Payment Currency/Amount** have different meanings: a dispute may be in a cardholder currency or lower than the original payment, while Payment Amount is the original authorisation amount. Do not equate the amounts or infer a conversion.
- Standard fields include scheme-specific RFI, chargeback and fraud reason codes; the chargeback code can be blank where no formal coding exists, in which case the free-form **Dispute Reason** is the source field to consult. The optional **Status** is the most recent chargeback status. **Auto Defense Dispute Auto Defended** says whether Adyen auto-defended a chargeback, not whether a defense succeeded.
- Generated reports can have extra columns beyond the sample. Customer Area column configuration can affect automated consumers and requires one of the listed merchant roles.

### Detail locators · 2026-09-15

- Account time zone, report purpose and recorded-dispute filename date: pinned raw lines 19–29.
- Entry grain, payment/dispute references, record types, reason codes, amounts and date meanings: pinned raw lines 31–79.
- Other standard fields, including shopper, authentication and auto-defense indicators: pinned raw lines 80–100.
- Optional fields, including liability shift, RDR, second chargeback and latest chargeback status: pinned raw lines 102–118.
- Column configuration and required Customer Area roles: pinned raw lines 120–139.

### Related · 2026-09-15

- [[adyen-reporting]] — Adyen reporting concept route.
- [[payment-reconciliation-reporting]] — cross-provider context; its provider-specific examples do not define this dispute report.

## Raw Sources

- [[raw/adyen/docs/reporting/disputed-transactions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/disputed-transactions/2026-09-15|Adyen Disputed transactions, captured 2026-09-15]]
