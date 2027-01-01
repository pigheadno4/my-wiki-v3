---
title: "Set Connect Merchant Category Codes"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/setting-mcc"
raw_files:
  - "stripe-connect-setting-mcc-2026-11-07.md"
tags: [stripe, connect, mcc, accounts-v1, accounts-v2]
---

## November 2026 Connect merchant category codes

The November 7, 2026 [[stripe|Stripe]] Connect guide says each connected account has a single merchant category code (MCC). Read `configuration.merchant.mcc` in Accounts v2 or `business_profile.mcc` in v1. Stripe usually assigns the code from the listed industry. It may use the account’s website if the industry is insufficient, then fall back to the platform MCC or Stripe’s default `5734` (Computer Software Stores). The guide sets the MCC during onboarding for accounts where Stripe collects updated information for due or changed requirements, or that use Stripe-hosted onboarding. [Raw lines 5–21.](../../raw/stripe-connect-setting-mcc-2026-11-07.md#L5-L21)

### Manual assignment and Stripe review

A platform can set an MCC on create or update for an Account it controls. Stripe must verify that the manually set code fits the account’s industry. The v2 update fixture pins `2026-10-28.preview`, sets `configuration.merchant.mcc` and includes `configuration.merchant` in the response request. The v1 update example sends `business_profile[mcc]`. The examples give no observed response. [Raw lines 23–51.](../../raw/stripe-connect-setting-mcc-2026-11-07.md#L23-L51)

On review, Stripe may correct an inaccurate MCC whether it was assigned by Stripe or the platform. If Stripe changes it, the guide says it sends `v2.core.account[configuration.merchant].updated` for Accounts v2 or `account.updated` for v1. A subsequent platform attempt to change the corrected MCC returns an error. The capture gives no exact error code. Contact Stripe to use a restricted MCC. The capture announces a list but contains no roster. [Raw line 15](../../raw/stripe-connect-setting-mcc-2026-11-07.md#L15) and [raw lines 53–55.](../../raw/stripe-connect-setting-mcc-2026-11-07.md#L53-L55)

## Related Pages

- [[source-stripe-api-v2-core-accounts-update#Update a configured Account|Accounts v2 Update]]
- [[source-stripe-api-accounts-update#Onboarding and field restrictions|Accounts v1 Update field restrictions]]
- [[source-stripe-connect-required-verification-information#November 2026 required Connect verification information|Capability-specific MCC restrictions in the verification helper]]

## Raw Sources

- [[raw/stripe-connect-setting-mcc-2026-11-07|November 7, 2026 Connect merchant category code guide]]
