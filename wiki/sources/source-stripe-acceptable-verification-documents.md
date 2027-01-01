---
title: "Stripe — Acceptable Verification Documents by Country"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/acceptable-verification-documents"
raw_files:
  - "stripe-acceptable-verification-documents-2026-12-29.md"
  - "stripe-acceptable-verification-documents-2026-11-07.md"
tags: [stripe, verification, onboarding, documents]
---

## December 29, 2026 · Acceptable verification documents by country

If Stripe requests verification, check Settings → Business → Account status in the Dashboard for outstanding documents and upload the requested evidence for your country. If Stripe rejects it, review the reason, correct the document and upload it again.

- Use separate documents for separate requirements. For identity evidence, use a direct, unprocessed PDF copy or scan of the original or an original unprocessed JPEG or PNG photo. Screenshots are unacceptable. Include both sides of double-sided documents, keep all borders visible and use color for photo IDs and all photos. Identity and legal entity documents must be unexpired.
- For proof of US-based operations, use evidence dated within 5 years of submission with identifiers matching the Stripe account. Combine multiple documents of the same type in one PDF. The minimum counts and time periods depend on the evidence type.

> [!warning] Contradiction
> The upload section says Stripe accepts documents only through the Dashboard and prohibits email. The common requirements separately instruct API submitters to use `verification.document.back` when the reverse contains required information. The guide does not explain when API submission is available (lines 17, 1113–1122).

November 7, 2026 used `document_back` for required reverse-side information submitted by API and required a passport when residence and account countries differed (lines 17, 24, 440–446). December 29, 2026 uses `verification.document.back` for the same API condition and omits both the general passport rule and India’s identity list (lines 13–24, 751–757). This omission does not establish that other IDs became acceptable. December adds US operations evidence and country-specific relationship requirements (lines 98–117, 179–452). India’s entity and turnover lists moved largely unchanged from November lines 476–503 to December lines 44–73. The Dashboard submission and rejection steps remain unchanged (November lines 867–903, December lines 1086–1122).

Evidence — [[raw/stripe-acceptable-verification-documents-2026-12-29|Acceptable verification documents by country, December 29]] · December 29, 2026 lines 11–38 for common rules and document types, 44–117 for India entity and turnover evidence, IRS records and US operations, 123–171 for identity, cross-border address exceptions and bank details, 179–466 for relationships and governing documents, 1027–1033 for UK corporate owners and directors, and 1086–1122 for rejection and upload.

Related — [[stripe]] · [[stripe-account-setup]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes evidence for identity, address, legal entity, bank account, registration status, relationships such as ownership, and governing documents. The account’s Dashboard Account status shows what is outstanding. The capture includes common rules, some country-specific content, and links to support articles. Many country selector entries have empty bodies or generic item headings, so the capture is incomplete as a country-by-document matrix.

## Document and submission requirements

- For identity documents, use a PDF scan or copy taken directly from the original, or an original unprocessed JPEG or PNG photo. Screenshots are unacceptable. Photo ID scans and photos and paper-document photos must be in color. Scans of other paper documents can be black and white. Keep documents readable, complete and uncropped, with borders visible. Identity and legal entity documents must be unexpired.
- The guide requires a passport for identity verification when residence and account country differ. Use separate documents for separate requirements. Match the relevant identity, personal address and entity details to the settings, subject to the documented exceptions.
- For the Dashboard workflow, use **Settings → Business → Account status** to locate the request and upload the document. Do not email verification documents. After a rejection, review the reason in the Dashboard and re-upload a corrected document. Contact Stripe Support if the problem persists, the listed documents are unavailable, or the right document is unclear.
- Raw line 17 separately addresses an API submission when required information is on the reverse side and says to send that image in `document_back`. The Dashboard section says Stripe accepts documents through the Dashboard only (raw lines 894–903). The capture leaves the scopes of these two instructions unresolved and supplies no general API upload workflow.

- [[source-stripe-connect-additional-verifications#November 2026 Connect additional verification]] — Dated supplemental verification requirements for connected accounts.

## Cross-border verification

Where a country has no listed or acceptable address documents, the guide accepts a utility bill or bank statement issued in the past six months. It lists separate exceptions for US people added to non-US accounts, China-based owners or directors, Singapore-based Stripe accounts, and Turkey-based account representatives. See raw lines 72–86 for the document and role in each exception.

The India section says a valid passport is the only acceptable ID when a person linked to the account lives in a different country. Its general list labels the passport entry for non-Indian citizens only. The capture leaves the overlap unresolved (raw lines 436–446).

## Detail locators

- Document types, required account and identity details, Brazil personal Tax ID, and bank account details appear at raw lines 27–70 and 88–118. The IRS-specific EIN versus SSN instructions distinguish an SS-4 application from the confirmation letter at raw lines 104–111.
- Singapore relationship and governing records appear at raw lines 131–152. India address, entity, turnover, bank ownership, beneficial ownership and representative authority appear at raw lines 454–552. The UK PSC guidance for corporate owners or directors is at raw lines 794–818.
- Rejection reasons, corrections, Account status and upload instructions appear at raw lines 867–903. Use linked country support articles for follow-up navigation.

## Raw Sources

- [[raw/stripe-acceptable-verification-documents-2026-12-29|December 29, 2026 · Acceptable verification documents by country]]

- [[raw/stripe-acceptable-verification-documents-2026-11-07|Stripe acceptable verification documents, captured November 7, 2026]]
