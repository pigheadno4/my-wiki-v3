---
title: "November 2026 Stripe Identity use cases"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/identity/use-cases"
raw_files:
  - "stripe-identity-use-cases-2026-11-07.md"
tags: [stripe, identity, verification, eligibility]
---

## November 2026 Stripe Identity use cases

The November 7, 2026 guide ties eligibility to the business location, intended use and type of business (raw lines 5–9).

### Business-location availability

| Captured status | Business country codes |
| --- | --- |
| Generally available | GB, JP, US |
| Self-serve public beta | AT, AU, BE, BG, CA, CH, CY, CZ, DE, DK, EE, ES, FI, FR, GR, HR, HU, IE, IT, LT, LU, LV, MT, NL, NO, NZ, PL, PT, RO, SE, SI |

These are business locations. The guide separately routes document-country coverage to the [document verification checks guide](https://docs.stripe.com/identity/verification-checks.md?type=document) (raw lines 11–51).

### Unsupported uses and the limited exception

The dated guide excludes reselling Identity as an independent service and onward distribution of the service or its data. It also excludes processing HIPAA-covered PHI by a covered entity and US FCRA-covered eligibility activities such as credit, employment, housing and insurance within their stated scopes. Other exclusions include government or law enforcement use, verifying anyone considered a minor or under 16, and verifications associated directly or indirectly with listed high-risk jurisdictions or parties. The captured jurisdiction list names Cuba, Iran, North Korea, Syria, the Crimea, Donetsk and Luhansk regions, the Russian Federation and China. The guide also refers to Stripe-designated high-risk parties, including parties on specified US, UK, EU or UN lists (raw lines 53–69).

The dated guide generally disallows using Stripe Identity as, or in furtherance of, a Prohibited or Restricted Business. For stand-alone Identity in the US or UK, the guide permits these listed restricted categories to use it without pre-approval: financial products and services, non-fiat currency and stored value, pharmaceuticals, medical devices and telemedicine where the data is outside HIPAA, tobacco, and travel. The capture leaves particular merchant approval and present-day policy open (raw lines 70–79).

## Related Pages

- [[stripe]] and [[stripe-index#api/identity|Identity API index]]
- [[source-stripe-api-identity-verification-sessions-create#Example and related routes|VerificationSession Create]]
- [[source-stripe-identity#November 2026 Identity capabilities and availability|Product capabilities and the separately labeled user-availability list]]
- [Stripe Services Terms](https://stripe.com/ssa#services-terms), [Prohibited and Restricted Businesses](https://stripe.com/restricted-businesses) and [Stripe Identity terms](https://stripe.com/identity/legal)

## Raw Sources

- [[raw/stripe-identity-use-cases-2026-11-07|November 2026 Stripe Identity use-case and business-location guide]]
