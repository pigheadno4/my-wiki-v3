---
title: "PayPal embedded integration for platforms"
type: concept
category: technology
tags: [paypal, embedded-integration]
---

## PayPal embedded integration for platforms

The December [[source-paypal-portal-platforms-embedded-integration-overview|embedded integration overview]] limits eligibility to US partners. Platforms can present merchant onboarding within their own experience. The [[source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow|Partner SDK guide]] says the `onComplete()` callback can run even when PayPal denies provisioning. Check the merchant’s status before treating onboarding as approved. The [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services|merchant services guide]] labels that part of the integration as beta. See [[paypal-platforms]] for checkout.

## Sources

- [[source-paypal-portal-platforms-embedded-integration-accept-manage-payments]] - 2026-12-26 · Embedded integration payment operations for platforms, including Fastlane by default with Expanded Checkout and refund headers for tracking and merchant authentication
- [[source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow]] - 2026-12-26 · Partner SDK v1 embedded merchant onboarding guide covering completion even when provisioning is denied, server-side webhooks and polling for `ACTIVE` capabilities
- [[source-paypal-portal-platforms-embedded-integration-create-onboarding-credentials]] - 2026-12-26 · Partner SDK credentials for embedded merchant onboarding with a single-use referral URL and a nine-hour browser-safe client token generated server-side
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services]] - 2026-12-26 · Embedded integration merchant servicing guide (BETA) covering partner control of merchant role permissions, co-branded account access and embedded action widgets
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-build-action-widgets]] - 2026-12-26 · Partner SDK guide to embedding action widgets in an authenticated platform experience using the merchant’s spoke account payer ID and a PayPal Business sign-in pop-up
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-configure-rbac]] - 2026-12-26 · Embedded integration RBAC guide for configuring merchant component permissions with your account manager, including core money movement permissions enabled by default
- [[source-paypal-portal-platforms-embedded-integration-merchant-onboarding-flows]] - 2026-12-26 · Partner SDK embedded merchant onboarding flows, instant approval for verified existing business accounts, additional verification for unverified accounts and no webhook for rejected documents in the new merchant flow
- [[source-paypal-portal-platforms-embedded-integration-overview]] - 2026-12-26 · Embedded integration overview for US partners only, covering partner, merchant and PayPal roles in PayPal Complete Payments onboarding and verification
- [[source-paypal-portal-platforms-embedded-integration-reference]] - 2026-12-26 · Orders v2 soft descriptor precedence, 22-character limit and payment-type prefixes, plus Partner SDK theme token overrides
- [[source-paypal-portal-platforms-embedded-integration-set-up-partner-account]] - 2026-12-26 · Embedded merchant onboarding partner setup, PDMA inheritance and confirmed bank account requirements, with sandbox testing permitted before PayPal Complete Payments approval
- [[source-paypal-portal-platforms-embedded-integration-test-go-live]] - 2026-12-26 · Partner SDK v1 embedded onboarding guide covering case-sensitive sandbox CIP failure tests, live endpoint and credential changes, and required PayPal Business account approval for embedded integration
