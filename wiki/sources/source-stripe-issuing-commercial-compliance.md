---
title: "Stripe US commercial Issuing and Treasury for platforms compliance guidance"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/commercial-compliance"
raw_files:
  - "stripe-issuing-commercial-compliance-2026-11-07.md"
tags: [stripe, issuing, treasury, connect, compliance]
---

## Overview

This November 2026 [[stripe|Stripe]] guide gives provider launch and ongoing compliance guidance for US commercial Issuing and Treasury for platforms. Stripe tells readers to consult their own legal counsel and links separate [consumer program guidance](https://docs.stripe.com/issuing/consumer-compliance.md). See [[stripe-issuing#Overview|Issuing]] and [[stripe-treasury-financial-accounts#Related routes|Treasury Financial Accounts]] (raw lines 7–24).

## Connect configuration and launch readiness

Both Stripe-managed configurations have Stripe collecting connected-account fees and taking liability for negative balances. With full Stripe Dashboard access, the platform must not market Issuing or Treasury. Stripe conducts all marketing in this configuration. If the platform chooses embedded components, it uses embedded onboarding and all offered components. Without Dashboard access, use embedded onboarding and all available components and obtain prior express Stripe approval to market. Both branches promptly refer product inquiries to Stripe and prohibit associated platform fees. Other configurations require Stripe approval of marketing and interfaces (raw lines 52–88).

For first onboarding, the guide's checklist includes an approved application flow with bank disclosures, agreements and KYC; fees, credits and rewards submission; reviewed marketing/interfaces; working complaint and dispute channels; delivery of applicable receipts and notices; and recordkeeping. It directs platforms to use the Change Request Form for later changes. Stripe requires reporting all qualifying complaints and immediate reporting of disputes or errors on notification. The launch table lists optional statements under Treasury, while the detailed statement section also describes optional statements for Issuing. For regulated transactions, the guide requires sharing the Stripe-generated hosted receipt and describing applicable transaction or recurring fees on the receipt. Spend and Charge Card notices have their own [regulated notices guide](https://docs.stripe.com/issuing/commercial-compliance/issuing-regulated-customer-notices.md). See also [complaint handling](https://docs.stripe.com/treasury/connect/legacy/v1/handling-complaints.md) and [regulatory receipts](https://docs.stripe.com/treasury/connect/legacy/v1/moving-money/regulatory-receipts.md) (raw lines 22–50 and 90–137).

## Onboarding and agreements

Collect required KYC information, present the applicable bank disclosure and obtain required agreement acceptance. For non-hosted Issuing onboarding, present agreements separately, obtain acceptance at account opening and keep them accessible. The guide gives distinct agreement and E-Sign requirements for Spend Card, Charge Card, commercial prepaid debit and stablecoin-backed Issuing, plus authorized-user terms generally presented when activating an individual Cardholder. NY/UT commercial financing disclosures differ by Spend versus Charge product, and by applicable bank and fee cases. Lead Bank prepaid and the documented stablecoin-backed program require a separate E-Sign action before submission. Treasury for platforms has its own agreement set and requires recording acceptance. Platform fee schedules and rewards also have their own terms and submission requirements (raw lines 139–300).

## Marketing, oversight and records

Stripe's guide requires truthful and clear US commercial messaging, visible bank and product disclosures and pre-launch review. The marketing restriction is separate from the stated ability to ship to an international address for a US-domiciled Issuing cardholder. Treasury messaging describes stored value through Stripe Payments Company and its partner banks. Use eligibility wording for FDIC pass-through coverage and the separate [required disclosure guidance](https://docs.stripe.com/treasury/connect/legacy/v1/marketing-financial-accounts.md#how-to-talk-about-fdic-pass-through-insurance-eligibility). The capture separately covers commercial email, testimonial documentation, sponsor-specific and joint-product disclosure wording (raw lines 302–533).

Before launch, submit marketing and interface materials for Stripe and partner-bank review. After launch, the guide requires submitting new or changed content to Stripe Compliance ahead of publication and obtaining partner-bank approval before publishing. The guide describes the expected review timings separately from this approval requirement. Post-launch oversight also includes monitoring and sampled quarterly audits. Keep the specified records for at least five years, including deployed interfaces, marketing, customer communications and complaints, account information, disclosures and statements where applicable (raw lines 535–579).

## Raw Sources

- [[raw/stripe-issuing-commercial-compliance-2026-11-07|November 7, 2026 capture]]

## Related raw API references

- [[raw/stripe-treasury-connect-legacy-v1-compliance-2026-11-07|treasury/connect/legacy/v1/compliance · 2026-11-07]] — US commercial Treasury for platforms (legacy v1) and Issuing marketing, onboarding and compliance guidelines for Connect platforms.
