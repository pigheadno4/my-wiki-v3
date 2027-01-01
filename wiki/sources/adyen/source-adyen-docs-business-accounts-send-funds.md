---
title: "Adyen Business Accounts: Send funds to third parties"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/send-funds"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/business-accounts/send-funds/2026-12-27.md"
  - "adyen/docs/business-accounts/send-funds/2026-09-15.md"
tags: [adyen, business-accounts, bank-transfers, third-party-payments]
---

## Overview

The 2026-12-27 guide covers business payments from a user's Adyen business account to a third party's bank account. The user does not own the recipient account or have it linked to their legal entity as a transfer instrument. Adyen debits the user's account, whose number appears on the recipient's statement, and notifies the platform server through outgoing transfer webhooks. Direct debit collection remains under development (lines 19–23).

## Key takeaways

The platform can specify priority in the request or schedule. Check the transfer currency and sending business account region in the priority matrices (lines 27–76). Separately, check the recipient bank location and transfer currency for destination priorities, account formats and the required accountIdentification.type (lines 145–203). For CZK in the Czech Republic, the cutoff table includes wire and regular, but the recipient table lists only regular. Verify route eligibility separately. The wire cutoff alone does not establish recipient support (lines 111–112, 171). Internal covers transfers between Adyen-issued accounts. Higher priorities incur higher fees. Cross-border intermediaries may delay transfers or reduce the amount received (lines 27–41).

Cross-border transfers require the account owner's address. The prose requires wire transfers, while the EUR, GBP and USD table lists crossBorder priority. Do not assume these priority labels are interchangeable (lines 156, 197–203).

Cut-offs, settlement delays and amounts vary by route. The SEPA Wire example uses 16:30 CET against 16:55 CET in the table. The US Regular example conflicts with its introduction on receipt timing and with the general rule on after-cut-off processing. These examples cannot establish beneficiary receipt (lines 78–98, 102–143).

> [!warning] Contradiction
> Conflict persists within both captures. The SEPA Wire example uses 16:30 CET while the table gives 16:55 CET (2026-09-15 lines 90–91, 129 and 2026-12-27 lines 90–91, 127). Both US examples introduce next-day or later receipt but illustrate same-day or next-day receipt and describe after-cut-off processing at day's end despite the general next-day rule (both dates, lines 80, 95–98). Both retain wire wording alongside crossBorder priority (2026-09-15 lines 158, 203–205 and 2026-12-27 lines 156, 201–203). The 2026-09-15 table listed Bulgaria BGN Wire and Regular at 10:45 CET for same-day settlement, with a 1.00 minimum and respective maxima of 999,999,999.99 and 99,999.99 (lines 102–112). The 2026-12-27 heading explicitly mentions amounts and the table proceeds directly from Australia to Canada (lines 102–110). December supplies no replacement BGN limits or evidence that support ended. The remaining table values are unchanged (2026-09-15 lines 106–108, 111–145 and 2026-12-27 lines 106–143). Webhook and transaction links became absolute without changing the tracking guidance (2026-09-15 lines 21, 207–219 and 2026-12-27 lines 21, 205–217).

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2022-modified guide, captured 2026-09-15, describes sending business-related funds from a user's Adyen business account to a third-party bank account, such as a supplier's account. It expressly distinguishes the recipient account from a transfer instrument connected to the user's legal entity: the third party owns that account. The user's business account is debited, the business account number is shown on the recipient's statement, and Adyen describes outgoing bank-transfer webhooks to the platform server. These are documented flow descriptions, not proof of a particular transfer's booking or beneficiary receipt.

### Key takeaways · 2026-09-15

- Transfer priority depends on currency, account region and destination. The captured guide describes Regular, Instant, Fast, Wire, Cross-border and Internal options. Higher priority may incur higher fees; cross-border transfers may face intermediary-bank delays and charges that reduce the beneficiary's received amount. Its introductory priority sentence incorrectly says funds arrive to the user's account, although the surrounding page describes outgoing transfers to third parties (raw lines 19–43).
- The USD/EUR/GBP account-region matrices, cut-off/settlement/amount table, and destination-bank format/description tables are historical reference data, not current availability or receipt guarantees. Cut-off prose says transfers initiated after a cut-off are processed the next day within the specified settlement delay, but the examples and table disagree in places: the SEPA wire example uses 16:30 CET while the table lists 16:55 CET, and the US example alternates next-day framing with same-day receipt. Do not select a cut-off from those conflicting passages as authoritative for a live transfer.
- The request needs `accountIdentification.type`, chosen from destination bank location and transfer currency, with type-specific bank details. The guide says cross-border transfers must be sent as wire transfers and include the bank-account owner's address, while its priority list/table separately label `Cross-border`/`crossBorder`; consult the current transfer API and Adyen for the applicable request priority rather than collapsing these labels. The detailed table distinguishes required IBAN versus optional IBAN and `numberAndBic` cases.
- The page says collection from third-party bank accounts by direct debit was being worked on, so its statement is not evidence that this receiving flow was available in the captured snapshot. The page ends with navigation to webhook and transaction-query guides; their contents are not evidence here.

### Detail locators · 2026-09-15

- Opening — outbound third-party ownership, debit, recipient-statement number, webhook reference, and planned direct debit (raw lines 15–23).
- `Supported currencies, locations, and priorities` — priority descriptions and cross-border intermediary-bank warning (raw lines 25–43); USD/EUR/GBP source-account matrices (lines 45–76).
- `Transfer cut-off times` — general timing explanation, contradictory SEPA/US examples, and country/currency/priority cut-off, delay and amount table (raw lines 78–145).
- `Bank account identification types and supported priorities` — request selector and cross-border address/wire wording (raw lines 147–162).
- `Supported countries, currencies, and priorities` — destination currency, priority, description-character and account-format tables, including cross-border identification variants (raw lines 164–205).
- `Next steps` — navigation to outgoing-transfer webhooks and bank-transaction queries (raw lines 207–219).

### Related · 2026-09-15

- Company: [[adyen]]
- Main concept: [[adyen-business-accounts]]
- Platform context: [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/business-accounts/send-funds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/send-funds/2026-09-15|2026-09-15 Business Accounts send-funds guide]]
