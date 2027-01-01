---
title: "Adyen Payout Service transfer statement descriptions"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/payouts/payout-service/getting-paid/transfer-statement"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payouts/payout-service/getting-paid/transfer-statement/2026-12-27.md"
  - "adyen/docs/payouts/payout-service/getting-paid/transfer-statement/2026-09-15.md"
tags: [adyen, payout-service, payouts, bank-statements, transfer-descriptions]
---

## Overview

The 2026-12-27 Adyen Payout Service guide explains how recipients can identify payouts on bank statements. Adyen passes the supplied description to the recipient bank. Most banks display it. In some regions, banks combine description and referenceForBeneficiary in one field, so the visible limit applies to their combined text. Excess text is truncated (lines 19–30).

## Key takeaways

Contact Adyen Support to configure default descriptions. You can override the default in a transfer request (line 32).

Check the country, currency and payout priority for allowed characters, field maxima and statement visibility. The tables cover Europe (lines 38–130), North America (lines 132–154) and Asia Pacific (lines 156–198).

Adyen accepts both fields for PLN regular and SGD wire, but neither appears on statements. PLN wire lists 140 visible characters for both fields (lines 74–81 and 189–198). EUR instant and CHF regular and wire list zero visible characters for the beneficiary reference (lines 92–101 and 112–119).

For AUD fast, both rows list 280 visible characters and mention an acceptance limit of 140. The maximum column lists 140 for description and 80 for referenceForBeneficiary. The guide leaves the reference discrepancy unresolved (lines 160–167).

> [!warning] Contradiction
> Conflict within both captures affects the AUD fast beneficiary reference. The 2026-09-15 summary presented 80 as the accepted maximum without acknowledging that the reference row lists 80 in the maximum column and says Adyen accepts up to 140 in the visibility note. Both 2026-09-15 lines 169–176 and 2026-12-27 lines 160–167 contain that discrepancy. Neither establishes that a 280-character submission is accepted.
>
> On 2026-09-15, Bulgaria’s BGN regular and wire rows listed maxima of 140 for description and 80 for referenceForBeneficiary, with 35 visible characters for regular and 140 for wire in each field’s row (lines 38–47). On 2026-12-27, Europe starts with the Czech Republic and contains no Bulgaria or BGN rows (lines 38–130). The omission leaves BGN limits undocumented in this capture and does not establish withdrawal of support. The description, truncation and default guidance remains unchanged (both captures, lines 19–32), as do the remaining tables (2026-09-15 lines 49–207 and 2026-12-27 lines 40–198).

## Related

- [[adyen]] · [[adyen-payouts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] **Payout Service** guide explains how a transfer `description` and `referenceForBeneficiary` may appear on a recipient's bank statement within [[adyen-payouts]]. Adyen passes the supplied description to the recipient bank, and says **most** banks show it; visibility, allowed characters and displayed length depend on country, currency and payout priority. This is a statement-text reference, not proof that a particular payout was accepted or credited.

### Key takeaways · 2026-09-15

- A statement description helps the recipient identify a payout. In some regions, banks combine `description` and `referenceForBeneficiary` in one statement field, so the visible-character limit applies to their combined text. Overlong text is truncated. The illustrative combination of “Payment for service - June 30” and “PaymentFromYourCompanyName” shows possible display, not universal bank formatting. See raw lines 19–30.
- Adyen Support can configure default descriptions, and a transfer request can override the default. The page does not prescribe a universal default value or prove that a requested override was displayed by a specific bank. See raw line 32.
- The tables are organized by Europe, North America and Asia Pacific, then country, currency and payout priority. They list `description` and `referenceForBeneficiary` separately with allowed character sets, **maximum characters accepted** and **characters visible on statements**. Do not substitute the accepted request limit for the bank-visible limit or apply one route's number globally. See raw lines 34–207.
- Material route examples: PLN regular accepts both fields but lists **0** characters visible; PLN wire lists 140. EUR instant lists 0 visible for `referenceForBeneficiary` despite 80 accepted. SGD wire lists 0 visible for both fields. AUD fast lists 280 potentially visible but says Adyen accepts a maximum of 140 for `description` (80 for reference); the displayed capacity is not permission to submit 280 characters. Check the exact currency/priority rows before designing a beneficiary-facing reference. See raw lines 85–90, 105–110, 169–176 and 202–207.
- Allowed character sets vary by route; the matrix is a dated provider snapshot and does not establish that every displayed country/currency/priority combination is enabled for an account. It also does not establish actual bank-statement appearance or beneficiary-bank receipt for a specific payout. See raw lines 34–207.

### Detail locators · 2026-09-15

- Purpose, combined field and truncation behavior: raw lines 19–30.
- Support default description and per-transfer override: raw line 32.
- Europe currency/priority/character matrix: raw lines 38–138.
- North America matrix: raw lines 139–163.
- Asia Pacific matrix: raw lines 164–207.

### Related · 2026-09-15

- [[adyen]] — provider profile.
- [[adyen-payouts]] — payout concept; keep Payout Service distinct from legacy Payout API and Marketplace user payouts.
- [[source-adyen-docs-payouts-payout-service-get-started]] — contact-led Payout Service onboarding route.
- [[source-adyen-docs-payouts-payout-service-getting-paid-scheduled-payouts]] — scheduled-payout UI calls the beneficiary reference a bank-statement identifier, but this route matrix lists zero visibility for some currency/priority combinations; configuring the reference does not guarantee display.

## Raw Sources

- [[raw/adyen/docs/payouts/payout-service/getting-paid/transfer-statement/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payouts/payout-service/getting-paid/transfer-statement/2026-09-15|Payout Service transfer statement descriptions — pinned 2026-09-15 raw snapshot]]
