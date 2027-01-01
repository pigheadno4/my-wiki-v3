---
title: "November 2026 legacy Express connected accounts"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/express-accounts"
raw_files:
  - "stripe-connect-express-accounts-2026-11-07.md"
tags: [stripe, connect, express, accounts-v1, onboarding, legacy]
---

## November 2026 legacy Express connected accounts

The November 7, 2026 [[stripe|Stripe]] guide describes the deprecated typed Express model for platforms already using legacy connected-account types. Stripe handles onboarding, account management and identity verification. The platform configures funds flow, payouts and branding, and the guide assigns losses and fraud vetting to the platform in this model (raw lines 5–30).

### Legacy prerequisites and account creation

The capture lists API version `2017-05-25` or later for Express and `2019-02-19` or later for capabilities, a completed platform profile, and branding name, color and icon before first onboarding. UAE and Thailand require contacting Stripe instead of self-service. In the UAE branch, UAE platforms use UAE Express accounts with destination charges or separate charges and transfers, excluding destination charges with `on_behalf_of`. The guide describes enabling countries in platform settings and says a legacy recipient service agreement can enable cross-border transfers with restricted capability access. The separately scoped [[source-stripe-connect-charges#November 2026 Connect cross-border payouts]] guide defines eligibility for the named cross-border payout flow (raw lines 21–46).

Create with `type=express` in Accounts v1. The guide says the country defaults to the platform country and that omitting `capabilities` lets Connect Onboarding request them based on country and Express configuration settings. Prefill known details and create a representative Person where the guide directs. The account holder confirms the prefilled data before accepting the agreement (raw lines 48–91).

### Hosted onboarding and status

Supply the account ID, `refresh_url`, `return_url` and `type=account_onboarding`. Prefill KYC before the first Account Link. After creation of that link the guide says KYC reads and updates are unavailable to the platform for this legacy Express account. Present the single-use URL only to the authenticated account holder inside the application. The legacy guide permits HTTP in sandbox and requires HTTPS in live mode. Generate a fresh link with the same parameters on refresh for expired or revisited links, lost access or rejection (raw lines 93–123 and 134–143).

The return carries no state and only shows that the user entered and exited the flow. Inspect `details_submitted` via Retrieve or `account.updated`, and check `charges_enabled` separately when assessing readiness. No actual activation, verification, eligibility or payout is shown (raw lines 125–147).

## Related Pages

- [[source-stripe-api-accounts#November 2026 Accounts v1 legacy Connect guide]] — Legacy account models.
- [[source-stripe-api-account-links-create#Redirect handling]] — Separate Account Link Create reference.
- [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md) — Dashboard features and user access.

## Raw Sources

- [[raw/stripe-connect-express-accounts-2026-11-07|Legacy Express connected accounts, captured 2026-11-07]]
