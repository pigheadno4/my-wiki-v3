---
title: "November 2026 how Connect works"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/how-connect-works"
raw_files:
  - "stripe-connect-how-connect-works-2026-11-07.md"
tags: [stripe, connect]
---

## November 2026 how Connect works

[[stripe|Stripe]] Connect coordinates payments and payouts among parties such as customers, sellers and service providers. Its five elements are the platform’s web or mobile app, its Stripe account, connected accounts, Stripe payments and Stripe payouts.

The platform creates a Connect application on its Stripe account and uses its own Stripe API keys for requests on behalf of connected accounts. Connected accounts can use hosted Dashboards, embedded components or platform-built interfaces. Charge types govern how payments reach connected accounts. Payout options cover timing, destination payout accounts and payout monetization. The guide illustrates SaaS platforms enabling accounts to accept payments directly, and marketplaces collecting payments and paying multiple sellers. These are business-model examples.

### Connected-account country availability

The November 7, 2026 capture distinguishes its main list and an explicit preview list. Availability for any platform depends on its business location. Stripe determines whether the platform qualifies for cross-border payouts in connected accounts’ local currencies. Extra payment methods and Terminal can add country constraints. The lists do not specify platform-to-destination pairs or feature-specific eligibility.

| Listing in the capture | Country codes |
| --- | --- |
| Main list | AE, AG, AL, AM, AR, AT, AU, BA, BE, BG, BH, BJ, BN, BO, BS, BW, CA, CH, CI, CL, CO, CR, CY, CZ, DE, DK, DO, EC, EE, EG, ES, ET, FI, FR, GB, GH, GM, GR, GT, GY, HK, HU, IE, IL, IS, IT, JM, JO, JP, KE, KH, KR, KW, LC, LK, LT, LU, LV, MA, MC, MD, MG, MK, MN, MO, MT, MU, MX, NA, NG, NL, NO, NZ, OM, PA, PE, PH, PK, PL, PT, PY, QA, RO, RS, RW, SA, SE, SG, SI, SK, SN, SV, TH, TN, TR, TT, TW, TZ, US, UY, UZ, VN, ZA |
| Preview | AO, AZ, BD, BR, BT, DZ, GA, GE, GI, HR, ID, IN, KZ, LA, LI, MY, MZ, NE, SM |

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]]
- [[source-stripe-connect-charges#November 2026 Connect cross-border payouts]]

## Raw Sources

- [[raw/stripe-connect-how-connect-works-2026-11-07|How Connect works]]
