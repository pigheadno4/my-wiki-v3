---
title: "Adyen Legal Entity Management API v4: POST /legalEntities"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/legalentity/latest/post/legalEntities"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/legalentity/latest/post/legalEntities/2026-12-27.md"
  - "adyen/api-explorer/legalentity/latest/post/legalEntities/2026-09-15.md"
tags: [adyen, legal-entity, platforms, verification, api-reference]
---

## Overview

The December 27, 2026 Legal Entity Management API v4 reference documents POST /legalEntities on the TEST server. A platform creates a legal entity containing its user's onboarding information. Adyen performs verification checks and reports results through webhooks or API responses. A successful 200 response requires a legal-entity ID but does not establish capability approval (lines 5–20, 511–539, 563).

## Key takeaways

The request requires a type property and the corresponding entity object. The four listed types omit unincorporatedPartnership despite its conditional branch and Australian example (lines 41, 78, 143, 180, 213–244, 475–508). The table does not specify whole-body requiredness.

Individual names and residential addresses have specific validations. Organizations, sole proprietorships, trusts and unincorporated partnerships have legal-name and registered-address rules, including a residentialAddressIndicator defaulting to false. A registered PO box requires a separate principal place of business that cannot be a PO box (lines 53–70, 98–132, 155–171, 186–208, 220–236).

Check allowed for capability permission and verificationStatus for the check outcome. An allowed supporting transfer instrument can remain usable despite other supporting entities failing verification. Unresolved errors can lead to capability loss at a verification deadline (lines 517–539, 669–681, 791–794).

Limits are 700 live or 200 test requests per five seconds and five failures per ten seconds. The optional verification-code header accepts one suberror code in TEST only (lines 11–27).

> [!warning] Contradiction
> Conflict within both captures. The October 30, 2026 wiki summary overstated the evidence by calling the four possible top-level type values an enum. On 2026-09-15 (lines 210–240, 471–504, 752–782, 1100–1133) and 2026-12-27 (lines 213–244, 475–508, 759–790, 1108–1141), the descriptions omit unincorporatedPartnership even though both tables describe its conditional object and both examples use it. Neither capture establishes an enforced closed list or runtime acceptance. The nested partnership type appears in the response table and request example but lacks a request-table row.
>
> Compared with 2026-09-15 (request lines 53–67, 98–118, 154–170, 184–200, 217–233 and response lines 572–587, 619–640, 690–706, 725–741, 759–775), 2026-12-27 adds name and address validations, PO box conditions and an optional residentialAddressIndicator defaulting to false for the four non-individual branches (request lines 53–67, 98–119, 155–172, 186–203, 220–237 and response lines 576–591, 623–645, 695–712, 731–748, 766–783). The organization tax classification remains marked optional, with a new explicit exception for US-based organizations requesting business bank account capabilities (2026-09-15 lines 131–135, 653–657 and 2026-12-27 lines 132–136, 658–662). The operation, TEST server, limits, verification channels and distinction between requested and allowed remain unchanged (both dates lines 5–27, 2026-09-15 lines 513–535 and 2026-12-27 lines 517–539). The documentation changes do not establish when enforcement began.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured Legal Entity Management API v4 test-server reference defines `POST /legalEntities` to create a legal entity containing information about a platform user for Adyen verification checks. Adyen says results are conveyed by webhook or API response. Creation and a returned legal-entity ID do not establish verified identity, an allowed capability, an account holder, or a completed payment. See [[adyen-platforms]] for the platform resource context.

### Key takeaways · 2026-09-15

- The request schema marks top-level `type` required and lists `individual`, `organization`, `soleProprietorship`, and `trust`. Each matching object is conditionally required when its type is selected. However, `unincorporatedPartnership` has its own conditionally required object and a request/response example despite omission from the top-level `type` enum. This internal mismatch is unresolved; the example is not a guarantee that the value is accepted.
- Conditional nested rules matter: individual name and residential address; organization legal name and registered address; sole proprietorship and trust name, governing-law country and registered address; trust subtype. Address city/state choices require companion postal/street data, and state is required for Australia/New Zealand. In the individual and organization request branches, support information is required if you have a platform setup; the captured sole-proprietorship, trust and unincorporated-partnership branches do not list a support field. Other country, tax, organization and association rules remain in the raw field table. The schema lists required properties but does not separately specify whole-body requiredness.
- An optional `capabilities` request may ask for actions, but the response distinguishes `requested` from `allowed`; Adyen sets `allowed: true` after successful verification. Response capability verification statuses include pending, invalid, valid and rejected, and optional `problems` and verification deadlines can explain issues or future capability loss. A sample created individual has `requested: true`, `allowed: false`, `verificationStatus: pending`. Do not infer approval from the 200 or request alone.
- The optional `x-requested-verification-code` header accepts one suberror code and is test-only. Stated rate limits are 700 live and 200 test requests per five seconds; failed requests have a separate five per ten seconds limit. The captured server is test `/lem/v4`; the `latest` URL does not establish the currently served version or live eligibility.
- Errors are 400, 401, 403, 422 and 500. The error schema includes a `pspReference` described as a payment reference, but this create-legal-entity operation is not a payment. No endpoint-specific role or exact verification completion time is given.

### Detail locators · 2026-09-15

- Purpose, verification result channels and rate limits: raw lines 5–20. Test-only header: lines 24–27.
- Request schema and conditional entity branches: raw lines 30–240; top-level type/partnership mismatch at lines 210–211. Country/entity request examples: lines 242–504.
- Response capability allowed/requested/verification status, legal-entity `id`, problems and deadlines: raw lines 505–787. Error schemas: lines 790–852. Response examples, including pending capability and partnership: lines 854–1133.

### Related · 2026-09-15

- [[adyen-platforms]] — platform user and legal-entity context.
- [[adyen-api-access]] — general credential context; this page lists 401/403 but no role.

## Raw Sources

- [[raw/adyen/api-explorer/legalentity/latest/post/legalEntities/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/legalentity/latest/post/legalEntities/2026-09-15|POST /legalEntities captured 2026-09-15]]
