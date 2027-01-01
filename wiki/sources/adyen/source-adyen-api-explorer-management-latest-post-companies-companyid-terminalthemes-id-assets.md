---
title: "Adyen Management API: Add a terminal-theme asset"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/2026-11-07.md"
tags: [adyen, management-api, terminal-management, terminal-themes]
---

## Overview

The December 27, 2026 Management API v3 TEST reference documents POST /companies/{companyId}/terminalThemes/{id}/assets for adding an image or video to a company-owned terminal theme. The endpoint is rate limited. Your API credential needs the Management API - Terminal themes read and write role (lines 5–7, 25–30).

## Key takeaways

Both path identifiers and the type and model queries are required. Use All only for logo, which requires All. Other types require one Android model. Only SFO1 and M450 support idleScreen and shopperEngagementScreen (December 27, lines 34–45).

Upload one required multipart/form-data part named file. SVG is limited to logo with All. MP4, QuickTime, JPEG/JPG and PNG exclude All. GIF excludes SFO1 and M450. The maximum is 100 MB for SFO1 and M450 and 10 MB otherwise. A generic or missing file Content-Type causes 422 (lines 9–21, 48–51).

If the theme already has that type/model pair, adding fails. Use /companies/{companyId}/terminalThemes/{id}/assets/replace instead (line 23). The 201 Created response requires model, type and a tokenized CDN URL valid for 24 hours. Creation does not establish device display (lines 55–63). Error statuses and examples appear at lines 66–210.

> [!warning] Contradiction
> Conflict between the documented video restrictions. The November 7, 2026 wiki accurately reflected the November 7 capture, which limited video/mp4 and video/quicktime to SFO1 and M450 (line 13). The December 27, 2026 capture permits both for every model value except All (line 13). The broader media rule leaves idleScreen and shopperEngagementScreen restricted to SFO1 and M450 and leaves the 10 MB maximum in place for other models (November 7 and December 27, lines 21, 44–45, 51). Apart from the fetch date at line 2, only line 13 changed. Both captures retain the same operation, other media rules, duplicate handling, access requirements, request and response tables and examples (lines 5–12, 14–210 on both dates). Neither establishes when runtime support changed or whether a live upload would succeed.

## Related

- [[adyen]] · [[adyen-terminal-management]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

Captured Management API v3 reference for adding an image or video asset to the terminal theme identified by theme `id` under company account `companyId`. See [[adyen]] and [[adyen-terminal-management]].

### Key takeaways · 2026-11-07

- Required query `type` selects a screen type or element and required `model` selects the Android terminal model; the request uses multipart/form-data with one required `file` part declaring a supported Content-Type. The permitted type/model/media combinations are constrained: `logo` uses `All`, while certain screen types and video are limited to SFO1 or M450. Consult the raw mapping before uploading.
- Asset size is at most 100 MB for SFO1/M450 or 10 MB for other models. Generic or missing file Content-Type is rejected with `422`. An existing asset for the same type/model combination makes this add request fail; use the separate replace endpoint.
- The credential needs **Management API - Terminal themes read and write**. The endpoint is rate limited; the captured server is `https://management-test.adyen.com/v3`.
- `201` returns required `model`, `type` and tokenized CDN `url`, with the URL valid for 24 hours. Asset creation and a returned URL do not themselves state that the theme was applied to terminals or displayed on devices.

### Detail locators · 2026-11-07

- Type/model media restrictions, size and duplicate behavior: raw lines 5–23.
- Credential, server, required path/query and file fields: raw lines 25–51.
- `201` schema and 400, 401, 403, 404, 422, 429, 500 errors: raw lines 53–91; response examples: lines 93–210.

### Related · 2026-11-07

- [[adyen-terminal-management]]

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/2026-11-07|Management API v3 terminal-theme asset add reference]]
