---
title: "Stripe — Redaction API integration guide"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/privacy/redaction-integration"
raw_files:
  - "stripe-privacy-redaction-integration-2026-11-07.md"
tags: [stripe, privacy-redaction-jobs]
---

## Overview

The November 7, 2026 guide described an invitation-only private preview for handling right-to-be-forgotten requests by identifying customer-related resources, requesting irreversible redaction for each resource and deleting the Customer after redacting associated transactions.

## Key takeaways and detail locators

- The guide recommended using an existing internal customer mapping or finding object IDs through the API, Dashboard or Sigma. Customer ID searches covered charges, PaymentIntents, SetupIntents and Checkout Sessions. The API could neither retrieve guest customers nor filter VerificationSessions by customer information. Dashboard searches used `is:guest` or `is:verification_session` alongside a name or email. Guest customer redaction required contacting Support. VerificationSessions also had a Dashboard redaction action. (L19–74, L192–203, L225–227)
- Redacting an Issuing cardholder also redacted all associated cards. Alternatively, integrations could identify cards individually. Radar users who included customer details in rules needed to find matching value lists and redact each matching `rsli_...` item. (L76–110)
- The beta lacked client library support. The guide required direct HTTP requests with the beta version in the `Stripe-Version` header. Its POST examples used `2026-10-28.preview; redaction_api_beta=v1;` with each resource’s `/redact` endpoint. (L112–126, L148–223)
- Redaction covered dependent objects, including events and request logs, and extended across the API, Dashboard and reports. The guide described `redaction.status` moving from `processing` to `redacted`, typically within minutes but potentially taking up to seven days. Personal fields received placeholders and metadata was redacted. Objects could no longer be updated or used. (L11–15, L114–138)

> [!warning] Contradiction
> This guide explicitly retained API and Dashboard access to masked objects after individual redaction (L15). The Redaction Jobs API described selected objects as permanently inaccessible. The guide did not explain how the two workflows relate.

- A `processing` PaymentIntent returned 400 on redaction. The guide required waiting for `succeeded` or `requires_payment_method`. Pending refunds and disputes in `submitted` or `unsubmitted` could not be redacted. Associated transactions had to wait for refunds to succeed or fail and disputes to finish. (L140–144)
- Transactions had a 90-day dispute window before redaction eligibility. Any requested refund had to come first because the Refunds API could not refund a redacted transaction. Customers could still dispute redacted transactions. Stripe marked those disputes `lost` by default and merchants could not respond. (L146)
- Deleting a Customer required prior redaction of all associated transactional objects. For active subscriptions, the guide directed users to cancel the subscription before deleting its Customer. It described Subscription objects as containing no customer PII and therefore ineligible for redaction. This process left subscription invoices unredacted. The guide referred readers to separate deletion guidance without specifying the invoice procedure. (L229–244)

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-privacy-deletion-requests|deletion guide]] stated a 90-day wait for transactions (L25). The [[source-stripe-privacy-redaction|public-preview Redaction Jobs guide]] gave 90 days from creation for most transactions, with immediate eligibility for failed and sandbox transactions and eligibility after refund completion for refunded transactions (L118–126). The private-preview individual redaction guide described a 90-day dispute window (L146). The captures do not establish which rule takes precedence.

## Related

- [[stripe]]
- [[stripe-privacy-redaction-jobs]]

## Raw Sources

- [[raw/stripe-privacy-redaction-integration-2026-11-07|privacy/redaction-integration · 2026-11-07]]
