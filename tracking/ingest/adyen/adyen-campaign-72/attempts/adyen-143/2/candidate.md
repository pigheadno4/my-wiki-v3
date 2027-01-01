---
title: "Adyen Capital Terms of Service acceptance"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/terms-of-service"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/terms-of-service/2026-12-27.md"
  - "adyen/docs/capital/terms-of-service/2026-09-15.md"
tags: [adyen, capital, platforms, terms-of-service, consent, grants]
---

## Overview

The 2026-12-27 Adyen Capital guide requires users to accept terms for each business loan or merchant cash advance after the platform configures the grant and before payout. Adyen determines the document type at configuration. Acceptance and all verification requirements must be satisfied for receiveGrants to be allowed (line 21).

## Key takeaways

The platform needs a Capital-compatible Platforms integration, Legal Entity Management API credentials, requested receiveGrants, Configuration and Capital webhook subscriptions, Adyen setup, compliance and legal entities for the contracting user and signer (lines 32–50).

Match grant.id in balancePlatform.grants.updated to the POST response. Only merchant cash advance pilot platforms can read termsOfService.type from the status.actions entry whose actionCode is SignTermsOfService in that webhook or GET /grants/{grantId}. Without the action, check balancePlatform.accountHolder.updated verificationErrors and GET /legalEntities/{id}/termsOfServiceStatus for the main entity (lines 65–69, 91–101, 111–113, 163–174).

The status lookup returns only adyenForPlatformsAdvanced in test under the default configuration and actual types in live. Neither the cash advance illustration nor the separate test grant webhook overrides this distinction (lines 91–107, 172–188).

POST /legalEntities/{id}/termsOfService with the required type and language. Use adyenCapital for loans and adyenCapitalCashAdvance for advances. Decode and present each required document. Contact Adyen if generation fails (lines 23, 190–198, 428–478).

After acceptance, PATCH /legalEntities/{id}/termsOfService/{termsOfServiceDocumentId} using the generated document ID. Use the organization ID in the path and its authorized signatory’s individual ID in acceptedBy. For sole proprietorships use the owner’s individual ID for both (lines 480–491).

For the matched pilot grant, acceptance changes the signing action’s resolved field from false to true and adds termsOfService.acceptanceReference. Adyen then sends balancePlatform.grants.updated. Optional legal-entity readback is separate. Neither signal establishes payout or transfer completion (lines 65–69, 749–753, 928–962).

> [!warning] Contradiction
> Conflict. On 2026-09-15, line 19 allowed acceptance before or after grant offers and described receiveGrants as enabled after acceptance. On 2026-12-27, line 21 requires acceptance for each grant only after configuration and describes receiveGrants as allowed after acceptance and all verification requirements are met. Offer timing alone cannot establish readiness. Both require acceptance before payout.
> 
> The 2026-09-15 guide used account-holder verification errors, legal-entity status and adyenCapital generation (lines 63–67, 117–145). The 2026-12-27 guide adds Capital webhook subscription, grant matching and a signing action restricted to merchant cash advance pilot platforms. It retains the account-holder and status fallback and distinguishes adyenCapital for business loans from adyenCapitalCashAdvance for merchant cash advances. The pilot action records resolution and an acceptance reference, followed by a grant update (lines 38–42, 65–69, 111–113, 163–198, 749). Both captures say the test status lookup returns only adyenForPlatformsAdvanced and live returns actual types. The changed response illustration does not establish different test behavior (2026-09-15, lines 123–135 and 2026-12-27, lines 178–188).
> 
> The supported-region prerequisite in the 2026-09-15 requirements (line 40) is absent from the 2026-12-27 requirements (lines 32–50). This does not establish expanded availability. Individual signer rules, document presentation, PATCH confirmation and optional entity lookup remain (2026-09-15, lines 23, 188–219, 443–445 and 2026-12-27, lines 25, 460–491, 751–753). The next step changes from requesting disbursement to tracking grant and transfer status after acceptance (2026-09-15, lines 615–621 and 2026-12-27, lines 956–962).

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen Capital guide describes the legal-entity Terms of Service (ToS) document flow that precedes payout of a Capital grant: check the requirement, determine document types, generate and present the document, record acceptance by the correct individual, and optionally read back acceptance information. The page says accepting the required ToS enables the `receiveGrants` capability, but acceptance can occur before or after a grant offer and must precede grant payout. It does not itself evidence a particular offer, grant request, disbursement or receipt of funds.

