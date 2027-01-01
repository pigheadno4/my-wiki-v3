---
title: "Adyen account statements for Business Accounts and Issuing"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/compliance-guidelines/account-statements"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/business-accounts/compliance-guidelines/account-statements/2026-12-27.md"
  - "adyen/docs/business-accounts/compliance-guidelines/account-statements/2026-09-15.md"
tags: [adyen, business-accounts, issuing, statements, compliance]
---

## Overview

Adyen’s guide captured on 2026-12-27 requires platforms offering business accounts or issuing cards to provide users with statements, include Adyen API data unchanged and obtain Adyen’s approval of statement templates. Requirements vary by product and region. The guide disclaims legal advice (lines 19–23, 299–301).

## Key takeaways

Platforms supply the bold items, including their contact details. Statements identify the institution, account holder and account, show the statement period and opening and closing balances, itemize transactions and fees, and total debits and credits (lines 25–82, 96–142, 148–209).

EU bank statements require IBAN, BIC, a Depositor Information Sheet reference and the Dutch deposit guarantee disclosure. The US disclosure distinguishes uninsured accounts from possible coverage of qualifying cash sweep deposits. APYE and interest earned apply to interest-bearing accounts. UK e-money Business Accounts require no FSCS disclosure because the holder confirms the information during onboarding. UK issuer wording conflicts between the prose and table (lines 59–94, 102–105, 121–146, 219–239, 252–297).

For Issuing, platforms must submit a sample to Adyen before issuing cards. In the EU, platforms need not offer downloads if their interface displays all listed information. In the UK, platforms must let users download statements containing that information in PDF or another durable format (lines 148–152, 211).

> [!warning] Contradiction
> Conflict in UK Business Account issuer wording persists. The 2026-09-15 table named Adyen N.V. London branch as PSP and issuer (lines 233–239). The 2026-12-27 table names Adyen N.V. London and Manchester Branches in both places and retains the London address (lines 233–239). Both captures name Adyen N.V. in the UK prose (lines 102–105) and mark the Amsterdam institution row for all three regions alongside separate US and UK rows (lines 217–239). Confirm the intended template wording with Adyen. The edit establishes no effective date or change in the issuer of any particular account. The EU Depositor Information Sheet link changed from relative to absolute with the same path and fragment, leaving the reference requirement unchanged (2026-09-15 and 2026-12-27, lines 86 and 295).

## Related

- [[adyen]] · [[adyen-business-accounts]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-12-12-modified, 2026-09-15-captured [[adyen]] compliance-guidelines page describes user-facing account statement templates for EU/US Adyen Bank Accounts, UK Business Accounts, and Adyen Issuing. It explicitly says the material is not legal advice. It instructs platforms offering business accounts or issuing cards to give users statements, keep Adyen API data unchanged, and submit statement templates for Adyen review and approval. The required content varies by product and jurisdiction; the page does not attest to any specific user's opened account, transactions, or statement delivery.

### Key takeaways · 2026-09-15

- The page separates `Adyen Bank Accounts (EU & US)`, `Adyen Business Accounts (UK)`, and `Adyen Issuing`. Each section gives institution/issuer and platform information, account holder and account details, statement period and beginning/end balances, transaction entries, and debit/credit totals. Bold items, including platform contact details, are to be supplied by the platform rather than Adyen APIs. See each section and the country table for exact fields and conditional items.
- EU/US bank-account statements include EU IBAN/BIC and deposit-information/disclosure items or US FDIC disclosure wording as applicable; the page limits APYE/interest details to interest-bearing accounts. UK Business Accounts are described as e-money accounts and the page says Financial Services Compensation Scheme disclosure is not required there because it is confirmed during onboarding. Treat these as dated Adyen guideline statements, not an independent assessment of legal protection or current product eligibility.
- For Issuing, platforms must submit a sample statement to Adyen before issuing cards. The page distinguishes prepaid, debit, and credit account-type examples by region and program. It says a downloadable statement is unnecessary for EU Issuing if all listed information appears in the UI; UK Issuing must offer a PDF or other durable downloadable format. These are Issuing-specific qualifications, not a general exemption for Business Accounts.
- `Required data` (business accounts) repeats EU/US/UK country columns and the unchanged-API-data rule; `Review by Adyen` requires template submission for approval. The UK prose calls the PSP `Adyen N.V.` while the country table names `Adyen N.V. London branch`; the table's first Adyen N.V. institution row is marked for EU, US and UK despite separate US/UK branch rows. Resolve exact legal-entity/branch wording with Adyen before using a template; do not silently merge the conflicting rows.

### Detail locators · 2026-09-15

- Opening scope/disclaimer (raw lines 15–23): statements, unchanged API data, Adyen approval, product/region variation and non-legal-advice boundary.
- `Adyen Bank Accounts (EU & US)` (raw lines 25–94): bank details, platform-supplied items, balances, activity, interest-bearing conditional items, EU/US disclosures.
- `Adyen Business Accounts (UK)` (raw lines 96–146): PSP, e-money account details, activity and UK disclosure qualification.
- `Adyen Issuing` (raw lines 148–211): sample pre-issuance review, program/region account-type rows and EU UI versus UK download rule.
- `Required data` and `Review by Adyen` (raw lines 213–301): EU/US/UK comparison table, API-data integrity and final template review.

### Related · 2026-09-15

- [[adyen-business-accounts]] — Business Accounts product context.
- [[adyen-issuing]] — Issuing context for the separate card-program statement section.

## Raw Sources

- [[raw/adyen/docs/business-accounts/compliance-guidelines/account-statements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/compliance-guidelines/account-statements/2026-09-15|Adyen account statements compliance guidelines, captured 2026-09-15]]
