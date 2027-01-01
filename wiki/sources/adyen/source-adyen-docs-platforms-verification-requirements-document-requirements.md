---
title: "Adyen platform verification document-upload requirements"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/document-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/verification-requirements/document-requirements/2026-12-27.md"
  - "adyen/docs/platforms/verification-requirements/document-requirements/2026-09-15.md"
tags: [adyen, platforms, verification, documents, legal-entities]
---

## Overview

Adyen may ask users for additional documents when automatic verification fails. Upload only original, unedited documents. Adyen rejects apparent alterations. Requirements vary by entity, document, product and onboarding version. Submission alone does not establish verification approval (2026-12-27, lines 19–62).

## Key takeaways

For requested registration proof, the platform uses registrationDocument in POST /documents. A public authority, government agency or judicial authority must issue the document showing the legal entity name and registration number. Trading names cannot replace legal names. Singapore’s example lists ACRA as issuer (lines 823–837, 866).

API-only bank proof uses bankStatement in POST /documents. Hosted onboarding detects the type automatically in the four listed markets. Bank proof allows one file up to 4 MB, sole-proprietorship constitutional proof up to 30 MB and registration proof up to 2 MB (lines 64–128, 130–197, 875–879).

Business-account creation using onboarding v4 requires a live selfie and photo ID from each organization signatory and individual sole-proprietorship owner. Explain Onfido’s role, obtain consent and link the policies. If upload is the only possible implementation, upload within 24 hours of capture (lines 199–251).

See lines 303–370 for photo IDs, 372–609 for address, director, tax, industry, ownership and signatory proofs, 611–799 for business-account and card-issuing funds and wealth evidence, 801–821 for minors and 883–905 for VAT.

> [!warning] Contradiction
> Conflict between the 2026-10-16 wiki summary and its 2026-09-15 evidence concerns three unchanged instructions. The wiki applied the 24-hour deadline to separately uploaded selfies generally. Both 2026-09-15 and 2026-12-27 recommend in-flow capture and require upload within 24 hours of taking the live selfie when photo upload is the only possible implementation (lines 249–251 in each). The wiki described ID image-quality validation as exclusive to onboarding v4. Both captures say it starts with onboarding v4 (lines 290–294 and 359–363 in each). The wiki required supporting documents from all other ownership-chart signers. Both captures expressly require the platform to send external official evidence no older than six months when an internal signer fails the stated criteria. They do not extend that obligation to every other signer (lines 496–503 and 519–523 in each).
>
> The registration guidance changed. On 2026-09-15, lines 825–836 required issuance within 12 months or a legal representative’s signature and date within 12 months. On 2026-12-27, lines 825–835 omit that condition while retaining the issuer, legal name and registration number requirements. The omission establishes neither acceptance of documents of any age nor an effective date. Organization tax and VAT proofs retain the 12-month alternatives (2026-09-15, lines 464–467 and 890–893, 2026-12-27, lines 464–467 and 889–892). Both nonexhaustive registration tables identify ACRA as the Singapore example’s issuing authority. Neither requires a separate regulator declaration (2026-09-15, lines 836–838 and 867, 2026-12-27, lines 835–837 and 866).
>
> The wiki identifies two unresolved discrepancies in both captures. Photo ID instructions require separate front and back files for identity cards and driving licences in one request, while the format list specifies one file maximum (lines 313–319, 330 and 353 in each). The funding instructions use sourceOfFunds.adyenProcessedFunds, while the processed-business-earnings row uses businessLines.adyenProcessedFunds (lines 624 and 628–630 in each).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms verification reference, **last modified 2023-11-29 and captured 2026-09-15**, lists documents Adyen **may request when automatic verification of a user, legal entity or bank account fails**. It covers individuals (including UBOs, signatories and sole proprietors), organizations, sole proprietorships, bank accounts and narrower business-account/card-issuing cases. Documents must be original and unedited; AI or image-editor alteration can cause rejection. The page says Adyen for Platforms or Issuing integrations have no additional *preparation* requirements, while the subsequent document-type, product, country and onboarding-version conditions still apply when a document is requested. Uploading a conforming document is not verification approval, legal compliance, capability activation, payment processing or funds movement.

### Key takeaways · 2026-09-15

