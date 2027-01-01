---
title: "Stripe — Get started"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-security]
canonical_url: "https://docs.stripe.com/security/logs-and-alerts/get-started"
raw_files:
  - "stripe-security-logs-and-alerts-get-started-2026-12-29.md"
---

## December 29, 2026 · Get started

Stripe’s private-preview guide explains how to configure activity log delivery to Amazon S3 or Google Cloud Storage (GCS). Saving the destination stores its configuration, so confirm delivery by inspecting a file after supported account activity.

- Use the provider enabled for your Stripe account. GCS requires separate preview access. You can configure one destination per log type. Edit an existing activity log destination if one already exists.
- For S3, use a general purpose bucket with public access blocked and bucket owner enforced. Add the Dashboard policy statements without replacing existing statements. For AWS accounts created after September 2026 outside an existing AWS Organization, use advanced AWS sign-up because the new flow blocks Stripe writes. Within an AWS Organization, check resource control policies. Customer-managed KMS encryption requires separate key permissions.
- For GCS, enable public access prevention and uniform bucket-level access. Use the owning project number and preserve the prefix literally. Grant the exact Stripe service account shown for the environment Storage Object Creator and Storage Bucket Viewer (Beta) on the bucket only. Stripe caches successful ownership checks, and ownership can change between the check and object creation.
- Configure reader access separately. Decompress delivered `.jsonl.gz` files and deduplicate records using `data.id`. The filename ID identifies the file. Path dates and timestamps reflect publication for delivery in UTC. Default-valued properties such as `livemode` when false can be absent.

Evidence — [[raw/stripe-security-logs-and-alerts-get-started-2026-12-29|Get started, December 29]] · Lines 9–33 cover private-preview access and prerequisites. Lines 35–89 cover AWS policies, S3 bucket settings, destination fields and KMS permissions. Lines 91–126 cover GCS setup, environment-specific roles and ownership checks. Lines 128–157 cover saving, delivery verification, object paths, JSONL records and SIEM ingestion. Lines 159–172 cover troubleshooting and safe escalation.

## Related

[[stripe]] · [[stripe-security]]

## Raw Sources

- [[raw/stripe-security-logs-and-alerts-get-started-2026-12-29|December 29, 2026 · Get started]]

