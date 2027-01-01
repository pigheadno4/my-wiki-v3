---
title: "Adyen Platforms KYC suberror codes"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/kyc-verification-codes/sub-errors"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-12-27.md"
  - "adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-09-15.md"
tags: [adyen, platforms, kyc, verification, error-codes]
---

## Overview

Adyen’s KYC suberror reference maps specific verification problems to messages and applicable remediating action codes. Adyen for Platforms and Adyen Issuing integrations need no additional preparation to use the reference. A listed action does not establish successful verification or account eligibility (December 27, 2026, lines 18–22, 196–199).

## Key takeaways

Match the exact suberror code to its row. The December 27, 2026 tables cover general issues (lines 36–44), individual identity (46–141), organizations (143–238), legal arrangements (240–294), bank accounts (296–320), proof of signatory (322–341) and business lines (343–359).

Adyen marks 1_3077, 1_3079 and 1_3086 as no longer used for new verifications. Live selfie errors 1_3091, 1_3092 and 1_3093 each list action 1_317 (lines 127–141).

Insufficient proof of 100% affiliation maps to 1_5049 and action 1_511. If the document establishes that the payout entity is less than 100% affiliated with the company, 1_5052 lists action 1_100 and setup cannot continue (lines 196–199).

The example nests subErrors under problems[].verificationErrors[]. It illustrates individual suberror actions and a parent remediatingActions entry when there is a common action (lines 361–415).

> [!info] Documentation changes
> On 2026-09-15, the individual identity table listed 1_3077, 1_3079 and 1_3086 without a restriction on new verifications and ended at 1_3088 (lines 125, 127, 134–136). On 2026-12-27, Adyen retained their action mappings but marked all three as no longer used for new verifications (lines 127, 129, 136). It added 1_3091 for low live selfie quality, 1_3092 for multiple faces and 1_3093 for a live selfie that is not a first-hand copy, each linked to 1_317 (lines 139–141). Neither capture establishes a one-to-one replacement or an effective date. The integration prerequisites, conditional remediation and affiliation setup restriction remain unchanged (2026-09-15, lines 16–20, 191–194 and 356–415, compared with 2026-12-27, lines 18–22, 196–199 and 361–420).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's suberror-code reference maps granular KYC verification causes to messages and, where applicable, remediating action codes for Adyen for Platforms or Adyen Issuing integrations. The page says those integrations have no additional preparation for this reference. It is a documented diagnostic lookup, not a determination of a legal entity's current verification, capability, or account eligibility. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- The example puts `subErrors` inside a `verificationErrors` entry in a `problems` array. Its suberror objects show `code`, `message`, applicable `remediatingActions` entries, and `type`; the parent verification error also has its own code, message, and possible remediating actions. Treat the example as an illustration, not a guaranteed payload for every error. See **Suberrors array example**, raw lines 356–415.
- The reference groups codes by check: `1_1xxx` general, `1_3xxx` individual, `1_5xxx` organization, `1_6xxx` legal arrangement, `1_7xxx` bank account, `1_8xxx` proof of signatory, and `1_9xxx` business line. Match the exact suberror code and its row; action codes are conditional and link to a separate remediating-actions reference. See **Types of error codes**, raw lines 22–32, and the tables below.
- The table distinguishes conditions with materially different responses. For example, `1_5052` says the affiliation document verifies the payout entity is not 100% affiliated and setup cannot continue; its listed action code is `1_100`. Do not generalize one row's action to an entire category or promise successful verification after taking it. See **Organization check**, raw line 194.

### Detail locators · 2026-09-15

- **General issues** (raw lines 34–42): declined entity, technical issue, further questions, sensitive data, and missing information.
- **Individual identity check** (raw lines 44–137): identity, document, residence, tax, selfie, and motion-related suberrors; use the exact row's linked action codes.
- **Organization check** (raw lines 138–234): registry, tax, ownership, affiliation, VAT, address, and other organization-specific rows.
- **Legal arrangement check** (raw lines 235–290): the displayed message corresponds to the specific arrangement type; the table maps name, registration, constitutional-document, trustee, beneficiary, and related conditions.
- **Bank account check** (raw lines 291–316): bank data and supporting-document mismatches, including currency mismatch at `1_7017`.
- **Proof of signatory check** (raw lines 317–337): signatory and director document conditions.
- **Business lines check** (raw lines 338–355): industry, website, proof-of-industry, and proof-of-funds conditions.
- **Suberrors array example** (raw lines 356–415): example object nesting and an individual-check `1_3001` / `1_3000` pair, with `invalidInput` type.

### Related · 2026-09-15

- [[adyen-platforms]] — platform integration and verification context.
- [Adyen remediating actions](https://docs.adyen.com/platforms/kyc-verification-codes/remediating-actions) — action-code definitions referenced by the table; a separate page, not evidence read for this entry.

## Raw Sources

- [[raw/adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-09-15|Adyen Suberror codes, fetched 2026-09-15]]
