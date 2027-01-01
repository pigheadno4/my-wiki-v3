---
title: "Report webhooks v1 overview | Adyen"
type: source
date_ingested: 2026-10-31
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/report-webhooks/latest/overview"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/report-webhooks/latest/overview/2026-12-27.md"
  - "adyen/api-explorer/report-webhooks/latest/overview/2026-09-15.md"
tags: [adyen, reporting, webhooks, balance-platform]
---

## Overview

The 2026-12-27 Report webhooks v1 overview says Adyen sends webhooks to notify your system when reports have been generated and are ready for download. The catalog lists one event, POST balancePlatform.report.created, with the summary “Report generated” (lines 5–7 and 11–16).

## Key takeaways

You can download reports programmatically by HTTP GET or manually from the test or live Customer Area (2026-12-27, line 9). The POST identifies the incoming notification. It does not initiate report generation or confirm that a download succeeded. The overview gives no download endpoint, credential requirements, webhook payload, acknowledgment codes or delivery guarantees (lines 5–16). The heading identifies v1 even though the URL uses latest (lines 1 and 5).

> [!info] Documentation changes
> On 2026-09-15, line 9 named the Balance Platform Customer Area and linked only to its test site. The earlier wiki summary omitted that limitation on the link. On 2026-12-27, line 9 instead links separately to the test and live Customer Areas. Both dates retain programmatic HTTP GET downloads (line 9), the Report webhooks v1 readiness notification (lines 5–7) and POST balancePlatform.report.created (lines 11–16). The revised navigation does not establish when live access became available or whether the earlier route stopped working.

## Related

- [[adyen]] · [[adyen-reporting]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 captured **Report webhooks v1** overview says [[adyen]] sends notifications when reports have been generated and are ready for download. The catalog lists one incoming `POST balancePlatform.report.created` event, summarized as “Report generated.” The URL segment `latest` is a captured route label; the page heading explicitly identifies v1, and the snapshot does not prove current version or availability. [[adyen-reporting]] [[adyen-webhooks]]

### Key takeaways · 2026-09-15

- Reports may be downloaded programmatically by HTTP GET or manually in the Balance Platform Customer Area. This overview does not supply the GET URL, authentication, report contents or event payload.
- The listed POST is an incoming report-creation webhook, not a merchant request to generate a report. It signals report readiness as described by this catalog; it does not establish successful download, financial booking, settlement, reconciliation or bank receipt.
- This short overview has no request/response schema or claims about webhook delivery, ordering, retries, deduplication, signatures or finality. Consult the event-specific reference for its payload and acknowledgment contract.

### Detail locators · 2026-09-15

- API family/version and purpose: raw lines 5–7.
- Download routes: raw line 9.
- Event catalog row: raw lines 11–16.

### Related · 2026-09-15

- [[adyen]] — provider.
- [[adyen-reporting]] — report and reconciliation context.
- [[adyen-webhooks]] — general webhook context.

## Raw Sources

- [[raw/adyen/api-explorer/report-webhooks/latest/overview/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/report-webhooks/latest/overview/2026-09-15|Captured Report webhooks v1 overview]]
