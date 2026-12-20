---
title: "Non-US platform tax reporting Dashboard"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/platform-tax-reporting/dashboard"
raw_files:
  - "stripe-connect-platform-tax-reporting-dashboard-2026-11-07.md"
tags: [stripe, connect, tax-reporting, dashboard, private-preview]
---

## November 2026 non-US platform tax reporting Dashboard

The November 7, 2026 [[stripe|Stripe]] guide describes a private-preview non-US seller reporting Dashboard for Administrators and Tax Analysts. Choose a jurisdiction tab, then use seller name (including partial match), merchant ID, business or activity type, email and standalone-seller filters. Tax Year excludes Australia, Tax Period applies to Australia only, and Country applies to the EU only. Filing status and TIN, VAT and BRN have independent filters. See [access and filters](../../raw/stripe-connect-platform-tax-reporting-dashboard-2026-11-07.md#L13-L38).

### Filing status

Stripe calculates the overall form status and the platform can apply filing requirements per seller. **Ready** is above threshold and ready to file. **Needs attention** is above threshold with missing or malformed required information. **Won’t file** can indicate volume below threshold or a filing override. **Exported** means included in a generated report awaiting filing. **Filed** records the platform’s submission and is terminal except rejection or correction. **Rejected** identifies a seller included in a report rejected by the tax authority. The guide says the platform provides that value for the 2024 tax season. See [filing status](../../raw/stripe-connect-platform-tax-reporting-dashboard-2026-11-07.md#L40-L51).

### Identity number status

**Verified** means checked against a database. **Verification Failed** means an attempted check found no match, and **Pending** awaits a verification result. **Platform provided** indicates a platform overwrite. **Not provided** is a missing required ID, while **Not applicable** is an absent, unnecessary ID. The filter lists **Validated** and **Failed validation**, while the detail table uses **Format validated** and **Format incorrect**. These format states have no name verification initiated. **Collected** means neither check started. See [filter labels](../../raw/stripe-connect-platform-tax-reporting-dashboard-2026-11-07.md#L34-L36) and [identity status meanings](../../raw/stripe-connect-platform-tax-reporting-dashboard-2026-11-07.md#L53-L67). This capture shows no observed authority acceptance or verification.

## Related Pages

- [[source-stripe-connect-platform-tax-reporting#November 2026 non-US platform tax reporting overview|Non-US platform tax reporting preview]]
- [[source-stripe-connect-get-started-tax-reporting#Dashboard status and follow-up|Separate US tax form Dashboard workflow]]

## Raw Sources

- [[raw/stripe-connect-platform-tax-reporting-dashboard-2026-11-07|Non-US platform tax reporting Dashboard (2026-11-07)]]
