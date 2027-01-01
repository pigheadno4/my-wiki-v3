---
title: "Adyen · Platform onboarding guidelines · Germany"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/germany"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/germany/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ Germany onboarding guide explains how to submit and correct information for verification of German businesses, individuals and users’ payout bank accounts. It covers registration identifiers, identity and residency evidence, instant bank verification with Plaid and supporting documents for manual review (December 27, 2026, lines 15–27, 29–60, 74–111 and 120–152).

## Key takeaways

When a check fails, correct discrepancies against the validated data and resubmit. If verification still fails, ask your user for the relevant supporting document. Adyen starts manual review when automatic verification fails. Review usually takes 24–48 hours (lines 19–27).

Use the full registered legal name, without abbreviations or a trading name. The registration table specifies a Handelsregisternummer for the listed organizations and sole proprietorships, a Vereinsregister Nummer for associations and non-profits, and a Steuernummer for unincorporated partnerships. Use the USt-IdNr. for VAT verification. The accepted business forms are listed separately (lines 31–48 and 70). Additional requirements can include ownership evidence for enhanced due diligence, stock data for listed public companies, authorized signatories and the legally registered city for banking capabilities only, and source of funds for Issuing or Business Accounts only (lines 50–56).

If accurate organization details fail automatic verification, the general upload instruction requires your user to provide a document from the Handelskammer, Finanzamt or a local municipality showing the legal name and Handelsregisternummer (line 60). For an association or sole proprietorship without a registration number, enter the literal value "000s" and provide one of the specified documents bearing the submitted entity name. Partnership documents and articles of association must be signed and stamped by the relevant individuals. Onboard Besitzergemeinschaft GbRs with a constitutional document (lines 71–72).

Adyen verifies individual and sole proprietor account holders. For an organization, it verifies all associated ultimate beneficial owners through control or ownership and at least one signatory. Checks cover full legal name, date of birth and primary country of residence through address details (lines 76–87). If accurate details fail automatic verification, your user must provide ID. Adyen prefers a passport or both sides of a national identity card or driver’s license. It also accepts the alternatives at lines 99–103. A difference between country of identity and residence triggers a request for residency evidence (lines 91–111). Use a clear original image or direct scan with all details visible. Indirect copies cannot be verified (lines 117–118).

Through Hosted Onboarding or Transfer instrument components, you can offer the recommended instant Plaid verification for your user’s payout account. Your user starts it by logging in to mobile banking (lines 122–128). Adyen also describes automatic checks against national records. If those checks fail, your user must supply a bank document for manual review. It must show the matching legal name, visible account number and a licensed financial institution’s name or logo. The usual 12-month issue limit excludes online banking screenshots, voided checks and deposit slips, which need no date. Statements and bank letters must show the issue date (lines 130–152). For a document-age error, Adyen advises using a clearly dated document issued or signed within 12 months and avoiding edited or personalized documents (line 160).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 Germany guide. The accepted bank document table lists a direct deposit form with an issue date and either a bank stamp or a signature (lines 145–150). For an unsupported-document-type error, Adyen explicitly advises against direct deposit forms and recommends a bank statement or voided check (lines 154–159). The guide does not establish that a qualifying form will pass review.

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/germany/2026-12-27|December 27, 2026 snapshot]]
