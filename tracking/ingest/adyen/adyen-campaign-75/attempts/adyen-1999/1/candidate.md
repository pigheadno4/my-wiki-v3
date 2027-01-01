---
title: "Adyen for Platforms payout descriptions"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/payout-descriptions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/payout-descriptions/2026-12-27.md"
  - "adyen/docs/platforms/payout-descriptions/2026-09-15.md"
tags: [adyen, platforms, payouts, transfer-descriptions, reconciliation]
---

## Overview

Adyen for Platforms lets platforms customize payout remittance information through the Transfer API or Customer Area. Clearing networks limit what reaches the beneficiary’s bank, which decides what to display. Descriptor submission alone establishes neither payout completion nor receipt (2026-12-27, lines 19–27).

## Key takeaways

The originator name depends on region. Where the platform’s legal name is used, the platform can provide a Doing Business As name through hosted onboarding or the Legal Entity Management API and must ask its Adyen contact to set it as originator (line 33).

Managed and custom schedules support static text or placeholders. For custom schedules, Adyen resolves each field first from the schedule the platform creates or updates through Customer Area or API, then from balance-account and finally platform-wide settings configured by its Adyen contact. An unset reference stays empty. An unset description defaults to EXT BAL SWEEP followed by the sweep execution ID (lines 39–53).

For reconciliation, Adyen recommends `$transferReference` for managed schedules and `$shortTransferReference` for custom schedules only (lines 65–82). Manual Transfer API descriptions must be static. The platform can populate fields directly in `/transfers` and `/cashouts` requests (lines 84–89).

Check allowed characters, input maxima and statement visibility separately by location, currency, priority and field. Both fields have zero visibility for regular PLN and wire SGD (lines 91–97, 139–140, 256–257).

> [!warning] Contradiction
> Conflict identified by the wiki within both captures. The 2026-09-15 guide at lines 62–67 and the 2026-12-27 guide at lines 72–82 describe bank remittance information as provided by all banks, yet regular PLN and wire SGD show zero visible characters for both fields in September lines 135–136 and 252–253 and December lines 139–140 and 256–257. Both Australian AUD fast tables list an 80-character `referenceForBeneficiary` maximum alongside a note saying Adyen accepts 140 and a visibility figure of 280 (September lines 223–224, December lines 227–228). The accepted reference limit is ambiguous there.
>
> The 2026-10-18 wiki summary at line 21 overstated the 2026-09-15 guide by saying manual Transfers API requests require both fields. September lines 73–76 and December lines 86–89 require static descriptions for manual API transfers, prohibit placeholders and say the platform can populate both parameters. Neither establishes that both are mandatory.
>
> On 2026-09-15, lines 39–45 and 69 allowed schedule placeholders, gave custom balance-account settings precedence over platform settings and showed a generic default. On 2026-12-27, lines 39–53 explicitly put the custom schedule first, retain account over platform and distinguish an empty beneficiary reference from a default description of EXT BAL SWEEP plus the sweep execution ID. December line 53 equates the default with `$transferReference`, while lines 65–67 show only the 30-character custom reference without the prefix. The wiki cannot establish that the placeholder expands to the full prefixed description.
>
> September lines 55–67 recommended the short reference generally despite restricting it to custom schedules. December lines 65–82 recommend `$transferReference` for managed schedules and `$shortTransferReference` for custom schedules. The reference lengths and custom-only restriction remain unchanged. September lines 84–97 listed Bulgarian BGN regular and wire limits. December lines 97–108 start Europe with the Czech Republic and omit Bulgaria. The omission does not establish withdrawal of BGN payout support.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms page explains how a payout's originator name, `description`, `referenceForBeneficiary` and banking identifiers can reach a beneficiary's bank statement. Adyen transmits submitted descriptor data through the clearing network, but the beneficiary bank decides what to display. The page covers managed/custom scheduled payouts and static descriptions for on-demand Transfers API or Cashout requests. Descriptor submission or display is not evidence that a payout was booked or received. [[adyen]] [[adyen-platforms]]

### Key takeaways · 2026-09-15

- **Originator and remittance identity:** the originator name can be Adyen's legal-entity name or the platform's legal-entity name, depending on region. If the platform's name is used, a Doing Business As name may be supplied through hosted onboarding or the Legal Entity Management API, then the Adyen contact must set it as originator name. This is a display-name route, not proof of legal seller, bank-account owner or successful transfer.
- **Transmission is not display:** `description` and `referenceForBeneficiary` are supplied through Transfers API or Customer Area, passed through clearing according to network capabilities and limits, then shown to the extent the beneficiary bank chooses. The country/currency/priority tables distinguish characters Adyen accepts from characters visible on statements; some combinations show zero visibility even when the request accepts the field.
- **Scheduled descriptors:** managed and custom payout schedules can use static text or placeholders in `description` or `referenceForBeneficiary`; an Adyen contact can also configure them at balance-platform level. Placeholders include balance account/account-holder IDs, references and descriptions, plus transfer references. `$shortTransferReference` applies only to custom scheduled payouts. For custom scheduled payouts, balance-account-level descriptor settings override balance-platform-level settings; without a configured descriptor, the guide shows a default descriptor at raw line 69. The page recommends the short reference for reconciliation and lists Customer Area, confirmation-letter, report and bank-statement routes, but bank display still varies by route.
- **On-demand and Cashout:** manual Transfers API requests require static `description` and `referenceForBeneficiary` strings; scheduled placeholders are unsupported. The page names `/transfers` and `/cashouts` request routes and recommends unique internal references in the description for reconciliation. It does not establish equivalent product eligibility, approval or bank-receipt behavior for those endpoints.
- **Limits and evidence boundary:** accepted character sets, maximum lengths and statement-visible lengths depend on counterparty location, currency and priority. For example, the table gives SEPA EUR instant `referenceForBeneficiary` zero visible characters, PLN regular both fields zero, and SGD wire both fields zero; it also shows Australia fast statement capacity greater than Adyen's accepted maximum. The broad statement that `$shortTransferReference` is provided by all banks should not be read as a guarantee of visible statement text for every listed rail. This snapshot gives no account-specific bank statement or live transfer outcome.

### Detail locators · 2026-09-15

- Raw lines 15–35: payout descriptor purpose, submission/clearing/bank display and originator/remittance components.
- Raw lines 37–69: scheduled placeholders, managed versus custom transfer-reference lengths, short-reference reconciliation and custom balance-account precedence/default.
- Raw lines 71–76: on-demand Transfers API and Cashout static-string rule, `/transfers` and `/cashouts` routes.
- Raw lines 78–187: Europe/SEPA and UK acceptance versus statement-visibility tables.
- Raw lines 189–255: North America and Asia Pacific acceptance versus visibility, including zero-visible and over-capacity examples.

### Related · 2026-09-15

- [[source-adyen-docs-platforms-managed-payouts]] — managed payout schedule context.
- [[source-adyen-docs-platforms-custom-payouts-on-demand-payouts]] — on-demand payout request, status and bank-transfer route.
- [[source-adyen-docs-platforms-payout-webhooks]] — payout status evidence after descriptor submission.

## Raw Sources

- [[raw/adyen/docs/platforms/payout-descriptions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/payout-descriptions/2026-09-15|Payout descriptions snapshot, fetched 2026-09-15]]
