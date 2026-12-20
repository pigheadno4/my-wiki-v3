---
title: "Stripe — Acceptable Verification Documents by Country"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/acceptable-verification-documents"
raw_files:
  - "stripe-acceptable-verification-documents-2026-11-07.md"
tags: [stripe, verification, onboarding, documents]
---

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

- [[raw/stripe-acceptable-verification-documents-2026-11-07|Stripe acceptable verification documents, captured November 7, 2026]]
