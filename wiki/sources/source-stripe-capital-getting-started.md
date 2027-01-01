---
title: "Stripe — Set Up Capital for Platforms"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/capital/getting-started"
raw_files:
  - "stripe-capital-getting-started-2026-12-29.md"
  - "stripe-capital-getting-started-2026-11-07.md"
tags: [stripe, capital, connect, integration, financing]
---

## December 29, 2026 · Set up Capital

The December 29, 2026 Capital setup matrix assigns Canadian embedded-component offer emails to Stripe and includes Canada among the supported no-code markets. The platform still handles embedded marketing with optional Stripe co-branding.

- Stripe sends no-code offer emails in the US, Australia and Canada. For embedded components, Stripe sends them in those three markets and the platform sends them in the UK, France and Germany. For API integrations, the platform sends them in all six markets.
- In-product notifications use an optional promo tile for no-code, a promo tile or financing promotion component for embedded integrations, and a custom implementation for API integrations.

> [!warning] Contradiction
> The December setup matrix assigns embedded offer emails to Stripe in the US, Australia and Canada. The earlier wiki comparison reports that the November 7, 2026 embedded onboarding guide limited the Stripe-managed email selection to US platforms. The December setup matrix leaves unresolved whether Australian or Canadian platforms can select that option during onboarding.

On November 7, 2026, the setup matrix listed only the US and Australia for no-code and assigned Canadian embedded offer emails to the platform (lines 15–19). On December 29, 2026, it explicitly includes Canada for no-code and assigns Canadian embedded offer emails to Stripe (lines 15–19). The six embedded and API markets, platform responsibility for API offer emails and embedded marketing, and in-product notification options remain unchanged (November 7 and December 29, lines 15–23).

Evidence — [[raw/stripe-capital-getting-started-2026-12-29|Set up Capital, December 29]] · Compare integrations, lines 15–25, especially supported markets on line 17, offer email senders on line 19, marketing on line 21 and in-product notifications on line 23.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Integration comparison

The November 7, 2026 [[stripe|Stripe]] setup guide compares three [[stripe-capital|Capital]] integrations for offering financing to eligible connected accounts (raw lines 7–25).

| Mode | Markets listed in the comparison | Offer email and application |
| --- | --- | --- |
| No-code | US, AU | Stripe sends co-branded email and hosts the application. |
| Embedded components | US, AU, CA, GB, FR, DE | The matrix lists Stripe email in the US and AU and platform email in CA, GB, FR and DE. The application is embedded in the platform UI. |
| API | US, AU, CA, GB, FR, DE | The platform sends offers and controls messaging. Stripe hosts the application. |

> [!warning] Contradiction
> The setup matrix lists Stripe-managed email for embedded integrations in the US and Australia (raw line 19). The separate [[source-stripe-capital-embedded-component-integration#Markets and onboarding choices|embedded onboarding guide]] limits its Stripe-managed email selection to US platforms ([embedded guide raw lines 38–45](../../raw/stripe-capital-embedded-component-integration-2026-11-07.md#L38-L45)). These captures leave Australian platform eligibility for that selection unresolved. Preserve the six-market component scope and separate email rule.

> [!warning] Contradiction
> This setup matrix lists the US and Australia for no-code. The separate November no-code guide also lists Canada. The captures leave Canadian availability unresolved. See [[source-stripe-capital-no-code-integration#Market scope and Dashboard onboarding]].

- [[source-stripe-capital-api-integration#Platform program and offer delivery]] — Custom API offer delivery and channels.

- [[source-stripe-capital-launch-checklist#Sandbox validation and launch approval]] — Sandbox validation and launch approval.

## Shared responsibilities and launch

Across all three integrations, Stripe says it conducts reviews of custom marketing assets and periodic audits, manages underwriting and pricing, and services connected-account financing (raw lines 27–33).

The Dashboard quickstart asks platforms to choose No-code or Custom and select co-branded only or co-branded plus custom marketing. Custom email copy and custom marketing assets each require Stripe compliance review, with the guide listing up to 5–7 business days for each. Confirm potential impacts to connected-account financial reporting and sign the partnership contract to enable automatic offers for eligible accounts. Then follow the selected implementation guide and the launch checklist (raw lines 35–56).

## Related Pages

- [[stripe-capital#Integration modes]] — integration mode selection and launch paths.
- [[source-stripe-capital-no-code-integration]] — no-code implementation.
- [[source-stripe-capital-embedded-component-integration]] — embedded implementation and private-preview setup.
- [[source-stripe-capital-api-integration]] — custom API integration.
- [[source-stripe-capital-launch-checklist]] — launch readiness.

## Raw Sources

- [[raw/stripe-capital-getting-started-2026-12-29|December 29, 2026 · Set up Capital]]

- [[raw/stripe-capital-getting-started-2026-11-07|Stripe — Set Up Capital for Platforms, captured November 7, 2026]]
