---
title: "Braintree 3D Secure"
type: concept
category: technology
tags: [braintree, 3d-secure, card-authentication, sca, liability-shift]
---

## Braintree 3D Secure

Braintree's collected guide describes 3D Secure as an additional authentication step for online credit- and debit-card purchases. During checkout, Braintree performs a lookup; for an enrolled cardholder, the issuing bank decides whether supplied cardholder and device data is sufficient or whether the Braintree SDK must present an issuer-provided dialog or iframe for additional authentication. This is an authentication flow, not evidence that the payment was authorized, processor-approved, or accepted by a gateway fraud rule. [[source-braintree-fraud-tools-3d-secure]]

## Compatibility and enrollment

> [!warning] Historical Secure Remote Commerce compatibility
> [[source-braintree-payment-methods-secure-remote-commerce]] records the January 20, 2026 end of Visa Click to Pay support. The December 26 notice says attempted transactions return a payment method not supported error and risk a decline. The older compatibility list below is historical.

The earlier guide limited compatibility to credit-card, debit-card and Secure Remote Commerce transactions. It says support covers most merchants in the US, Canada, Europe, Australia and Asia Pacific, while production accounts outside the EEA are not enrolled automatically and only certain configurations are compatible. To start supporting 3DS, it directs merchants to the developer docs and then to contact Braintree to enroll. Treat those collected statements as page-scoped routes, not proof of an individual merchant's current eligibility or enrollment.

## Liability boundary

In certain cases, 3DS can shift fraud-chargeback liability to the customer's bank, based on transaction status. The guide warns that not every 3DS transaction receives a liability shift, and that a shift does not always trigger automatic representation; the merchant must still monitor chargebacks and complete required actions. Do not treat 3DS authentication as a guarantee of chargeback protection or as a replacement for gateway fraud decisioning.

## Exact-commit GraphQL additions at `9f76e60`

The schema adds optional `PerformThreeDSecureLookupInput.deviceId`, a stable identifier across 3DS transactions for the same device, documented as usable for DCAP eligibility. It remains separate from `dfReferenceId`, which correlates previously collected CardinalCommerce device data. The field alone does not establish eligibility or native/browser SDK forwarding. [[source-github-graphql-api]]

`ThreeDSecureAuthenticationStatus` adds `SKIPPED_DUE_TO_SMART_AUTHENTICATION` and formally deprecates `SKIPPED_DUE_TO_ADAPTIVE_AUTHENTICATION` in favor of it. The changelog announces this on 2026-10-20, while the deprecation description says since 2026-10-01: retain both dates with their meanings, not as proof of an exact production rollout date. Handle old/new enum values and keep skip status separate from successful authentication, liability shift and payment authorization. Existing deprecations of flattened `ThreeDSecureDetails` fields only gain dated descriptions in this comparison; their nested `authentication` replacements are not new APIs. [[changelog-github-graphql-api]]

## Web SDK preview at 4.0.0-alpha.0

The pinned alpha uses 3DS2 only. Replace the version/bootstrap selection with `challengeDisplay` (default modal or `inline-iframe`). The lookup and authentication iframe events now pass one payload: use `payload.data` or `payload.element` respectively, then call `payload.next()` to continue. Read `threeDSecureInfo.liabilityShifted` and `threeDSecureInfo.liabilityShiftPossible`, not the old top-level flags. A stale property read can silently return `undefined`; the nested output coerces missing flags to false. Keep the stable `3.148.0` integration separate. [[braintree-web-sdk]] [[source-github-braintree-web]]

## Website Sources

- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-javascript-v3]] - 2026-12-26 · JavaScript v3 3DS integration with Hosted Fields (SDK 3.92.0 or higher) and server-side GraphQL lookup requiring device data and potentially consuming the payment method
- [[source-braintree-docs-guides-3d-secure-3ri-android-v5]] - 2026-12-26 · Android v5 initial 3DS setup and merchant-initiated authentication via Java SDK 3.35+, .NET SDK 5.26.0+ or GraphQL, with recurring 3RI limited to Mastercard
- [[source-braintree-docs-guides-3d-secure-3ri-javascript-v3]] - 2026-12-26 · JavaScript v3 customer authentication and subsequent 3RI via Java SDK 3.35+, .NET SDK 5.26.0+ or GraphQL only, with MasterCard-only recurring 3RI and CAVV reuse restrictions
- [[source-braintree-docs-guides-3d-secure-applying-3ds-to-transactions-and-verifications-node]] - 2026-12-26 · Node.js 3DS sales, verifications and recurring payments, including the authentication ID required with a CVV-only nonce and bypass and skip statuses that do not trigger rejection when 3DS is required
- [[source-braintree-docs-guides-3d-secure-authentication-insight-android-v5]] - 2026-12-26 · Android v5 Authentication Insight guide for card tokenization and vaulted payment methods, including when `psd2` requires 3D Secure for the supplied nonce and merchant account
- [[source-braintree-docs-guides-3d-secure-authentication-insight-javascript-v3]] - 2026-12-26 · JavaScript v3 Authentication Insight guide for requesting SCA scope during Hosted Fields tokenization or server-side nonce creation for vaulted methods and identifying when `psd2` requires 3D Secure for the nonce and merchant account
- [[source-braintree-docs-guides-3d-secure-onboarding]] - 2026-12-26 · 3D Secure onboarding guide covering automatic sandbox enablement for all merchants, nonautomatic production enablement without regional qualification, eligibility checks and setup confirmation
- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5]] - 2026-12-26 · Android v5 3DS integration guide covering client challenge handling and server GraphQL lookup that requires device data and may consume the payment method
- [[source-braintree-docs-guides-3d-secure-step-by-step-integration-ios-v7]] - 2026-12-26 · iOS v7 3DS integration with required `onLookupComplete` and `next()` to continue, mandatory server lookup device data and CocoaPods migration for updates beyond 7.13.1
- [[source-braintree-docs-guides-3d-secure-testing-node]] - 2026-12-26 · Node.js 3DS sandbox guide covering test cards by brand, lookup and challenge outcomes, soft decline simulation and the required `dataOnlyRequested` flag for Mastercard data-only success

- [[source-braintree-articles-br-transactions-three-d-secure-processing-requirements]] - Brazil article snapshot fetched 2026-09-16 (page metadata updated 2025-04-02) for card-brand-qualified debit-card 3DS processing guidance; not a general mandate, liability-shift, current-policy, merchant-eligibility or sibling-account claim
- [[source-braintree-3d-secure-advanced-options-android-v5]] - 2026-12-26 · Android v5 advanced 3DS guide covering issuer challenge requests, client liability flags, eligible Google Pay cards, SCA exemptions and data-only verification
- [[source-braintree-3d-secure-overview]] - 2026-12-26 · Unversioned Braintree 3DS and SCA overview covering checkout options, authentication handoff and conditional liability shift
- [[source-braintree-3d-secure-advanced-options-javascript-v3]] - 2026-12-26 · JavaScript v3 guide to 3DS liability, vaulted cards, eligible Google Pay cards, SCA exemptions and data-only verification
- [[source-braintree-3d-secure-rules-manager-android-v5]] - Android v5-routed Rules Manager guide for Control Panel ruleset policy, `verifyCard()` evaluation and Android custom-field handoff; 3DS authentication remains distinct from payment authorization, capture and settlement
- [[source-braintree-3d-secure-advanced-options-ios-v7]] - 2026-12-26 · iOS v7 3D Secure advanced options for liability shifts, vaulted cards, challenge requests, Brazilian combo cards, SCA exemptions and data-only eligibility
- [[source-braintree-3d-secure-rules-manager-javascript-v3]] - JavaScript v3-routed Rules Manager guide for Control Panel rulesets evaluated during `verifyCard()`, including client-parameter overrides, action and liability-shift limits, and custom-field matching

- [[source-braintree-fraud-tools-3d-secure]] - authentication purpose and checkout flow, compatibility and enrollment boundaries, and conditional liability-shift warning