### Key takeaways · 2026-09-15

- The guide's prerequisites include Adyen for Platforms with Capital enabled, Legal Entity Management API credentials, a requested `receiveGrants` capability, subscribed Configuration webhooks, a supported Capital region, Adyen configuration and compliance, and legal entities for the contracting user and individual signer. An individual legal entity representing a physical person must accept. For an organization that signer must be an authorized signatory.
- A `balancePlatform.accountHolder.updated` webhook can expose ToS-related `verificationErrors`. Its sample is for `sendToTransferInstrument` with error `2_902 Accept TOS`; this generic example does **not** show a Capital user's actual `receiveGrants` state or prove a grant is ready.
- GET `/legalEntities/{id}/termsOfServiceStatus` for the main legal entity (the owner's individual legal entity for a sole proprietorship) identifies required document types; more than one may be needed. The guide says the **test** environment returns only `adyenForPlatformsAdvanced` under a shared default configuration, while **live** returns actual types. A nearby response example lists three types including `adyenCapital`; treat it as illustrative, not as a guarantee about test or a universal required set.
- To generate the Capital document, POST `/legalEntities/{id}/termsOfService` with `type=adyenCapital` and language `en` or, for some integrations/regions, `fr`. The optional format defaults to JSON, with PDF and TXT alternatives. The response carries a Base64 document and a unique `termsOfServiceDocumentId`; decode and present the generated document. The page gives a document **type and ID**, not a fixed ToS version; LEM v3 test endpoint and language-library versions are examples, not the document version.
- After the user actually accepts, PATCH `/legalEntities/{id}/termsOfService/{termsOfServiceDocumentId}` for the main legal entity and that generated document ID with required `acceptedBy`: the owner's individual legal entity ID for a sole proprietorship or an authorized signatory's individual legal entity ID for an organization. `ipAddress` is optional. The response identifies the accepted document and signer; optional GET `/legalEntities/{id}/termsOfServiceAcceptanceInfos` returns records including `acceptedBy`, `acceptedFor`, `createdAt`, acceptance ID and type. A generated document or sample response does not establish real consent; correlate the actual entity, signer, document and acceptance record. The stated `receiveGrants` enablement is a prerequisite boundary, not proof of an offer, grant disbursement or bank receipt.

### Detail locators · 2026-09-15

- Opening and `## Requirements`: ToS prerequisite for grant payout, signer identity, Capital/Platforms/API/webhook/region prerequisites.
- `## 1. Confirm Terms of Service requirements`: configuration webhook and generic capability-error example.
- `## 2. Get the types of Terms of Service required`: main legal entity, multiple documents, test default versus live actual types.
- `## 3. Generate the Terms of Service documents` and `## 4. Present the Terms of Service document to your user`: Capital type, language/format, Base64 document and generated ID.
- `## 5. Accept the Terms of Service`: generated document ID, main legal entity, authorized individual signer, optional IP and acceptance response.
- `## 6. (Optional): Get the Terms of Service information for a legal entity`: acceptance-record readback.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept.
- [[adyen-platforms]] — platform and legal-entity context.
- [[source-adyen-docs-capital-manage-user-capabilities]] — Capital capability context.
- [[adyen]] — provider profile.

## Raw Sources

- [[raw/adyen/docs/capital/terms-of-service/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/terms-of-service/2026-09-15|Adyen Capital Terms of Service guide (fetched 2026-09-15)]]
