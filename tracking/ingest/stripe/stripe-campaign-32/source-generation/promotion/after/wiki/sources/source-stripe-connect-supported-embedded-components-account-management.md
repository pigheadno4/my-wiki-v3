---
title: "Connect Embedded Account Management"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/supported-embedded-components/account-management"
raw_files:
  - "stripe-connect-supported-embedded-components-account-management-2026-11-07.md"
tags: [stripe, connect, account-management, account-sessions, embedded-components]
---

## November 2026 Connect embedded account management

The November 7, 2026 [[stripe|Stripe]] capture describes a component for connected accounts to view and proactively edit personal, business, public and payout bank-account details. It prompts for outstanding requirements, while the guide recommends Account onboarding or Notification Banner for collecting missing information. Create a v1 Account Session enabling `account_management` and render `account-management` through Connect.js. The sample also enables `external_account_collection`. [Raw lines 5–21](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L5-L21) and [72–97.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L72-L97)

### Requirements collection and display

The component collects `currently_due` by default and can include `eventually_due` and future requirements. Embedded-only `only` intersects the requested fields with outstanding requirements. `exclude` hides matching fields, leaving the requirement itself in force. Match v2 `requirements.entries[].description` strings or v1 requirement-array strings. Wildcards and relationship prefixes can match all persons in a relationship. An Express account must have country and capabilities set before excluding `business_type`. Display also depends on business type and service agreement. The guide’s immediate exit and skipped final summary language under `only` specifically names Account onboarding. [Raw lines 15–53.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L15-L53)

### External accounts and Stripe authentication

The guide gives default `external_account_collection=true` and describes user authentication when external account collection is enabled. Its general default for `disable_stripe_user_authentication` is the inverse of external account collection. When `controller.requirement_collection=stripe`, both flags default to false. Setting `disable_stripe_user_authentication=true` is limited to `controller.requirement_collection=application`. The preview/demo caveat separately gives a production example where Custom accounts without Stripe Dashboard access need no user authentication. That example does not replace the feature’s stated defaults and restrictions. [Raw line 13](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L13) and [raw lines 55–81.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L55-L81)

### Client options and analytics

React `collectionOptions` is optional and cannot change after initial render. The JavaScript example and React table use `futureRequirements`; the HTML + JS type table shows `future_requirements` even though its displayed default uses camel case. Preserve that difference as written. The `SectionOpenEvent` callback is for analytics, fires when a section opens and does not repeat for navigation within that open section. Section names can change without notice. `summary_w8w9` is private preview for platform-requested W-8 or W-9 collection, while `summary_tax_identification_form` applies when Stripe must collect it. The capture provides no observed component or authentication outcome. [Raw lines 84–145.](../../raw/stripe-connect-supported-embedded-components-account-management-2026-11-07.md#L84-L145)

## Related Pages

- [[source-stripe-api-account-sessions-object#Client secret and component permissions|Account Session component permissions]]
- [[source-stripe-connect-build-full-embedded-integration#Account Sessions, components and onboarding|Full embedded Connect integration]]
- [[source-stripe-connect-embedded-onboarding#Requirements and agreements|Separate embedded onboarding requirements]]

## Raw Sources

- [[raw/stripe-connect-supported-embedded-components-account-management-2026-11-07|November 7, 2026 embedded Account management component guide]]
