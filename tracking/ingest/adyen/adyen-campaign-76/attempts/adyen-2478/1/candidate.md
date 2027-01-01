---
title: "Adyen Received payment details report"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/reporting/received-payment-details-report"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/reporting/received-payment-details-report/2026-12-27.md"
  - "adyen/docs/reporting/received-payment-details-report/2026-09-15.md"
tags: [adyen, reporting, received-payments, authorisation, transaction-details]
---

## Overview

Adyen’s Received payment details report covers authorised and refused payments, including shopper interaction, risk score and acquirer response. Company and merchant accounts can obtain it manually or automatically in the account’s reporting time zone. Each line below the header is a separate entry, and a report can span multiple merchant accounts (2026-12-27, lines 17–25, 37, 50).

## Key takeaways

Creation Date records payment creation on Adyen’s platform. Amount is the positive authorisation amount. If cancelled before capture, the payment still shows a positive Amount, an Unknown Acquirer Response and an empty Raw Acquirer Response. The normalised response need not be final. These fields cannot establish capture or settlement (2026-12-27, lines 54–57, 69, 91).

Shopper PAN shows the last four card digits for cards and IBAN/BIC for SEPA. The report can also contain shopper contact and address data (lines 61–64, 71, 77–88).

For automated ingestion, check Adyen’s migration overview to determine whether updates are needed. The standard table gives the post-migration default order. Reserved columns 4–10 and 2–3 are marked removed from November 2023. Customer Area column changes can affect automation. Removing Creation Date leaves sorting unguaranteed (lines 27, 45, 93–109, 183–184, 186–208).

> [!warning] Contradiction
> Conflict between the dated Customer Area instructions concerns where to configure this report. On 2026-09-15, users went to Settings > Report columns and selected Configure for the report (lines 199–205). On 2026-12-27, users go to Reports > Reports overview, select the report and then select Column configuration (lines 199–206). Both guides link to the test Customer Area, require one of the same four configuration roles and retain checkbox selection, drag ordering, saving and the Creation Date sorting caveat (2026-09-15, lines 188–207, 2026-12-27, lines 188–208). The captures do not establish when the interface changed or whether the old route disappeared. December adds a migration overview to help automated users decide whether changes are necessary (both dates, line 27). The optional Metadata reference changes from PaymentSetupAndVerificationService to Checkout, with the same key-value description (both dates, line 145). The 2026-10-16 wiki summary overstated what the 2026-09-15 guide called the post-migration default by grouping column names with order. Both captures explicitly describe the included standard columns and designate their order as the default (2026-09-15 and 2026-12-27, line 45). The wiki also flags an unresolved address ambiguity on both dates. Delivery House Number / Name is described as part of the billing address despite its delivery label (both dates, lines 83–85).

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's Received payment details report is a transaction-detail report for authorised and refused payments processed through Adyen. It includes shopper interaction, risk score and acquirer response, and can be obtained manually or automatically. This 2026-09-15 snapshot describes a report, not capture, settlement, payout or financial finality.

### Key takeaways · 2026-09-15

- Each line below the header is a separate entry; the report can contain line items for multiple merchant accounts. It is available for company and merchant accounts and uses the account's reporting time-zone setting. The Creation Date is when the payment was created on Adyen's platform, with a separate Creation Date Time Zone column; it is not a settlement date.
- The standard Amount is the positive **authorisation amount**, including when the payment was cancelled before capture. Currency is a three-character ISO code. Do not use Amount as a captured, settled or paid-out balance.
- The normalized Acquirer Response is **not necessarily the final payment status**; for a payment cancelled before capture it is Unknown, and the raw acquirer response is empty. The report's authorised/refused scope and response fields do not by themselves establish later lifecycle outcomes.
- Standard columns include company/merchant account, PSP and merchant references, payment method, creation date, currency, Amount, risk score, shopper interaction, acquirer response and authorisation code. The schema can contain sensitive shopper/card/bank details: Shopper PAN shows last four card digits for cards but IBAN/BIC for SEPA; other columns include shopper IP, email and billing/delivery data. Check the raw column definitions before handling or exporting these fields.
- Adyen says its report-generation migration may require automated ingestion pipelines to change. Standard-column names/order reflect the post-migration default; additional columns and order are configurable, some reserved columns were removed, and removing Creation Date means sort order is no longer guaranteed. Column configuration in Customer Area requires one of Merchant admin, Merchant report role, Merchant financial or Merchant POS Report role; this role list is for configuration, not proof of any user's access.

### Detail locators · 2026-09-15

- Opening paragraphs before `## Sample report` — purpose, manual/automatic generation routes, account time zone, company/merchant availability and migration warning.
- `## Report structure` > `### Entries` and `#### Standard columns` — row grain; identifiers; Creation Date/time zone; currency and positive authorisation Amount; shopper, risk and acquirer fields.
- `#### Removed standard columns` and `### Additional columns` — removed reserved columns and configurable original/POS amounts, DCC, metadata, risk, token and POS fields. Additional fields are not assumed present in every report.
- `## Configure report columns` — Customer Area roles and steps, automated-system impact, and Creation Date sorting condition.

### Related · 2026-09-15

- Company: [[adyen]]
- Reporting concept: [[adyen-reporting]]
- Account hierarchy: [[adyen-account-structure]]

## Raw Sources

- [[raw/adyen/docs/reporting/received-payment-details-report/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/reporting/received-payment-details-report/2026-09-15|2026-09-15 Received payment details report]]
