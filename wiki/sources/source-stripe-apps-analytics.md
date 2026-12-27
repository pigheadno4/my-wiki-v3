---
title: "Stripe — App analytics for public marketplace apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/analytics"
raw_files:
  - "stripe-stripe-apps-analytics-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide documented Dashboard and Reporting API access to public app installation and marketplace listing metrics. It explained how to interpret the reports, track installation events in real time and identify current users.

## Key takeaways and detail locators

- The Dashboard summarized percentage reports as averages and other reports as sums over the selected period. Comparison badges depended on sufficient historical data. Chart resolution varied with the date range, and CSV exports offered higher-resolution data. Developers could select a report and date range from the app’s Analytics tab. (L9–25)
- The export table identified daily installs (`apps.install_events.1`), daily uninstalls (`apps.uninstall_events.1`), cumulative installs minus uninstalls (`apps.total_installs.1`), daily listing views (`apps.listing_views.1`) and unique merchants visiting the listing (`apps.unique_listing_views.1`). The Reporting API example supplied a report type and interval boundaries to `/v1/reporting/report_runs`. (L27–37, L50–60)
- Stripe defined leads as logged-in merchants who visited the marketplace. Install conversion (`apps.lead_conversion_rate.1`) divided new installs in the last 30 days by leads in those same 30 days. Install churn (`apps.churn_rate.1`) divided uninstalls in the last 30 days by active installs 30 days ago. Both ratios were multiplied by 100. (L38–40, L48)
- Listing page views growth (`apps.lead_velocity_rate.1`) subtracted last month’s leads from this month’s leads, divided the difference by last month’s leads and multiplied by 100. Early values could be high. Stripe recommended considering data at least 60 days after the first non-null point. (L39–42)
- Reports could lag by up to 48 hours. For real-time tracking of app or extension installs and uninstalls, the guide described webhooks that supplied account IDs and event times. (L44–46, L73–84)
- The app’s Installs dialog listed current users. Reinstalling updated the `installed` column to the latest install time. The guide also directed developers to the Connect List API for current app users and, where applicable, Connect extension users. (L62–64, L86–90)

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-analytics-2026-11-07|stripe-apps/analytics · 2026-11-07]]
