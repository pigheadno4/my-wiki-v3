---
title: "Adyen Marketplace payout descriptions"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/payout-descriptions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/payout-descriptions/2026-12-27.md"
  - "adyen/docs/marketplaces/payout-descriptions/2026-09-15.md"
tags: [adyen, marketplaces, platforms, payouts, transfer-descriptions]
---

## Overview

The 2026-12-27 Adyen Marketplaces guide explains how marketplaces submit payout descriptions and beneficiary references through the Transfer API or Customer Area. Clearing network limits and the beneficiary bank determine what reaches the user's statement. Submission does not establish payout or bank receipt (lines 19–27).

## Key takeaways

The originator varies by region. Where the marketplace's legal entity supplies the originator name, the marketplace can choose to change it by providing a Doing Business As name through hosted onboarding or the Legal Entity Management API. If it chooses that change, it must contact Adyen to set the new originator name (lines 29–35).

Managed and custom schedules accept static text or placeholders. For custom schedules, Adyen resolves each field in order from schedule to balance account to balance platform. The marketplace sets schedule values through Customer Area or API. Its Adyen contact configures the other levels. An unconfigured beneficiary reference stays empty. An unconfigured description defaults to EXT BAL SWEEP followed by the sweep execution ID (lines 37–53).

Adyen recommends `$transferReference` for managed reconciliation and `$shortTransferReference` for custom schedules. Manual `/transfers` and `/cashouts` descriptions require static strings (lines 65–89).

Check allowed characters, submission limits and statement visibility separately by field, location, currency and priority. Europe spans lines 99–191, North America 193–215 and Asia Pacific 217–259. Some accepted fields have zero visibility. AUD fast beneficiary-reference limits conflict at 80 versus 140 characters (lines 139–140, 227–228, 256–257).

> [!warning] Contradiction
> Conflict within the 2026-12-27 guide affects interpretation of the default description. Line 53 equates the default with `$transferReference`, but lines 65–67 show the custom reference as a 30-character ID without the EXT BAL SWEEP prefix shown in the default example. The guide does not establish that the placeholder expands to the entire prefixed description. On 2026-09-15, lines 55–58 and 69 showed the reference and a general descriptor default without distinguishing the two fields. On 2026-12-27, lines 45–53 clarify that custom schedule settings take precedence over balance-account settings, which still override platform settings. Only an unconfigured description gets the prefixed default. An unconfigured beneficiary reference stays empty. Adyen now recommends a meaningful description. The 2026-09-15 recommendation for the short reference was broad despite its custom-only restriction (lines 58–67). The 2026-12-27 guide explicitly recommends `$transferReference` for managed schedules and `$shortTransferReference` for custom schedules (lines 65–82). Both captures make changing the marketplace's originator name optional and require contacting Adyen if the marketplace chooses the change (lines 29–35 in both). Both retain the static-string rule for manual requests (2026-09-15 lines 71–76, 2026-12-27 lines 84–89). Bulgaria's regular and wire BGN rows appear on 2026-09-15 at lines 88–95 and are absent from the 2026-12-27 Europe table at lines 99–191. This omission does not establish withdrawal of support. The broad claim of bank visibility still conflicts with zero-visibility rows, and the AUD fast beneficiary-reference maximum remains inconsistent (2026-09-15 lines 67, 135–136, 223–224 and 252–253, 2026-12-27 lines 82, 139–140, 227–228 and 256–257).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Marketplace-path [[adyen]] guide describes how payout descriptors are submitted, passed through clearing, and potentially shown on users' beneficiary-bank statements in the modern [[adyen-platforms]] model. `description` and `referenceForBeneficiary` can be sent through Transfers API or Customer Area, but network rules and the receiving bank determine what is displayed (raw lines 15–27). A submitted descriptor is not evidence of a booked payout or bank receipt.

### Key takeaways · 2026-09-15

- A descriptor may include an originator name, remittance text and bank/clearing identifiers. Depending on region, the originator is Adyen's or the marketplace's legal entity. Where the marketplace's name is used, it can provide a Doing Business As name through hosted onboarding or Legal Entity Management API, then must contact Adyen to set that name as originator (raw lines 29–35). This name does not settle legal seller or fund ownership for an individual transfer.
- Managed and custom scheduled payouts can use static text or dynamic placeholders in `description` or `referenceForBeneficiary`; an Adyen contact can configure them at balance-platform level. The placeholder table covers balance account/account holder IDs, references and descriptions. `$transferReference` represents a 15-character generated reference for managed payouts or a 30-character one for custom schedules; `$shortTransferReference` is only for custom scheduled payouts and is 15 characters (raw lines 37–60). For custom schedules, balance-account descriptor settings override balance-platform settings; an unconfigured descriptor uses the stated default (line 69).
- The page recommends `$shortTransferReference` for reconciliation through Customer Area, confirmation letters, the Balance Platform Payout Report and bank statements (raw lines 62–67). Its broad “provided by all banks” wording is qualified by the page's own route table showing zero statement visibility for some accepted fields; appearance or location on a particular statement cannot be guaranteed from that recommendation (lines 131–138, 149–158, 246–255).
- On-demand Transfers API payouts and Cashout requests require static strings in each request; scheduled placeholders are unsupported. The guide names `/transfers` and `/cashouts` and recommends a unique internal reference in the description for reconciliation (raw lines 71–76). These are separate payout products, with their own request and outcome requirements.
- Allowed characters, submitted maximum and statement-visible length vary by counterparty region, currency and priority. They are distinct columns in the tables: for example, PLN regular descriptions and beneficiary references are accepted yet show zero visible characters; SEPA EUR instant beneficiary reference and SGD wire fields also show zero. Australia AUD fast lists 280 statement characters and an accepted maximum of 140 for description, but its beneficiary-reference row conflicts internally: the maximum-character column says 80 while the visible-character parenthetical says “Adyen accepts a maximum of 140” (raw lines 223–224). Neither beneficiary-reference accepted maximum is settled by this source; check the exact route rather than using the statement-capacity number as a submission limit.

### Detail locators · 2026-09-15

- Descriptor journey and originator/remittance components: raw lines 15–35.
- Scheduled payout placeholders, transfer-reference lengths, reconciliation paths, precedence and default: raw lines 37–69.
- On-demand/Cashout static-string rule: raw lines 71–76.
- Country/currency/priority acceptance and visibility tables: Europe lines 78–187, North America lines 189–211, Asia Pacific lines 213–255.

### Evidence boundary · 2026-09-15

The beneficiary bank decides what appears on its customer's statement; Adyen's accepted request text may be shortened, omitted or displayed elsewhere (raw lines 23–27, 78–255). The “all banks” statement for the short reference conflicts with zero-visibility table rows, so bank-specific display must be checked against actual statement evidence. This page does not verify a live marketplace's descriptor setup, payout execution, bank credit or legal payee. Keep scheduled, on-demand and Cashout configuration distinct from Classic Platforms payouts.

### Related · 2026-09-15

- [[adyen-platforms]] — current marketplace/platform context.
- [[source-adyen-docs-marketplaces-custom-payouts-on-demand-payouts]] — on-demand payout request and status route.
- [[source-adyen-docs-marketplaces-managed-payouts]] — managed payout context.

## Raw Sources

- [[raw/adyen/docs/marketplaces/payout-descriptions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/payout-descriptions/2026-09-15|Pinned Marketplace payout-description guide, captured 2026-09-15]]
