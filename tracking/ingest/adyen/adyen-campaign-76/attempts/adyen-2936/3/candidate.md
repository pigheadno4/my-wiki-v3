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

The December 27, 2026 Legal Entity Management API v4 TEST reference documents POST /legalEntities. A platform creates a legal entity with its user's onboarding information. Adyen reports verification results through webhooks or API responses. A successful response requires a legal-entity ID but does not establish capability approval (lines 5–20, 511–539, 563).

## Key takeaways

The request requires type and conditionally requires the matching object. The four listed values omit unincorporatedPartnership despite its conditional branch and Australian example. Whole-body requiredness is unspecified. Sole proprietorships require a name and registered address, while countryOfGoverningLaw is optional (lines 30–41, 78, 143–169, 180, 213–244, 475–508).

Individuals cannot use residential PO boxes. For all four non-individual branches, a registered PO box requires a separate principal business address, which cannot be a PO box. The optional residentialAddressIndicator defaults to false and identifies a registered address that is a residence. The wiki flags numeric postal codes in examples despite restrictions on numbers-only address values (lines 61–67, 102–118, 156–171, 187–202, 221–236, 253–259, 370–376).

Check allowed for capability permission. An allowed supporting transfer instrument remains usable despite other supporting entities' verification failures. Unresolved errors can lead to capability loss at a verification deadline (lines 517–539, 669–681, 791–794).

Limits are 700 live or 200 test requests per five seconds and five failures per ten seconds. The optional x-requested-verification-code header takes one suberror code at a time in TEST only (lines 11–27).

> [!warning] Contradiction
> Conflict within both captures. The October 30, 2026 wiki summary overstated the four described top-level type values as an enum. On 2026-09-15 (lines 210–240, 471–504, 752–782, 1100–1133) and 2026-12-27 (lines 213–244, 475–508, 759–790, 1108–1141), the request and response descriptions omit unincorporatedPartnership from the possible values while both tables describe its conditional object and both sets of examples use it. Neither capture establishes an enforced closed list or runtime acceptance. The nested partnership type appears in the response table and request example but lacks a request-table row.
>
> The October 30 summary correctly reflected September's required soleProprietorship.countryOfGoverningLaw. Both the request and 200 response tables change that property from required on 2026-09-15 (lines 142–143, 678–679) to optional on 2026-12-27 (lines 143–144, 683–684). The sole-proprietorship examples still include it. Trust and unincorporated-partnership branches retain the required marker (2026-09-15 lines 178–179, 211–212, 403–437, 719–720, 753–754, 1028–1064 and 2026-12-27 lines 180–181, 214–215, 407–441, 725–726, 760–761, 1036–1072).
>
> Compared with 2026-09-15 (request lines 53–67, 98–118, 154–170, 184–200, 217–233 and response lines 572–587, 619–640, 690–706, 725–741, 759–775), 2026-12-27 adds name and address validations to both tables (request lines 53–67, 98–119, 155–172, 186–203, 220–237 and response lines 576–591, 623–645, 695–712, 731–748, 766–783). December prohibits individual residential PO boxes. For organizations, sole proprietorships, trusts and unincorporated partnerships, a principal business address cannot be a PO box, and a registered PO box requires supplying that separate address. These branches gain an optional residentialAddressIndicator, defaulting to false, which the caller sets to true when registeredAddress is a residence.
>
> December documents content restrictions and distinct address parts for individual residentialAddress and non-individual registeredAddress. City and street validations also appear under principalPlaceOfBusiness. The wiki flags an ambiguity because the residential and registered address descriptions prohibit numbers-only values while examples retain numeric postal codes (2026-09-15 lines 249–255, 366–372 and 2026-12-27 lines 61–66, 102–114, 156–168, 187–199, 221–233, 253–259, 370–376).
>
> Organization taxReportingClassification remains marked optional. December explicitly says US-based organizations requesting business bank account capabilities need not provide it. Organization and sole-proprietorship financial-report currency descriptions now refer generally to financial data instead of naming turnover, balance sheet total and net assets. The currency field remains an optional string (2026-09-15 lines 90, 131–135, 150, 611, 653–657, 686 and 2026-12-27 lines 90, 132–136, 151, 615, 658–662, 691).
>
> The operation, TEST server, limits, verification channels, response codes, example payloads and distinction between requested and allowed remain unchanged (both dates lines 5–27, 2026-09-15 lines 242–535, 790–1133 and 2026-12-27 lines 246–539, 798–1141). The documentation changes establish no enforcement date or live eligibility.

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
