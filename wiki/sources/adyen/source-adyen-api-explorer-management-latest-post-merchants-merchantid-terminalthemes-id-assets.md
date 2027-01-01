---
title: "Adyen Management API: add a merchant terminal-theme asset"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/2026-11-07.md"
tags: [adyen, management-api, terminal-management, terminal-themes]
---

## Overview

The December 27, 2026 Management API v3 TEST reference documents POST /merchants/{merchantId}/terminalThemes/{id}/assets for adding an image or video to a merchant account’s terminal theme. The endpoint is rate limited. Your API credential needs the Management API - Terminal themes read and write role (lines 5–7, 25–30).

## Key takeaways

Specify the merchant account and theme IDs in the path and the required type and model in the query. Only logo uses All, and logo requires All. Other screen types require one Android model. Only SFO1 and M450 support idleScreen and shopperEngagementScreen (December 27, lines 34–45).

Upload one multipart/form-data file part named file with a specific supported Content-Type. MP4, QuickTime, JPEG and PNG allow every model value except All. SVG requires logo with All. GIF excludes SFO1 and M450. The maximum is 100 MB for SFO1 and M450 and 10 MB otherwise. A missing or generic part Content-Type produces 422 (lines 9–21, 48–51).

An existing type/model pair in the theme makes the add request fail. Use /merchants/{merchantId}/terminalThemes/{id}/assets/replace instead (line 23). A 201 Created response requires model, type and a tokenized CDN URL valid for 24 hours. Creation does not establish device display (lines 55–63).

> [!warning] Contradiction
> Conflict between the dated video rules. On 2026-11-07, line 13 restricted MP4 and QuickTime to SFO1 and M450. The November wiki accurately summarized that restriction for its date, but it no longer describes the 2026-12-27 reference. Line 13 now permits both formats for every model value except All. On both dates, lines 44–45 still restrict idleScreen and shopperEngagementScreen to SFO1 and M450 and reserve All for logo. Apart from the fetch date at line 2, all other text is unchanged, including the other media rules, size limits, duplicate handling, credential role, TEST server, parameter and response tables and examples (2026-11-07 and 2026-12-27, lines 1, 3–12 and 14–210). The examples at lines 93–210 on both dates do not demonstrate video acceptance. Neither capture establishes whether or when runtime video support changed.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This captured Management API v3 reference adds an image or video asset to a terminal theme owned by the merchant account identified by `merchantId`; `id` identifies the theme. [[adyen]] [[adyen-terminal-management]]

### Key takeaways · 2026-11-07

- Required query parameters `type` and `model` choose the screen element and Android terminal model. Upload the asset as multipart/form-data with one required `file` part declaring a supported, specific Content-Type. The type/model/media combinations are constrained: `logo` uses `All`; `idleScreen`, `shopperEngagementScreen`, and video are limited to SFO1 or M450. See the raw mapping for the remaining image formats and model constraints.
- The size limit is 100 MB for SFO1 or M450, and 10 MB for other models. A generic or missing file Content-Type is rejected with `422`. Adding a duplicate `type`/`model` combination fails; use the separate replace endpoint.
- The credential needs **Management API - Terminal themes read and write**. This endpoint is rate limited; the captured server is `https://management-test.adyen.com/v3`.
- `201 Created` returns required `model`, `type`, and a CDN `url` with a token query parameter, valid for 24 hours. The creation response does not establish that a theme has been applied to a terminal or displayed on a device.

### Detail locators · 2026-11-07

- Purpose, media mapping, limits, duplicate behavior and credential role: raw lines 5–27.
- Test server, required path and query parameters, and multipart file field: raw lines 29–51.
- `201` response schema, error statuses and illustrative response bodies: raw lines 53–210, including duplicate and file-size `422` examples at lines 157–185.

### Related · 2026-11-07

- [[adyen-terminal-management]] — Terminal fleet administration and theme context.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/merchants/(merchantId)/terminalThemes/(id)/assets/2026-11-07|Management API v3 merchant terminal-theme asset add reference]]
