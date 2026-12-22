---
title: "Stripe — Redact personal data"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/privacy/redaction"
raw_files:
  - "stripe-privacy-redaction-2026-11-07.md"
tags: [stripe, privacy-redaction-jobs]
---

## Overview

The November 7, 2026 guide described how to use public-preview Redaction Jobs to remove access to personal data from the Dashboard and API for consumer deletion requests. It directed users to sign in to request access and to verify their integration in a sandbox before redacting live-mode objects.

## Key takeaways and detail locators

- The guide covered both sandbox and live-mode objects. Guest Customer redaction required a separate request to Support and was unavailable through the API or Dashboard. (L11–27, L139–141)
- Redaction extended to all related objects, including events and request logs. Choosing a narrower root could limit the scope. Supported roots were Customers, Payment Intents, Checkout Sessions, Setup Intents, Issuing Cards, Fraud Value List Items, Identity Verification Sessions and Charges. The guide included Identity Verification Sessions as job roots, distinct from the separate Identity redaction API. Related local payment methods were supported except vault and forward payment methods such as Adyen Pay. (L9, L37–50)
- Creating a job started validation without redacting data. The default `error` behavior required resolving every error before Run. With `fix`, automatic changes took effect at Run, and errors that could not be fixed automatically still required resolution beforehand. Depending on object state, fixes could delete a Customer or Radar value list item, cancel a PaymentIntent or VerificationSession, detach a card, or close a dispute or Issuing card. (L52–65, L103–116)
- Charges and other transactions needed a terminal state. The guide named `succeeded` and `canceled` for PaymentIntents. Most transactions had a 90-day wait from creation. Failed and sandbox transactions were eligible immediately, and refunded transactions were eligible once the refund completed. The guide advised deleting a Customer first to prevent new transactions from delaying redaction. (L63–65, L118–126)
- After successful validation, running the job irreversibly redacted the objects. Canceling left them unchanged and required a new job to try again. Redacted objects could no longer be updated or reused. Disputes on redacted transactions were automatically lost because evidence was inaccessible. Refunds were impossible after redaction, so the guide advised refunding first when both actions were requested. (L19–21, L29–33, L94–101, L128–133)
- Most jobs processed within minutes, but identifying and redacting all associated data asynchronously could take up to 30 days. The guide reported `validating` or `redacting` during that period. (L143–147)

> [!warning] Contradiction
> The Redaction Jobs API overview described selected objects as permanently inaccessible in the Dashboard and API. This guide said redacted objects were inoperable but could still display `[redacted]` or similar placeholders for personal data in both interfaces. (L29–33)

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-privacy-deletion-requests|deletion guide]] stated a 90-day wait for transactions (L25). The public-preview Redaction Jobs guide gave 90 days from creation for most transactions, with immediate eligibility for failed and sandbox transactions and eligibility after refund completion for refunded transactions (L118–126). The [[source-stripe-privacy-redaction-integration|private-preview individual redaction guide]] described a 90-day dispute window (L146). The captures do not establish which rule takes precedence.

## Related

- [[stripe]]
- [[stripe-privacy-redaction-jobs]]

## Raw Sources

- [[raw/stripe-privacy-redaction-2026-11-07|privacy/redaction · 2026-11-07]]
