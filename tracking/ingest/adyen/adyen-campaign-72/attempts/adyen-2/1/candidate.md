---
title: "Adyen unified Customer Area migration from Balance Platform Customer Area"
type: source
date_ingested: 2026-10-22
original_format: webpage
canonical_url: "https://docs.adyen.com/about-our-customer-area"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/about-our-customer-area/2026-12-27.md"
  - "adyen/docs/about-our-customer-area/2026-09-15.md"
tags: [adyen, customer-area, balance-platform, migration, user-access]
---

## Overview

Adyen’s 2026-12-27 guide describes the transition from Balance Platform Customer Area (BPCA) to the unified Customer Area for journeys including Issuing and Financial Products. It gives a Q3 2025 start and a February 28, 2026 BPCA access deadline. The timeline remains indicative and does not confirm completion (lines 19–23, 50–56, 105–107).

## Key takeaways

Users without a Customer Area account are prompted in BPCA to create a password and register an MFA device separately for TEST and LIVE. The timeline excludes existing Customer Area users and BPCA users with duplicate email addresses. Existing users should ask their admin for missing roles. The verification email can be sent once. Ask an admin for a replacement if lost, deleted or expired after two weeks (lines 39–61, 143–155).

Access is at company or merchant level. Balance platform admins should have full company access when their post-transition accounts include every merchant account in the company. Developers without existing admin permissions need an admin update for company-level Webhooks and API credentials access (lines 109–115, 157–176).

Replace BPCA deep links before deprecation breaks them. Use a merchant account belonging to the balance platform where the entity was created. TEST and LIVE examples differ (lines 190–220).

> [!info] Documentation changes
> The 2026-09-15 guide explained how an admin with Merchant admin or Merchant user management could copy missing merchant account access and roles for a user active in both systems, limited to access the admin held. Matching access disabled copying, company-level users skipped merchant selection, and the admin reviewed and confirmed the selection (lines 178–196). On 2026-12-27 the guide goes directly from role qualifications to data visibility (lines 175–180). It no longer documents that procedure. The omission establishes neither withdrawal nor continued availability of the feature. Setup, indicative dates, navigation and role mappings remain unchanged (both captures, lines 37–176), as do the API, deep-link and partner-user instructions (2026-09-15 lines 206–244 and 2026-12-27 lines 186–224).

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] migration guide describes replacing Balance Platform Customer Area (BPCA) with unified Customer Area for Issuing and Financial Products journeys. It says transition starts in Q3 2025, gives a February 28, 2026 BPCA-access deadline, and describes staged TEST/LIVE user setup and navigation/role changes. Its timeline is expressly indicative and subject to change; this snapshot does not prove the transition's present completion or an individual user's access. See [[adyen-customer-area-iam]].

### Key takeaways · 2026-09-15

- **User setup and dated stages:** Users without a Customer Area account are prompted from BPCA to create a password and register MFA separately for TEST and LIVE; existing Customer Area account holders need no setup but may need an admin to assign missing feature roles. The page lists TEST setup from September 1, 2025, LIVE setup from September 8, new-user creation disabled in both BPCA environments on October 9, and BPCA access ending in February 2026. It also says existing Customer Area users and BPCA users with duplicate emails are unaffected. These are the page's dated plans, not observed live-state checks. See pinned raw lines 37–107.
- **Account and menu scope:** Customer Area access is at company-account or merchant-account level, with users managed there. The navigation table moves transfers, issuing functions, API credentials/webhooks and Balance Platform reports into different Customer Area sections; the table does not yet determine the Customer Area destination for `Score > Risk rules`. Stage 2 says users have the same functionality 'as described in Stage 2', a self-reference, so use the specific menu/role rows rather than inferring a complete feature parity guarantee. See pinned raw lines 83–90 and 109–141.
- **Roles and copy access:** The guide maps BPCA roles to Customer Area role bundles. Users with the Balance platform admin role should have full company-account access when the merchant accounts available to them after transition include all merchant accounts in the company; a Developer without prior admin permissions initially has merchant-level API credentials/webhooks only, requiring admin action for company-level access. An admin with Merchant admin or Merchant user management may copy a user's missing merchant-account access and roles, but can assign only roles/accounts the admin themselves can access; users already holding company-level access skip the merchant-account selection. The copy flow has a review/Confirm step. See pinned raw lines 157–196.
- **Login, links and API boundary:** New password/MFA setup applies separately to TEST and LIVE. A setup verification email is described as once-sendable, with a two-week expiration and admin reissue path. BPCA deep links stop working after deprecation; Customer Area links must select a merchant account belonging to the balance platform that created the target entity, and the page gives distinct TEST/LIVE URL examples. It says API integrations remain functional and unchanged, which concerns the UI migration and does not itself grant API credentials, role access, or payment/funds-movement authority. See pinned raw lines 143–155 and 198–240.

### Detail locators · 2026-09-15

- Migration rationale and staged TEST/LIVE timeline with subject-to-change caveat: pinned raw lines 15–107.
- Account-level access and navigation changes: pinned raw lines 109–141.
- Verification, mapped roles and scoped copy-access steps: pinned raw lines 143–196.
- Data, downtime, API and deep-link statements plus partner-user route: pinned raw lines 198–252.

### Related · 2026-09-15

- [[adyen-customer-area-iam]] — Customer Area user and role context.
- [[source-adyen-docs-account-users]] — separate user-management rules.
- [[source-adyen-docs-account-users-partner-users]] — third-party integrator access route.

## Raw Sources

- [[raw/adyen/docs/about-our-customer-area/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/about-our-customer-area/2026-09-15|Unified Customer Area migration guide, captured 2026-09-15]]
