---
title: "Stripe — Create custom columns using metadata"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/reports/metadata"
raw_files:
  - "stripe-reports-metadata-2026-11-07.md"
tags: [stripe, financial-reporting]
---

## Overview

The November 7, 2026 guide described how to select metadata columns in financial report downloads, troubleshoot missing keys and access metadata for connected account reports.

## Key takeaways and detail locators

- For reports such as Balance, Payout Reconciliation and Activity, the guide directed users to **Download** → **All Columns**. Objects with attached metadata appeared in the corresponding Metadata section. L28–35 listed the selection steps and supported object types.
- The guide described a download limit of 100 metadata keys and called the included keys the most relevant 100 defined on the corresponding objects. It also said columns were established when keys were added, up to the limit, rather than generated during export. It gave no ranking method. L39–43.
- At the limit, newer keys remained excluded even after users removed every instance of older keys from their objects. If an object had reached 100 keys and some were unused, the guide advised asking Stripe support to remove the unused keys so the required fields could appear in the download. L43–45.
- Dashboard exports of Connect account reports excluded metadata columns because keys across connected accounts could exceed 100. The guide recommended the Reporting API for access to those details. L47–49.

## Related

- [[stripe]]
- [[stripe-financial-reporting]]

## Raw Sources

- [[raw/stripe-reports-metadata-2026-11-07|reports/metadata · 2026-11-07]]
