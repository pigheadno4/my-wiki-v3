---
title: "November 2026 Connect integration recommendations"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/integration-recommendations"
raw_files:
  - "stripe-connect-integration-recommendations-2026-11-07.md"
tags: [stripe, connect, radar]
---

## November 2026 Connect integration recommendations

This [[stripe|Stripe]] decision guide recommends Dashboard, loss responsibility and fee collection settings by charge type. Its matrix describes preferred designs.

| Charge type | Dashboard paths in the matrix | Recommended loss responsibility | Payment fee collector |
| --- | --- | --- | --- |
| Direct | Full, Custom/Embedded or Express | Stripe for connected-account losses | Platform or Stripe |
| Destination or separate charges and transfers | Custom/Embedded or Express | Platform | Platform |

### Direct and indirect charge tradeoffs

With direct charges, the charge and associated refunds affect the connected account. When the platform is responsible for a connected-account negative balance, the guide describes a reserve against the platform’s available balance. It allows direct charges with Express and flags feature-specific fee behavior.

Destination charges and separate charges and transfers are created on the platform. Stripe collects associated payment fees from the platform and applies refunds or disputes to the account where the associated charge occurred. The guide recommends platform liability and fee collection for these charge types and notes recovery challenges if funds already moved to connected accounts.

- [[source-stripe-connect-saas-platforms-and-marketplaces#November 2026 Connect SaaS platform and marketplace models]] — SaaS and Marketplace roles, merchant responsibilities and charge path selection.

### Radar scope

The November integration recommendations say that platform Radar rules do not apply to direct charges made on connected accounts, without naming a platform control mode. They also say connected accounts need the full Dashboard to define their own rules and direct the platform to **View Dashboard as this account** to configure rules for a connected account. Connected-account rules do not apply to charges made on the platform in the indirect-charge discussion.

The separate May 2026 [[source-stripe-radar-for-platforms#Platform Payment Controls|Radar for Platforms capture]] says Radar for Platforms can apply platform rules to direct charges in its platform-only and shared-control modes, for connected accounts controlled solely by the platform. Preserve the two guides' scopes. The captures do not resolve their overlap for a particular configuration or demonstrate rule execution.

### Account model

The November guide recommends Accounts v2 for new integrations and describes v1 as available for feature gaps. It calls the legacy typed accounts deprecated and describes migrating to Accounts v2 or to v1 controller properties.

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Fees and losses]]
- [[source-stripe-radar-for-platforms#Platform Payment Controls]]
- [[source-stripe-connect-how-connect-works#November 2026 how Connect works]]

## Raw Sources

- [[raw/stripe-connect-integration-recommendations-2026-11-07|Recommended Connect integrations and charge types]]
