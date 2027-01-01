---
title: "PayPal REST migration, environments, integration security and troubleshooting"
type: concept
category: technology
tags: [paypal, developer-integration]
---

## PayPal REST migration, environments, integration security and troubleshooting

Consult the separate Orders v1 and Payments v1 migration guides below when upgrading a server integration. Use these guides to separate sandbox testing from production setup and to diagnose REST errors. For security requirements, follow the information security guide below. For browser support, see [[paypal-web-sdk]].

## Sources

### December 2026 developer portal guides

- [[source-paypal-portal-api-rest-integration]] - 2026-12-26 · PayPal server-side REST integration guide for agent-initiated Commerce Cart and buyer-initiated Orders v2 checkout, with Orders v1 migration to Orders v2 and deprecated Payments v1 migration to both Orders v2 and Payments v2
- [[source-paypal-portal-api-rest-integration-orders-api-v1-v2-migration]] - 2026-12-26 · PayPal Orders REST API v1 to v2 migration guide covering intent-based capture or authorization, cancellation redesign, verified webhooks replacing IPN and PayPal Complete Payments Platform approval for platform fees and disbursement mode
- [[source-paypal-portal-api-rest-integration-payments-api-v1-v2-migration]] - 2026-12-26 · Server-side migration from deprecated PayPal Payments v1 to Orders v2 and Payments v2, including Transaction Search for List Payments and mandatory Account Manager enablement for limited-release AS2 order intent

### Earlier entries

- [[source-paypal-portal-api-rest-production]] - 2026-12-26 · PayPal sandbox-to-live guide covering live credentials and registration, Merchant API calls permitted upon registration subject to reviewer questions, and Mass Pay allowlisting before launch
- [[source-paypal-portal-api-rest-troubleshooting-rest-unprocessable-entity]] - 2026-12-26 · REST `UNPROCESSABLE_ENTITY` troubleshooting by API, including Orders v2 PATCH field-state checks and `PAYER_CANNOT_PAY` escalation for unexpectedly high volume
- [[source-paypal-portal-api-rest-troubleshooting-rest-validation-error]] - 2026-12-26 · REST validation troubleshooting for Orders v2 `INVALID_REQUEST` issue codes, with general checks for Orders v2 responses without a specific code and Payments v1 `VALIDATION_ERROR`
- [[source-paypal-portal-reference-guidelines-info-security-guidelines]] - 2026-12-26 · PayPal integration security guidelines covering TLS 1.2 or higher for HTTPS, the WebView prohibition for PayPal pages and express user consent for no-login pre-approvals
- [[source-paypal-portal-sandbox-testing-accounts]] - 2026-12-26 · PayPal sandbox account guide covering buyer and seller setup, duplication, linking to one developer account at a time and deletion that preserves transactions and notifications
