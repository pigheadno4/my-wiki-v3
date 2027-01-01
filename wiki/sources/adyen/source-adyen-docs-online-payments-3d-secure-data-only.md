---
title: "Adyen Docs: Data-only flow"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/data-only"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/data-only/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/data-only/2026-09-15.md"
tags: [adyen, 3d-secure, 3ds2, data-only, visa, mastercard, dcap]
---

## Overview

Adyen’s 3D Secure 2 data-only flow covers Visa and Mastercard outside PSD2 SCA-regulated markets. Adyen sends shopper data to the scheme, which handles authentication with the issuer and includes its risk evaluation in the authorization message. The issuer decides whether to authorize. Shoppers receive no challenge and merchants receive no liability shift (2026-12-27, lines 19–36).

## Key takeaways

For Web, Android or iOS, configure native (recommended) or redirect 3DS2 and set the default dynamic 3D Secure rule to Prefer not for Authentication Engine routing. The engine considers issuer readiness and performance uplift. General risk-assessment fields are recommended (lines 27–30, 40–55).

To force data-only, POST /payments with 3DS2 fields and set additionalData.threeDS2DataOnly through Checkout API v68 or authenticationData.threeDSRequestData.dataOnly from v69 to true. The v72 test example quotes "true". Check resultCode for Authorised before reporting success (lines 59–69, 74–95, 114).

Visa DCAP discounts cover US and Canadian merchants’ customer-initiated card-not-present transactions. Send shopperIP, all billingAddress fields and deviceFingerprint, plus shopperEmail in the US or shopperEmail or telephoneNumber in Canada. Avoid empty or placeholder data. Missing required data loses the discount and repeated omissions risk removal. Blanket routing can lower authorization rates (lines 125–144). Testing is Mastercard-only (lines 146–152).

> [!warning] Contradiction
> Conflict in the 2026-09-15 guide over Canadian DCAP eligibility is resolved in the 2026-12-27 guide. The September requirements listed both countries, while the eligibility section said US only with Canadian expansion planned for October 2026 (2026-09-15, lines 26, 125). December lists both countries in both places (2026-12-27, lines 28, 128). Neither capture confirms the actual rollout date. September required shopperEmail across its DCAP field list (2026-09-15, lines 133–140). December makes telephoneNumber optional in the US, where shopperEmail remains required, and permits either field in Canada. The other required data and consequences of incomplete submissions remain unchanged (2026-12-27, lines 136–144).
>
> September directed merchants forcing data-only and API-only integrations using Adyen’s 3DS2 component to send additionalData.threeDS2DataOnly where the flow was possible, including in its v72 example. The earlier summary overstated this as applying to every API-only integration (2026-09-15, lines 57–64, 69, 86–93). December addresses intentional forcing, retains that path through v68 and specifies authenticationData.threeDSRequestData.dataOnly from v69. The v72 example changes from Boolean true on the old path to the string "true" on the new path. December also spells out the full paths for the unchanged version-specific shopper-experience recommendations (2026-12-27, lines 59–69, 74, 91–96). This does not establish removal of API-only support, runtime type acceptance or universal eligibility. Engine routing, no challenge, no liability shift and the Authorised response check remain unchanged (2026-09-15, lines 27–42, 111 and 2026-12-27, lines 29–44, 114).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] webpage snapshot describes a [[adyen-3d-secure|3D Secure 2]] data-only flow for Visa and Mastercard. Instead of sending an ordinary merchant authentication request, Adyen sends shopper data to the card scheme; the scheme handles the authentication request with the issuer and includes its risk evaluation in the authorization message for the issuer's decision. The guide positions the flow outside PSD2 SCA-regulated markets.

The flow does not present the shopper with a 3DS2 challenge and does not provide liability shift. The snapshot is implementation guidance, not proof of current merchant, market, scheme, transaction or issuer eligibility, successful authentication or authorization, interchange qualification, or production enablement.

### Key takeaways · 2026-09-15

- The documented prerequisite is a 3D Secure 2 integration for Web, Android, or iOS; Adyen recommends native 3DS2. For Authentication Engine routing, the guide says to configure native or redirect 3DS2 and set the default dynamic 3D Secure rule to **Prefer not**.
- For native or redirect integrations, the guide says the Authentication Engine decides whether to trigger data-only based on issuer readiness and performance uplift. This describes routing logic, not a guarantee that any transaction will use data-only or be authorized.
- An API-only integration, or a merchant intentionally forcing the flow, sends `additionalData.threeDS2DataOnly: true` in `/payments`; the guide limits that effect to transactions where data-only is possible. It recommends `allow3DS2: true` through Checkout API v68 and `nativeThreeDS: preferred` from v69.
- The general optimization list recommends shopper, address, holder-name and phone data. Visa DCAP has a stricter documented qualification list: `shopperIP`, `shopperEmail`, every billing-address field, and `deviceFingerprint`; empty, placeholder, missing or repeatedly incomplete data can lose the discount or lead to program removal.
- The DCAP section limits incentives to customer-initiated card-not-present Visa transactions and excludes merchant-initiated and in-person transactions. Adyen warns against applying data-only to every transaction because it can lower authorization rates with some issuers.

> [!warning] DCAP geography and snapshot timing
> The requirements table says DCAP applies to US and Canadian merchants, but the dedicated eligibility section says it was US-only and planned to expand to Canada in October 2026. Treat Canadian availability as unresolved within this 2026-09-15 snapshot and verify current eligibility rather than inferring that the planned expansion occurred.

### Detail locators · 2026-09-15

- **Purpose and scheme/issuer roles:** raw lines 17-19.
- **Integration, market and Authentication Engine setup requirements:** raw lines 21-28.
- **Scheme routing, authorization-message risk data, no challenge, and no liability shift:** raw lines 30-34.
- **Authentication Engine selection and recommended risk-assessment fields:** raw lines 36-55.
- **Forced data-only request and Checkout API-version settings:** raw lines 57-64.
- **Example request and response:** raw lines 66-120; examples do not establish a universal request contract or outcome.
- **Visa DCAP eligibility, exclusions, purpose, routing warning, required data and consequences:** raw lines 122-140.
- **Mastercard-only test availability and test card:** raw lines 142-148.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-3d-secure]]
- [[source-adyen-docs-online-payments-3d-secure]] — high-level 3DS2 purpose, integration routes and flow shapes

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/data-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/data-only/2026-09-15|Adyen Docs — Data-only flow (2026-09-15)]]
