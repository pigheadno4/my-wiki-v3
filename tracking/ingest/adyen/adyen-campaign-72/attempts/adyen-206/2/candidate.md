---
title: "Adyen API Credential Roles"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/development-resources/api-credentials/roles"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/development-resources/api-credentials/roles/2026-12-27.md"
  - "adyen/docs/development-resources/api-credentials/roles/2026-09-15.md"
tags: [adyen, api-credentials, roles, access-control]
---

## Overview

Adyen’s 2026-12-27 guide lists frequently used payment and Management API roles. The company ws credential receives default roles at company account creation. You can assign roles it holds to other credentials in the company through Customer Area or Management API. Contact Adyen Support for roles it lacks (lines 19–27, 44–46).

## Key takeaways

Disabling Merchant PAL webservice prevents that credential from processing transactions. Merchant Recurring is marked as a default for saving and reusing shopper payment details. API tokenise payment details covers Checkout API token creation via POST /storedPaymentMethods, listing and deletion. Store payout detail saves recipient details for later Payout API use without granting payout submission or confirmation. Neither of these last two roles is marked as a default (lines 31–35).

Checkout encrypted cardholder data requires PCI DSS assessment under SAQ A. Raw card payment requests require SAQ D assessment. Check the service provider requirements if a provider has access to shoppers’ cardholder data. Contact Support to enable API PCI Payments for raw card payment requests. Contact Support to enable API Payment RefundWithData for unreferenced refunds (lines 37–39).

Management API permissions vary by resource and operation (lines 50–68). Line 53 lists deletion of accessible API credentials, conflicting with the API Access concept’s statement that credentials cannot be deleted. The guide leaves this unresolved.

> [!warning] Contradiction
> Conflict with the API Access concept persists across both captures. The 2026-09-15 guide (line 51) and the 2026-12-27 guide (line 53) both list deletion of accessible API credentials, while the concept says credentials cannot be deleted. Neither capture resolves actual deletion behavior. The 2026-09-15 payment table went directly from Merchant Recurring to Data Protection API (lines 33–34). The 2026-12-27 table retains both default markers and adds API tokenise payment details for Checkout token creation, listing and deletion, and Store payout detail for saving recipient details without permission to submit or confirm payouts (lines 33–36). Neither addition is marked as a default. The additions establish no rollout date or actual grant. Company delegation, Support instructions, the Merchant PAL consequence, PCI assessments and Management API permissions remain unchanged (2026-09-15 lines 19–23, 31–37, 48–66 and 2026-12-27 lines 19–23, 31–39, 50–68).

## Related

- [[adyen]] · [[adyen-api-access]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This unversioned Adyen documentation snapshot explains how roles govern what an API credential is allowed to do. It describes the company web-service credential as the source of roles that can be assigned to other company credentials and provides tables of frequently used payment and Management API roles.

### Key takeaways · 2026-09-15

- Roles express the actions an API credential is permitted to perform.
- The company `ws` credential starts with a set of default roles, marked in the page's tables. Roles held by that credential can be assigned to other credentials in the company through Customer Area or Management API; obtaining a role the company credential does not have requires contacting Adyen Support.
- The payment-role table is a selected catalog, not a complete role inventory. It maps roles to purposes including general transaction processing, Checkout API access, tokenization, encrypted card data, raw card data, unreferenced refunds, terminal assignment, Cloud Device API, and mobile POS SDK downloads.
- Disabling the Merchant PAL webservice role prevents that credential from processing transactions. The encrypted-cardholder-data and raw-card-data roles carry different PCI DSS assessment statements; enabling the API PCI Payments role also requires Adyen Support.
- The Management API table is likewise limited to frequently used roles and distinguishes read from read-and-write access for account, store, credential, certificate, user, webhook, payment-method, terminal, and split-configuration operations. Consult the raw table for exact role names, default markers, and action scope.

> [!warning] Evidence boundary
> This snapshot documents role purpose and assignment paths; it does not prove that a role is currently available to a particular account, that a credential has been granted it, that PCI DSS obligations have been satisfied, or that any API request or payment succeeded.

### Detail locators · 2026-09-15

- Credential-role purpose, company `ws` defaults, delegation paths, and Support escalation: `# Roles`, lines 17–23.
- Frequently used payment roles, default markers, purposes, transaction effect, PCI DSS qualifications, and Support-gated roles: `## Roles for payments`, lines 25–40.
- Frequently used Management API roles and their read/read-write operation scopes: `## Management API roles`, lines 42–66.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-api-access]]

## Raw Sources

- [[raw/adyen/docs/development-resources/api-credentials/roles/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/development-resources/api-credentials/roles/2026-09-15|Adyen API credential roles (2026-09-15)]] — complete collected role overview and frequently used payment and Management API role tables
