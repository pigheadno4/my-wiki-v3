---
title: "Stripe security and integration security"
type: concept
category: technology
tags: [stripe, security, pci-dss]
---

## Overview

Stripe describes how it protects its infrastructure and the payment data it handles. Its integration guide separately describes how the design of an integration affects the responsibilities of the business using it.

## Sources

- [[source-stripe-tls-certificates]] — TLS certificate guide covering API client trust bundles, pinning restrictions and root certificate rotation notices.

- [[source-stripe-security]] — Organization-wide security overview covering PCI certification and merchant assistance, compliance reports, product safeguards, card vault isolation and internal access controls.
- [[source-stripe-security-guide]] — Integration security guide covering merchant PCI attestation, transport and webhook security, product-specific CSP directives and cross-origin isolation support as of November 7, 2026.
- [[source-stripe-security-python-client-pgp-key]] — Python client library PGP key guide covering the published key identity and GPG file encryption example.

## Related

- [[stripe-api-keys]]
- [[stripe-sdks]]
- [[stripe]]

## December 2026 documentation

- [[source-stripe-payments-compliance-and-security#December 29, 2026 · Payment compliance and security|Payment compliance and security]] — Stripe online payment authentication guide covering when to use checkout 3DS, standalone 3DS or imported 3DS results based on who authenticates the cardholder and processes the payment.
- [[source-stripe-security-logs-and-alerts#December 29, 2026 · Security logs and alerts|Security logs and alerts]] — Stripe private preview guide to streaming account activity logs to Amazon S3 or account-enabled Google Cloud Storage, with ID-based deduplication, no backfill and no API request logs or Stripe-generated security alerts.
- [[source-stripe-security-logs-and-alerts-get-started#December 29, 2026 · Get started|Get started]] — Stripe private-preview setup guide for one activity log destination per log type in Amazon S3 or Google Cloud Storage, covering bucket permissions and how to verify delivery after supported activity.

- [[source-stripe-account-approvals#December 29, 2026 · Set up two-party approvals|Set up two-party approvals]] — Stripe two-party approvals guide covering when administrators can require review of approval rule changes and Subscription API creation or cancellation, and how to verify execution.
- [[source-stripe-activity-logs#December 29, 2026 · Activity logs|Activity logs]] — Activity Logs preview guide covering how to include member accounts in organization audits with `logs_from` on `2026-11-18.preview` or a later supporting version.

- [[source-stripe-security-guide#December 29, 2026 · Integration security guide|Integration security guide]] — Stripe integration security guide covering PCI compliance, TLS, webhook security and when Connect embedded components can omit the CSP style hash.
