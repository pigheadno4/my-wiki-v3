---
title: "Stripe — Managed Support"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/managed-support"
raw_files:
  - "stripe-managed-support-2026-12-29.md"
  - "stripe-managed-support-2026-11-07.md"
tags: [stripe, issuing]
---

## December 29, 2026 · Managed Support

Stripe handles agreed Issuing or Treasury support workflows, including disputes, errors and complaints. The platform handles questions and decisions outside that scope and must complete its agreed integration, disclosure, routing and operational requirements.

- All four program profiles are in public preview. Consumer credit requires full service unless Stripe approves an exemption. Consumer debit and Treasury consumer wallets require regulated support. Stripe recommends full service for US consumer debit. Stablecoin-backed cards require Managed Support and default to unbranded full service. Alternatives depend on approved scope.
- Branded Support requires 30,000 projected card or account holders. Unbranded Support has no minimum. Confirm regional requirements and issuer eligibility with Stripe, review authentication before building the customer interface, and test routing, access and communications before launch.

On November 7, 2026, Stripe described US eligibility, full-service and disputes-only routing, pricing and email configuration (lines 25–33, 51–56, 112–158). On December 29, 2026, Stripe specifies public-preview requirements and alternatives by program, qualifies international stablecoin cardholder coverage and adds reporting and access limits (lines 15–40, 93–97). The overview no longer gives pricing or email configuration instructions. English and Spanish support and the 30,000 projected-holder minimum for branded service remain documented (November lines 25–29, December lines 15, 49).

Evidence — [[raw/stripe-managed-support-2026-12-29|Managed Support, December 29]] · Availability and Requirements and options, lines 13–32. Exemptions and Support models, lines 34–53. Regulated workflows, lines 59–69. Onboarding workflow and Reporting and quality monitoring, lines 85–97.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide describes how eligible platforms operating in the US can outsource agreed card and account holder support workflows for Issuing or Treasury programs to Stripe. It compares Branded and Unbranded Support, explains authenticated call handling and escalation, and distinguishes regulated notice email setup from agent email configuration. Platforms retain control of program and policy decisions and remain responsible for their legal and regulatory obligations.

## Key takeaways and detail locators

- **Eligibility** — The guide covers consumer wallet, consumer credit, consumer debit and stablecoin-backed card programs, with support in English and Spanish. Eligibility also depends on operating location, issuer arrangements, selected channels and contracted scope. Stripe directs platforms to Sales to discuss eligibility, availability and launch requirements.
- **Managed Support** and **Eligibility** — Stripe builds and maintains support tooling and provides a program phone number that the platform publishes on the back of cards, in billing statements and on its FAQ site. Full-service implementations can let holders contact Stripe directly. Disputes-only implementations can route holders to Stripe from the platform’s existing support line or chat.
- **Managed Support** and **Support workflows and optional services** — In the most common implementation, callers authenticate before Stripe handles their requests. Stripe resolves agreed requests, including disputes, handles urgent matters when the platform team is unavailable and reroutes cases requiring the platform’s internal systems to that team. Stripe routes other out-of-scope questions to the appropriate team.
- **Eligibility**, **Branded Support** and **Customize agent training and canned responses** — Branded Support requires at least 30,000 projected card and account holders. Agents represent the platform, which approves communications, policies and procedures within scope and can request changes to responses and resolution processes. The comparison table lists a flat fee per active card or account holder.
- **Unbranded Support** and **Customize agent training and canned responses** — Agents use a generic identity for selected workflows and redirect program-specific questions to the platform. Standard responses and processes cannot be customized. The comparison table lists usage-based charges per minute, email and interactive voice response (IVR) session.
- **How onboarding works**, **Choose an authentication model and customize your IVR** and **Set up support workflow processes** — Stripe and the platform define scope, channels, branding, policies, escalation routes, training and launch requirements. Authentication data depends on the product and information the platform collects. Branded Support permits IVR script customization. The platform retains policy decisions, workflows outside the agreed scope and responsibility for its program’s legal and regulatory obligations.
- **Clear fraud alerts for consumer credit** — Eligible consumer credit programs can separately arrange assistance with applicant verification to clear fraud alerts. Stripe integrates the service with application and underwriting workflows so agreed handoffs occur before the platform opens a new line of credit. Identity checks and outreach depend on the alert and program requirements.
- **Email integration**, **Email addresses** and **Regulated customer notice emails** — Branded Support uses the platform’s domain. The address table distinguishes regulated notices, agent support, identity verification and multi-factor authentication messages. Platforms must set up regulated customer notice emails even without Managed Support. The guide directs them to the custom email domain and Issuing regulated customer notices guides.
- **Support emails** — Stripe uses Amazon SES to send and receive agent support and identity-verification emails. For this separate setup, the platform must add Stripe-provided DKIM keys and an MX record to `[product]support.[company-domain].com`. The November capture gives the MX value as `inbound-smtp.us-west2.amazonaws.com`.

## Related

- [[stripe]]
- [[stripe-issuing]]

## Raw Sources

- [[raw/stripe-managed-support-2026-12-29|December 29, 2026 · Managed Support]]

- [[raw/stripe-managed-support-2026-11-07|managed-support · 2026-11-07]]
