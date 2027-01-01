---
title: "Adyen Platforms legal entity management resources"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/account-structure-resources/legal-entity-management"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/account-structure-resources/legal-entity-management/2026-12-27.md"
  - "adyen/docs/platforms/account-structure-resources/legal-entity-management/2026-09-15.md"
tags: [adyen, platforms, legal-entities, verification]
---

## Overview

Adyen must verify platform users before the platform can process payments, pay out their funds or offer them financial products. The platform must create legal entities, transfer instruments, supporting documents and business lines to supply verification information. It can manage these resources through the Legal Entity Management API. Creating them does not establish verification approval (2026-12-27, lines 19–32).

## Key takeaways

A business line can serve multiple stores, and a store can have multiple business lines. To associate a business line with a store, the platform must ensure that the business line belongs to the same legal entity as the merchant account and has service set to paymentProcessing. Adyen uses service, industryCode and salesChannels to determine payment method eligibility for the user's store (2026-12-27, lines 38–42).

When the platform updates a business line, existing payment methods retain their original settings. Adyen applies the updated data only to methods the platform adds afterward. An update can also affect the account holder's receivePayments capability. If it is no longer allowed, the user cannot accept payments with the methods in associated stores, even if their settings remain unchanged (2026-12-27, lines 44–46).

> [!info] Documentation changes
> Both 2026-09-15 and 2026-12-27 require Adyen to verify platform users and the platform to create the same four resource types. Both describe the business line as recording industry and source of funds and identify the Legal Entity Management API as a management option (lines 19–32 in each capture). The 2026-09-15 guide went from the diagram to related guides (lines 34–39). The 2026-12-27 guide adds store association requirements and payment method eligibility criteria (lines 36–42). It also explains that updated business line data applies only to subsequently added methods, while loss of the account holder's allowed receivePayments capability prevents the user from accepting payments in associated stores (lines 44–46). The addition does not establish when these rules took effect.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen for Platforms orientation page identifies the **Legal Entity Management (LEM) resources** created to provide information for verification of platform users before payment processing, payout of their funds or financial-product offerings. It names legal entities, transfer instruments, supporting documents and business lines, and routes to the LEM API and separate onboarding, account-holder and balance-account guides. Resource creation and the diagram are not proof that a particular user passed verification, holds an allowed capability, can process a payment, received a payout or is merchant of record. See [[adyen]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- A **legal entity** carries user information such as legal name, address and tax data for verification checks. A **business line** records the user's industry and source of funds. Neither is the account holder API resource or a balance account, and this brief page does not state a universal one-to-one mapping among them.
- A **transfer instrument** is described here as the user's verified bank account for receiving payouts; a **supporting document** helps Adyen verify information about a legal entity or transfer instrument. That type description does not establish that any named bank account or document has passed review, that funds were sent, or that a bank received them.
- The page says these resources are created for platform users and can be managed with the **Legal Entity Management API**. Its linked verification-requirements URL is under the Issuing path; this is navigation, not evidence that every platform user has issuing or other optional products. The diagram asset is an account-structure illustration, not a transaction or legal-role determination.
- The page links separate onboarding steps, legal-entity, account-holder and balance-account management guides. Those linked guides own operation details, roles, version/country rules and status consequences; none is established by this 39-line orientation page alone.

### Detail locators · 2026-09-15

- Verification purpose and prerequisite framing: pinned raw lines 15–21.
- Four LEM resource descriptions and API/diagram route: pinned raw lines 23–34.
- Separate onboarding/account-holder/balance-account guides: pinned raw lines 36–39.

### Related · 2026-09-15

- [[adyen-platforms]] — provider hub for the wider platform resource and payment-flow model.
- [[source-adyen-docs-platforms-account-structure-resources]] — broader current-Platforms account-resource map, separate from this LEM-specific orientation.

## Raw Sources

- [[raw/adyen/docs/platforms/account-structure-resources/legal-entity-management/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/account-structure-resources/legal-entity-management/2026-09-15|Adyen Legal entity management resources, captured 2026-09-15]]
