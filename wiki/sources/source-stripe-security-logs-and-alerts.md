---
title: "Stripe — Security logs and alerts"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-security]
canonical_url: "https://docs.stripe.com/security/logs-and-alerts"
raw_files:
  - "stripe-security-logs-and-alerts-2026-12-29.md"
---

## December 29, 2026 · Security logs and alerts

Stripe’s private preview streams selected account activity logs to an Amazon S3 or Google Cloud Storage bucket you control, subject to destination enablement for your account. Delivery begins after configuration and excludes earlier logs, API request logs and Stripe-generated security alerts.

- Enter your email to request private preview access. Create a bucket for an enabled destination, configure the log destination with an optional path prefix and configure your tools or SIEM to read the bucket.
- Stripe delivers gzip-compressed JSONL files with one JSON object per line. Deduplicate records by activity log ID during ingestion. Restrict access under your organization’s security and privacy policies because logs can contain user identifiers and IP addresses. You control retention.
- For request-based retrieval, the separate public-preview Activity Logs API requires polling, pagination and storage of returned logs. You can use both methods.

Evidence — [[raw/stripe-security-logs-and-alerts-2026-12-29|Security logs and alerts, December 29]] · Lines 7–23 cover private preview access and destination enablement. Lines 25–34 identify monitored actions and coverage limits. Lines 36–42 cover delivery, access controls and deduplication. Lines 44–48 compare streaming with API retrieval. Lines 50–58 specify exclusions, delivery start and the setup route.

## Related

[[stripe]] · [[stripe-security]]

## Raw Sources

- [[raw/stripe-security-logs-and-alerts-2026-12-29|December 29, 2026 · Security logs and alerts]]

