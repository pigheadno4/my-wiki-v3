---
title: "Stripe Configure Billing Scripts in Dashboard"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/scripts/configure"
raw_files:
  - "stripe-extensions-scripts-monitor-and-debug-2026-11-07.md"
  - "stripe-billing-scripts-configure-2026-11-07.md"
tags: [stripe, billing, scripts, dashboard, workbench]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-scripts|Billing Scripts]] guide uses **Settings → Billing → Billing customizations** for Stripe-authored and uploaded scripts. Configuration and saving require the Super Administrator, Admin or Developer role. First script setup installs the Stripe Billing Extensions app in the background. The separate app-install role list is Super Administrator, Administrator, Owner or Developer (raw lines 7–17).

## Activate and revert

For the target Billing behavior, select **Customize**, choose the script, pick a version, set configuration options, then save and confirm activation. New accounts default to the latest version. The guide describes activation as immediate across the account. Choose **Default**, save and confirm to revert to standard behavior immediately. Configuration fields depend on the chosen script (raw lines 25–47).

## Monitor and handle failure

On a subscription or invoice, use **Activity → Extension runs** for recent executions on the object. Workbench's Extension runs tab shows account-wide execution, billing object, success or failure, and inputs and outputs. Filter by status, error type or related object. If a script returns an invalid result, throws or times out, Stripe uses standard functionality for the operation that failed (raw lines 19–23 and 49–69).

The separately scoped November [[source-stripe-billing-scripts-stripe-authored-proration|Stripe-authored proration guide]] reserves the right, during preview, to use default functionality, pause subscription processing, or both if customization fails or causes harm ([authored proration raw, line 13](../../raw/stripe-billing-scripts-stripe-authored-proration-2026-11-07.md#L13)).

### November 2026 Stripe script monitoring and debugging

The November 7 monitoring guide says a user-authored Billing script fails if it exceeds 500 ms, throws or returns a result that violates the extension's validation. A failed run falls back to standard functionality for the affected operation. Errors in Stripe-authored scripts or Stripe infrastructure return HTTP 500. Workbench **Extension runs** shows status, inputs, output, timestamps and error details (monitoring raw lines 9–33).

The guide scopes failure notifications to Billing extensions. Email defaults on for the installed account and can be disabled in communication preferences. Stripe sends at most one email per extension per UTC calendar day, tracking live and sandbox failures separately. Subscribe an event destination to `v2.extend.extension_run.failed`, linked at `2026-07-29.preview`, and retrieve the full event through [[source-stripe-api-v2-core-events-retrieve#Retrieve a recent Event by ID|Core Events v2 Retrieve]] before processing the thin notification. The full event contains the failed-run details and Workbench URL and can also trigger a Workflow (monitoring raw lines 35–49).

The [[source-stripe-extensions-custom-actions-build-with-script#Timeout, retries and diagnostics|managed Workflows action guide]] separately references the same failure event in its run diagnostics. Keep the monitoring guide's Billing-only notification statement and the independent Workflows retry rules scoped to their respective captures (monitoring raw lines 23 and 35–49; Workflows script raw lines 823–833).

## Related Pages

- [[stripe-billing-scripts]] — Billing script application and configuration.
- [[source-stripe-billing-scripts]] — Script overview.
- [[source-stripe-billing-scripts-stripe-authored]] — Stripe-authored script catalog.
- [[source-stripe-billing-scripts-author-your-own]] — User-authored script development.
- [[stripe-subscriptions-prorations]] — Standard proration behavior and optional script routes.

## Raw Sources

- [[raw/stripe-extensions-scripts-monitor-and-debug-2026-11-07|November 2026 capture]]

- [[raw/stripe-billing-scripts-configure-2026-11-07|Stripe guide captured November 7, 2026]]
