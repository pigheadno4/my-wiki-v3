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

Adyen’s Received payment details report covers authorised and refused payments, including shopper interaction, risk score and acquirer response. The guide describes manual and automatic retrieval for company and merchant accounts using the account’s reporting time zone. Each line below the header is a separate entry, and a report can span multiple merchant accounts (2026-12-27, lines 17–25, 37, 50).

## Key takeaways

Creation Date records payment creation on Adyen’s platform. Amount is the positive authorisation amount. Cancellation before capture leaves Amount positive, Acquirer Response Unknown and Raw Acquirer Response empty. The normalised response need not be final. These fields cannot establish capture or settlement (2026-12-27, lines 54–57, 69, 91).

Shopper PAN shows the last four card digits for cards and IBAN/BIC for SEPA. The report can contain shopper contact and address data (lines 61–64, 71, 77–88).

For automated ingestion, check Adyen’s migration overview to determine whether updates are needed. The standard table gives the post-migration default order. Reserved columns 2–10 are marked removed from November 2023 (lines 27, 45, 93–105, 183–184).

Users with a listed configuration role can select the report under Reports > Reports overview in the linked test Customer Area and open Column configuration. Changes can affect automation. Removing Creation Date leaves sorting unguaranteed (lines 188–208).

> [!warning] Contradiction
> Conflict identified by the wiki between the dated Customer Area instructions. The 2026-09-15 guide directs users to Settings > Report columns and then Configure for the report (lines 199–205). The 2026-12-27 guide directs users to Reports > Reports overview, then to select the report and open Column configuration (lines 199–206). Both link to the test Customer Area, require one of the same four roles for column configuration and retain checkbox selection, drag ordering, saving and the Creation Date sorting caveat (2026-09-15, lines 188–207, and 2026-12-27, lines 188–208). Neither capture establishes production navigation, withdrawal of the September route or whether or when the interface changed in either environment.
>
> Both captures warn that automated ingestion may need updating. December adds a migration overview to help users decide whether action is necessary (2026-09-15 and 2026-12-27, line 27). The optional Metadata reference changes from PaymentSetupAndVerificationService to Checkout while retaining the same key-value description (both dates, lines 107–109, 145). This reference change does not establish a report schema change.
>
> The 2026-10-16 wiki summary overstated the 2026-09-15 guide by describing both standard-column names and order as post-migration defaults. Both guides describe the included standard columns and explicitly identify their order as the default (2026-09-15, line 45, and 2026-12-27, line 45). The wiki also finds an unresolved ambiguity on both dates. Delivery House Number / Name is described as part of the billing address despite its delivery label (2026-09-15 and 2026-12-27, lines 83–85).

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
