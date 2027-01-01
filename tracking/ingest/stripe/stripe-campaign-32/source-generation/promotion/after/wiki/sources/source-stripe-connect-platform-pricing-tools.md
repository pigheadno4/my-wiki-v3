---
title: "Connect Platform Pricing Tool"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-pricing-tools"
raw_files:
  - "stripe-connect-platform-pricing-tools-2026-11-07.md"
tags: [stripe, connect, pricing, application-fees]
---

## November 2026 Connect Platform Pricing Tool

The November 7, 2026 [[stripe|Stripe]] guide describes the Dashboard tool for configuring application-fee pricing schemes and groups of connected accounts. A payment must use an enabled scheme, have Stripe fees billed to the platform, be in a connected-account country where the platform can charge application fees, specify neither an application fee nor a transfer amount, and use no multi-capture. For a partial capture the fee uses the captured amount. Standard Connect with destination charges cannot override pricing or define differing schemes per account. See [payment requirements](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L21-L38).

- [[source-stripe-connect-platform-pricing-tools-testing#November 2026 testing Connect platform pricing schemes]] — Sandbox testing of Connect dynamic pricing schemes and scoped test behavior.

### Fee payer and charge type

With Accounts v1 controller properties, `controller.fees.payer=application` supports scheme calculation. With destination charges the platform is the fee payer even when the property is `account`. For legacy Standard, Custom or Express, configured pricing applies to destination charges subject to the other requirements. Standard direct charges are excluded. Custom or Express direct charges qualify only for card payments when the platform uses IC+ pricing. An explicit application fee on an invoice or subscription overrides the matching scheme fee. See [fee payer cases](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L40-L51) and [invoice and subscription precedence](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L70-L72).

### Instant Payouts pricing

The platform must control pricing, enable a scheme and have connected accounts with eligible Instant Payout destinations. When Stripe bears losses, Stripe determines connected-account eligibility and limits. The platform sets a separate pricing rule for each payout currency. When the platform bears losses, it manages eligibility, and this pricing guide requires the connected account to be in the same country as the platform. See [[source-stripe-connect-instant-payouts#Account and destination eligibility|separate product eligibility]] for the broader Instant Payouts cross-region route.

A connected account cannot pay out beyond its available balance. The Payout object records the application fee for reconciliation. Stripe automatically refunds the application fee if an Instant Payout fails. The guide warns that turning on pricing while omitting the Balance API net-of-fees attribute can break an API integration. See [pricing eligibility and integration impact](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L53-L68).

- [[source-stripe-connect-instant-payouts#November 2026 Connect embedded Instant Payouts promotion]] — Separate component rendering guide gives different per-currency conditions for platform liability. Applicability across the two guides remains unresolved.

### Dashboard roles

Administrators and Connect Pricing Analysts have read/write for platform-wide schemes. On a specific connected account’s Details page, Developers and Connect Onboarding Analysts also have read/write, while Analysts and View Only have read-only access. Connected account holders cannot view or edit pricing schemes. See [the full permissions matrix](../../raw/stripe-connect-platform-pricing-tools-2026-11-07.md#L74-L120). The guide contains no observed fee, payout or scheme application result.

## Related Pages

- [[source-stripe-connect-marketplace-tasks-app-fees#Destination charges|Marketplace destination charge fees]]
- [[source-stripe-connect-instant-payouts#Select the amount and collect fees|Instant Payout amounts and fees]]

## Raw Sources

- [[raw/stripe-connect-platform-pricing-tools-2026-11-07|Platform pricing tool (2026-11-07)]]
