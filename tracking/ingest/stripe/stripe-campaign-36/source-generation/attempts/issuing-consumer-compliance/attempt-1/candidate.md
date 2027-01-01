---
title: "Stripe Issuing — Consumer Card Issuing marketing, design, and compliance guidelines"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-compliance"
raw_files:
  - "stripe-issuing-consumer-compliance-2026-11-07.md"
tags: [stripe, issuing, consumer-cards, compliance, disputes]
---

## Overview

The November 7, 2026 capture records [[stripe|Stripe]]’s marketing, design, and compliance guide for Consumer Credit, Debit, and Prepaid Card Issuing. The guide describes pre-launch requirements and ongoing servicing for these consumer products, with a US-only marketing boundary. See [[stripe-issuing#Overview]] for Issuing product context and [[stripe-issuing#Disputes]] for the general issuer-side disputes API (raw lines 5–17, 247–249).

## Onboarding and acceptance

- The issuing bank sets the credit policy for Consumer Credit. The platform develops underwriting rules under that policy, and Stripe can supply the underwriting engine. For Consumer Debit and Prepaid, the issuing bank sets eligibility and identity verification criteria, the platform develops aligned rules, and the guide says no credit check is required. Program-specific Issuing Bank Terms require issuing-bank approval (raw lines 19–34, 56–72).
- Collect KYC information and obtain acceptance of separately presented agreements that remain accessible afterward. The guide lists the program-specific bank terms, the issuer privacy notice, the relevant Stripe product terms, and the Stripe privacy policy. It also calls for initial and annual privacy notices and necessary data-sharing consents. Present the short-form fee disclosure for Debit and Prepaid before collecting personal information or fees (raw lines 21–26, 36–54).
- Record proof of affirmative acceptance through the corresponding Stripe API property and provide it to Stripe or the issuer on request. The guide calls for an empty checkbox, an acceptance button, or comparable explicit action. Keep additional cardholders bound by the Issuing Bank Terms and supply Stripe's required activation fields for secondary Debit or Prepaid cardholders (raw lines 74–84).

## Support, disputes, and statements

- Refer complaints received directly about the integration to Stripe immediately and designate staff for support escalations. The guide also requires a monthly rolling three-month active and inactive account forecast for Consumer Credit, using a 90-day credit-ledger activity definition. Stripe approval is required before offering a Credit rewards program. The platform handles its own rewards complaints, fraud, and disputes (raw lines 86–96, 118–126).
- Configure the Disputes API for customer dashboard intake. With Consumer Credit, the guide says Stripe issues provisional credit during its investigation, the platform bears that amount if the customer wins, and a dispute received directly must be reported immediately on notification. A failure to report might affect the platform’s financial liability (raw lines 98–114).
- With Consumer Debit or Prepaid, conspicuously provide both the white-labeled phone line from Stripe support and the dashboard dispute form. If a dispute arrives through another channel, report it immediately using the Disputes API. Stripe might issue provisional credit. The guide directs platforms to follow the reporting timeframes in the Issuing Bank Terms without adding requirements or discouraging submissions (raw line 116).
- Stripe provides the Statement API and sends ready webhooks for white-labeled PDFs. The platform delivers periodic statements at cycle end and keeps them accessible. Consumer Credit requires periodic statements. For Debit and Prepaid, the alternative is at least 24 months of free electronic transaction history and, on request, at least 24 months of free written history. Stripe supplies the data and the platform makes the history available (raw lines 128–134).

## Notices, launch review, and records

- Stripe monitors specific notice events and emails customers on the platform’s behalf using the address provided to Stripe during onboarding. Credit examples include adverse-action, credit score exception, payment, and dispute notices. Debit and Prepaid examples include fee changes, disputes and error resolution, and account closure. The platform checks templates, test emails, branding, and reply-to settings, and informs Stripe when it identifies a possible account terms violation (raw lines 136–177).
- Marketing is limited to persons and businesses in the United States. The guide requires program and issuing-bank identification in marketing and explains clear disclosures of material terms, costs, fees, and limitations. The capture also locates its UDAAP, email, testimonial, and advertising guidance (raw lines 179–263).
- Submit marketing and interface materials through Stripe’s Compliance Intake Form before launch and after changes to marketing materials, application flows, or customer communications. Submit specified policy documents before launch and on change. The guide states a response within 10 business days. Requested marketing revisions require evidence, and failure to update them might lead to capability disablement (raw lines 265–284).
- The guide specifies at least five years of records covering deployed interfaces, marketing, complaints and communications, statement delivery or transaction-history access, applicable fee disclosures, and acceptance of terms (raw lines 286–297).

The capture documents Stripe’s dated program guidance. Linked statutes, issuing-bank terms, and program documents have separate authority.

## Raw Sources

- [[raw/stripe-issuing-consumer-compliance-2026-11-07|November 7, 2026 capture]]