- **Bank-account proof:** after automatic verification failure, API-only onboarding uses `bankStatement` with Legal Entity Management `POST /documents`; hosted onboarding auto-detects the type, with the page's hosted bank-document feature limited to Australia, France, UK and US in this snapshot. The account-holder name must match the legal-entity name on record; account number/IBAN, recent issue date and bank issuer indication are required, subject to listed document exceptions. Bank cards, ATM/terminal output, third-party bookkeeping output and altered or illegible documents are excluded. The bank-statement section allows JPEG/JPG/PNG/PDF, **one file and 4 MB maximum**; do not substitute another document type's size limit.
- **Identity and onboarding version:** a live selfie is described only for **business accounts using onboarding v4**, for organization signatories and individual legal entities owning sole proprietorships. It pairs with photo ID and an Onfido-powered biometric check. The platform must present Adyen/Onfido notices and consent; a separately uploaded selfie must be within 24 hours of capture. ID-image quality validation is also marked onboarding-v4-only. For requested photo ID, legal-entity first/last names must match exactly; card/licence front and back are separate files in the same `POST /documents` request. Physical, non-expired ID and unedited legible images are required, with country-specific validity exceptions in the raw.
- **Entity and country conditions:** sole-proprietorship constitutional documents have freshness conditions and a country example table. Organizational proof of director applies only to **UK organizations**; proof of signatory applies only when creating **business accounts**. Registration, organization tax and VAT proofs require legal-entity identity and relevant numbers; a trading name does not replace the legal name, and VAT/tax IDs may differ by country. Residential-address proof has **3- or 12-month** windows depending on document type. The local document-name and number tables are historical examples, not a current country eligibility list.
- **Ownership and minor relationship:** when UBO ownership verification fails, a requested ownership chart must show all intermediate entities, UBOs, percentages, legal names/structures/countries and a dated signature. The raw distinguishes qualified signers who need no extra support from other signers who must provide recent external official documents. A minor may be asked for an external document establishing their legal representative and relationship.
- **Funds versus wealth:** proof of **source of funds** applies only to business accounts and card issuing; the described Legal Entity Management `POST /businessLines` uses service `banking` or `issuing` and an `adyenProcessedFunds` branch, with source type/description required when funds were not processed through Adyen. Proof of **source of wealth** is likewise scoped to business accounts and card issuing, asks for total/main wealth sources, and uses `proofOfFundingOrWealthSource` in `POST /documents`. Its supporting-document examples are explicitly illustrative. Neither section says money was accepted or moved.
- **Per-type upload limits:** the common JPEG/JPG/PNG/PDF pattern is not a single global limit. Most later proof sections specify one file, PDF **1 KB–2 MB** or image **100 KB–2 MB**; sole-proprietorship constitutional documents allow up to **30 MB**; bank proof allows up to **4 MB**. Consult the named section for its exact files, pages, issue-date and country exceptions.

### Detail locators · 2026-09-15

- Raw lines 15–62: conditional verification purpose, unedited-document rule, product-preparation statement and document-type navigation by individual/organization/sole proprietorship/bank account.
- Raw lines 64–128, `Bank statement`: onboarding route, hosted-country qualifier, bank proof fields, accepted/rejected items and distinct 4 MB limit.
- Raw lines 130–197, `Constitutional document`: sole-proprietorship examples, multi-country table and 30 MB file limit.
- Raw lines 199–301, `Live selfie photo`: business-account/onboarding-v4 scope, Onfido notices/consent, 24-hour separate-upload condition and quality checks.
- Raw lines 303–370, `Photo IDs`: exact name, accepted type table, same-request front/back, physical/quality restrictions, France/Poland/Ukraine exceptions and v4 quality validation.
- Raw lines 372–479: address/director/tax/industry/national-ID/organization-tax document conditions, including UK-only director proof and legal-name rule.
- Raw lines 480–531, `Proof of ownership`: chart contents, 6-month signature, qualified-signer exception and supporting external documents.
- Raw lines 533–609: residency date windows and business-account-only signatory proof.
- Raw lines 611–723, `Proof of source of funds`: business-account/issuing scope, `/businessLines` route, Adyen-processed branch and source-type table.
- Raw lines 725–821: wealth source scope, illustrative support table, and minor relationship proof.
- Raw lines 823–906: registration and VAT proof, country-specific example table, legal-name and tax/VAT distinctions.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-platforms]] — platform onboarding and verification context.
- [[adyen-mirakl]] — distinct connector-specific seller onboarding path.

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/document-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/verification-requirements/document-requirements/2026-09-15|Platform document requirements, fetched 2026-09-15]]
