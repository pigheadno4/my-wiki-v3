---
title: "Adyen Online Payments Go-Live Checklist"
type: source
date_ingested: 2026-10-13
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/go-live-checklist"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/go-live-checklist/2026-12-27.md"
  - "adyen/docs/online-payments/go-live-checklist/2026-09-15.md"
tags: [adyen, online-payments, go-live, live-environment, testing, webhooks]
---

## Overview

After applying for and gaining access to a live Adyen account, the merchant must configure the live Customer Area. Test settings do not transfer automatically. Before accepting shopper payments, test the integration with real payments, which incur fees (December 27, lines 17–29, 137–142).

## Key takeaways

Configure account access, offered payment methods and shopper statement text. Supply payout bank details if omitted from the application and set up reconciliation reports. A Reserve is optional (lines 31–69).

Review risk controls and PCI DSS completion. Support 3D Secure for applicable SCA rules. Mastercard enrollment can take up to 12 hours. Web Drop-in and Components users can consult WCAG 2.2 Level AA conformance information. Test accessibility if you customized checkout or built your own payment UI with Adyen’s API (lines 71–98).

Use a live API key, required permissions and live endpoints. Configure live webhooks and any enabled additionalData separately for responses and webhooks. Acknowledge events with a successful HTTP status and verify event coverage (lines 100–122).

Test on physical iOS and Android devices in a secure context. Use HTTPS for custom domains. Check success for each offered method, refusals, refunds and applicable capture, redirect, 3D Secure and tokenization scenarios. A strict CSP can block native 3D Secure 2 challenges. Adyen offers redirect as an alternative if you leave the policy unchanged (lines 124–175).

> [!info] Documentation changes
> On 2026-09-15, lines 17–27 said test setup was not copied to live and directed merchants to configure live settings before real-payment testing. On 2026-12-27, lines 17–29 explicitly place setup after application and access and clarify that copying is not automatic. The checklist does not establish that a particular merchant has approval or access. The 2026-09-15 compliance section went from SCA support directly to 3D Secure enrollment (lines 85–91). On 2026-12-27, lines 87–95 add WCAG 2.2 Level AA information for Web Drop-in and Components and direct merchants to test customized checkout or their own API-built payment UI. This does not certify a merchant’s implementation. The payment-method illustration and instruction to add the methods the merchant wants to offer remain unchanged in substance (2026-09-15, lines 42–49 and 2026-12-27, lines 44–51). Both versions retain fee-bearing tests and conditional capture and tokenization checks (2026-09-15, lines 133–144, 163–171 and 2026-12-27, lines 137–148, 167–175).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen checklist guides an online-payments merchant through live Customer Area setup and end-to-end checks before accepting live shopper payments. Test Customer Area configuration is not copied to live; account, finance, risk/compliance, API communication, and webhooks each need live configuration. The related [[source-adyen-docs-online-payments-integration-checklist|integration checklist]] places approval of the live-account application before this go-live stage.

### Key takeaways · 2026-09-15

- Configure live account structure, user access, offered payment methods, and shopper statement details. For finance, provide bank-account details for payouts **from Adyen to the merchant**, review payout settings, and set up reconciliation reporting. A Reserve is presented as optional.
- Review the live risk profile and risk-related notifications, protect against card testing, confirm PCI DSS work, and support 3D Secure where SCA or local rules require it. The page cautions that Mastercard 3D Secure enrollment may take up to 12 hours after live Customer Area activation, so immediate 3DS availability should not be assumed.
- Before live API calls, generate a live API key, check the live credential's permissions, use live endpoints, and reconfigure optional response `additionalData`. Set up live webhooks and any webhook `additionalData`; acknowledge events with a successful HTTP status and check that required event types arrive.
- The final testing section calls for real payment details across the supported lifecycle, including success, refusal, fraud-triggered refusal, refund and partial refund, and conditionally capture/cancel/partial-capture, redirects, 3D Secure, and tokenization. Real-detail payments incur fees. Test on physical iOS and Android devices for touch behavior and in a secure browser context; for custom domains the guide calls for HTTPS. A strict CSP can block native 3DS2 challenges unless needed URLs are allowed; the guide says Adyen does not maintain a complete URL list and suggests redirect 3DS if CSP is not adjusted.
- This page is a readiness checklist, not evidence that a merchant has live-account approval, configured settings, completed real-payment tests, or achieved an authorization, payout, or settlement result.

### Detail locators · 2026-09-15

- Opening and `## Account` (raw lines 15–49): separate live settings, account structure/users, payment methods, and statement text.
- `## Finance` (raw lines 51–67): merchant payout bank details, payout settings, reconciliation reports, and optional Reserve.
- `## Risk and compliance` (raw lines 69–94): risk profile, PCI DSS, card testing, SCA/3DS support, and Mastercard enrollment timing.
- `## API communication` and `## Webhooks` (raw lines 96–118): live key, permissions, endpoint and additional-data settings, webhook setup/acknowledgment, and event coverage.
- `## End-to-end testing` (raw lines 120–171): physical-device and secure-context conditions, fee warning, real payment cases, and conditional capture, redirect, 3DS/CSP, and tokenization scenarios.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-online-payments]]
- Prior approval route: [[source-adyen-docs-online-payments-integration-checklist]]

## Raw Sources

- [[raw/adyen/docs/online-payments/go-live-checklist/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/go-live-checklist/2026-09-15|2026-09-15 Adyen online-payments go-live checklist]]
