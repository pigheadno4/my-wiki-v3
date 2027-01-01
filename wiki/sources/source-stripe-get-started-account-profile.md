---
title: "Stripe Account Business Profiles"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/profile"
raw_files:
  - "stripe-get-started-account-profile-2026-12-29.md"
  - "stripe-get-started-account-profile-2026-11-07.md"
tags: [stripe, dashboard, profiles, payment-links]
---

## December 29, 2026 · Stripe profiles

Create a Stripe business profile in the Dashboard with a display name and unique `@` handle. Other Stripe businesses can pay you through your profile if you select or create an active Payment Link using **Customers choose what to pay** and save your changes. The guide excludes India.

- Hiding public contact details limits customer autofill. A hidden email also stops Dashboard lookup by that address. Country stays visible, Directory discovery continues, and businesses can still use an email they obtain separately.
- **Private Stripe profile** removes Dashboard and Directory search visibility and prevents customer lookup by profile. Manual customer entry remains possible. Anyone with the URL can still see your display name, handle and branding without signing in.

On 2026-11-07, Stripe said private profiles remained accessible by URL but left the visible fields and invoice effects unspecified (lines 42–49). On 2026-12-29, Stripe detailed contact controls, private URL visibility and invoice history (lines 42–84) and documented an automatic Nonprofit indicator that qualifying businesses cannot hide (lines 96–102). Payment Link eligibility and optional retention sharing stayed the same (2026-11-07 lines 51–83, 2026-12-29 lines 86–94 and 104–126).

Evidence — [[raw/stripe-get-started-account-profile-2026-12-29|Stripe profiles, December 29]] · Lines 17–30 cover setup, 42–84 cover privacy and invoices, 86–94 cover Payment Links, and 96–126 cover indicators.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 Stripe account business profile

A Stripe profile gives a business a display name and unique `@` handle for discovery. Use the Dashboard to create or edit it, with optional description, logo, website and contact details. The November capture says profiles are unavailable in India.

Public profiles appear on the Stripe profile page, in Dashboard search and Stripe-generated invoices, and in the Stripe CLI Directory, which needs no login. Turning on **Private Stripe profile** removes the profile from search results. Anyone with its URL can still view the page, and selected details can be hidden. The guide does not specify how soon visibility changes or how it affects old invoices.

A profile can accept payment from other Stripe businesses through an active Payment Link using **Customers choose what to pay**. Select or create an eligible link in profile settings and save.

### Strong subscriber retention indicator

For evaluation, a business needs fixed-price Stripe Billing subscriptions, at least 100 active subscribers, at least six completed months of churn data, a qualifying Billing Analytics peer group, churn at or below that group’s 10th percentile with enough comparison data, and a standalone Stripe account or Standard connected account. Stripe evaluates trailing churn monthly, awards the indicator after three consecutive qualifying evaluations and removes it after two consecutive non-qualifying evaluations.

Earning the indicator and displaying it are separate. Sharing defaults off. A qualifying business can enable **Show indicators** for its public profile. Only measurable Stripe Billing activity counts, and Billing Analytics configuration can affect evaluation.

## Related Pages

- [[stripe]]
- [[source-stripe-dashboard-search#Related Pages]]
- [[source-stripe-directory#November 2026 Stripe service directory]]
- [[stripe-payment-links#What You Can Do]]
- [[source-stripe-agentic-commerce-for-agents#April 2026 Stripe Network Business Profiles API preview]]

- [[source-stripe-api-customers-object#November 2026 Invoicing customer profiles]] — Invoicing customer profile, locale and currency guidance with scoped deletion navigation.

## Raw Sources

- [[raw/stripe-get-started-account-profile-2026-12-29|December 29, 2026 · Stripe profiles]]

- [[raw/stripe-get-started-account-profile-2026-11-07|November 2026 capture]]
