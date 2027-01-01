---
title: "Adyen Customer Area User Roles"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/account/user-roles"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/user-roles/2026-12-27.md"
  - "adyen/docs/account/user-roles/2026-09-15.md"
tags: [adyen, customer-area, user-roles, access-control, permissions]
---

## Overview

Adyen’s 2026-12-27 catalog describes Customer Area user permissions. Users can have multiple roles assigned individually or through role groups. The initial admin receives common roles including Merchant admin and can create users (lines 19–23). The catalog does not establish anyone’s actual access or the outcome of an action.

## Key takeaways

Merchant user management lets users create and edit users and grant roles and account access they themselves hold. Managing merchant account groups requires company account access. Manage API credentials includes generating API keys. These human permissions are distinct from a credential’s own access (lines 53–69).

Merchant standard role is enabled by default. Disabling it prevents login. New Merchant admin users receive Merchant view PII by default. Accessing unmasked PII can affect PCI DSS compliance (lines 144–153).

The donation viewer and manager roles exclude payment information. Merchant financial includes payment analytics, payout viewing and financial reports. Managing the Reserve also requires Merchant admin (lines 77–78, 94–98).

Manage account holder capabilities requires Balance platform base role and permits enabling, disabling or requesting capabilities for an account holder. A request does not establish approval (line 243). Bank refunds for officially nonrefundable methods use an unlinked bank transfer. Direct debits can still incur chargebacks (line 291).

> [!warning] Contradiction
> Conflict in the documented scope of Manage terminals. On 2026-09-15, lines 158, 167 and 178–183 included ordering, returning and replacing terminals alongside merchant-level viewing and assignment. On 2026-12-27, lines 170, 179 and 190–191 describe viewing stores and viewing and assigning terminals at merchant level and suggest other roles for additional actions. The Merchant terminal order row now explicitly requires Merchant POS standard to order terminals (2026-09-15 line 174, 2026-12-27 line 186). Merchant POS Terminal Management Admin still includes ordering, returns and replacements (2026-09-15 lines 159–164, 2026-12-27 lines 171–176). The captures do not establish when or whether existing grants changed.
> 
> Compared with 2026-09-15 lines 43–55, the 2026-12-27 catalog adds Company Onboarding Admin, listed in the Management API as Fill out onboarding form for company. It permits viewing and updating the company onboarding form, creating merchant accounts and managing merchant and partner users. OAuth apps manage covers app permissions, creation and deactivation (lines 52, 59).
> 
> December separately lists View payout settings and View payout schedule alongside the existing Change payout schedule role. September already documented viewing payouts (2026-09-15 lines 82–88, 282, 2026-12-27 lines 86–94, 299). December adds Franchisee with CA access and Partner standard user, which permits viewing standard Customer Area sections. September already listed other partner roles (2026-09-15 lines 102–119, 194–207, 2026-12-27 lines 123–127, 210–223).
> 
> The 2026-12-27 Omnichannel payments entry adds Virtual Terminal configuration and use for MOTO payments (lines 202–208, compared with 2026-09-15 lines 185–194). The separate MOTO call-center token recharge permission remains (2026-09-15 lines 269–270, 2026-12-27 lines 286–287). Neither entry defines transaction authentication requirements or exemptions.
> 
> View Risk Reports still permits downloading and subscribing to risk reports. The newly listed View RevenueProtect reports also permits changing Dynamic 3D Secure settings and taking manual review actions (2026-09-15 lines 248–261, 2026-12-27 lines 264–278).

## Related

- [[adyen]] · [[adyen-api-access]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen page catalogs **Customer Area user roles** and the actions they permit across account, developer, finance, POS, platform, risk and transaction functions. It was captured 2026-09-15 with page metadata last modified 2024-12-09. It is a role reference, not evidence of a specific user's current assignments, account scope, or approval of a requested action.

> [!warning] Contradiction
> The separately reviewed Donation campaigns guide includes **Merchant financial** among its report roles, then says those roles give no access to other payment information. This role catalog instead grants Merchant financial broader payment-analytics, payout and financial-report access. Do not treat Merchant financial as donation-only; the two snapshot statements conflict. Verify the actual role grants and account scope before assigning access. [[source-adyen-docs-reporting-donation-campaigns]]

### Key takeaways · 2026-09-15

- A user can have multiple Customer Area roles, assigned individually or through **role groups**. The initial admin user has common roles including **Merchant admin** and can create other users. **Merchant user management** can create/edit users and grant only roles and account access that the managing user already has. Role assignment, account access and actual action outcome remain distinct.
- Customer Area user roles are not API-credential roles. The **Manage API credentials** user role permits management of credentials, including generating an API key; the resulting API credential has its own permissions and account scope. **Manage test cards** permits viewing, creating and deleting test cards; **Merchant technical integrator** covers webhooks and API URLs. Use the separate API-credential source for request authentication and credential-level access.
- Some catalog entries have additional access or paired-role conditions: **Manage Merchant Account Groups role** requires company-account access; examples in POS and Platforms require **View Payments** or **Balance platform base role**. **Merchant standard role** is enabled by default and controls Customer Area login; disabling it prevents login. Check the specific role's row before granting or assuming access.
- The catalog distinguishes viewing from changing sensitive data and money movement. **Merchant View PII** exposes sensitive shopper data and the page warns unmasked PII can affect PCI DSS compliance level. **View key payments data** excludes shopper/risk/technical detail, while **View Payments** includes them. Finance, payout, refund, capture and other transaction powers are separate named roles; a login role alone does not imply them.
- Entries such as **Change payment methods**, **Merchant additional merchant accounts**, **Merchant access manage** and **Manage account holder capabilities** sometimes grant the ability to **request** access, a method, account or capability. A request role does not itself establish that Adyen or another administrator approved the request or enabled the resource. This page does not provide a universal restricted-role approval workflow.

### Detail locators · 2026-09-15

- Opening paragraphs and `## Manage user roles` — user roles, individual versus role-group assignment, initial admin and category index.
- `## Account` / `## Developer` — account-group/company-access condition, user-management grant boundary, API-credential/test-card/webhook role distinctions.
- `## General` — Merchant admin, PII and PCI warning, report roles and Customer Area login role.
- `## In-person payments (POS)`, `## Platforms`, `## Transactions` — examples of paired-role prerequisites, account-holder and money-movement powers, plus view-only versus action roles.
- `## Partners` and specific request-role rows — requests for access or resources rather than proof of approval.

### Related · 2026-09-15

- Company: [[adyen]]
- Separate API credential access route: [[adyen-api-access]]
- API credential role reference: [[source-adyen-docs-development-resources-api-credentials-roles]]

## Raw Sources

- [[raw/adyen/docs/account/user-roles/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/user-roles/2026-09-15|2026-09-15 Adyen Customer Area user-role catalog]]
