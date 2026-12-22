---
title: "Stripe — Managed Support"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/managed-support"
raw_files:
  - "stripe-managed-support-2026-11-07.md"
tags: [stripe, issuing]
---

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

- [[raw/stripe-managed-support-2026-11-07|managed-support · 2026-11-07]]
