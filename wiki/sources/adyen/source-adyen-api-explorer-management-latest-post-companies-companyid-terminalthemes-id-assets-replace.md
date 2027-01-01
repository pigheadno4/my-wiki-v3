---
title: "Replace a company terminal-theme asset"
type: source
date_ingested: 2026-11-07
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/replace"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/replace/2026-12-27.md"
  - "adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/replace/2026-11-07.md"
tags: [adyen, management-api, android-terminals, terminal-themes]
---

## Overview

The 2026-12-27 Adyen Management API v3 TEST reference documents POST /companies/{companyId}/terminalThemes/{id}/assets/replace. It replaces an existing image or video in a company-owned terminal theme. If the theme lacks the specified type and model combination, replacement fails. Use /companies/{companyId}/terminalThemes/{id}/assets to create the asset instead. The endpoint is rate limited and your API credential needs Management API - Terminal themes read and write (lines 5–9, 25–32).

## Key takeaways

Both path IDs and the query parameters model and type are required. A logo requires All, and only a logo can use All. Other types require one Android terminal model. Only SFO1 and M450 support idleScreen and shopperEngagementScreen (2026-12-27 lines 36–47).

Upload a single multipart/form-data file part named file with a specific supported Content-Type. A missing or generic Content-Type yields 422. SVG requires logo with All. MP4, QuickTime, JPEG and PNG exclude All. GIF excludes SFO1 and M450. The maximum is 100 MB for SFO1 and M450 and 10 MB otherwise (lines 10–23, 50–53).

A 200 response requires model, type and a tokenized CDN URL valid for 24 hours. It does not confirm terminal application or display (lines 55–65). Error statuses and response examples appear at lines 68–213.

> [!warning] Contradiction
> Conflict between the dated video rules. The 2026-11-07 wiki correctly reported that capture’s restriction of MP4 and QuickTime to SFO1 and M450 (2026-11-07 line 15). The 2026-12-27 reference allows both for every model value except All (2026-12-27 line 15). On both dates, idleScreen and shopperEngagementScreen still require SFO1 or M450, and other models retain the 10 MB maximum (lines 21–23, 46–47, 53 in each capture). The 2026-11-07 wiki overstated the multipart restriction by requiring exactly one multipart/form-data part (wiki line 18). Both captures require a single file part named file and leave additional non-file parts unspecified (2026-11-07 and 2026-12-27 lines 10–11, 50–53). Apart from the fetch date at line 2 and the video rule at line 15, the text is unchanged, including the response fields, statuses and examples (lines 55–213 on both dates). The revision does not establish when runtime support changed.

## Related

- [[adyen]] · [[adyen-android-terminals]]

## Historical snapshot · 2026-11-07

The following summary and its line numbers refer to the 2026-11-07 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-07

This 2026-11-07 snapshot of the [[adyen]] Management API `latest` POST reference lists the v3 TEST server for replacing an **existing** image or video asset of a company-owned terminal theme. Required path IDs identify the company account and theme; required query `type` and `model` identify the existing asset pair. If that pair is absent, this replacement request fails and the separate asset-creation endpoint is needed. The credential requires **Management API - Terminal themes read and write**. The endpoint is rate limited.

### Key takeaways · 2026-11-07

- Upload exactly one multipart/form-data part named `file` with a supported, specific Content-Type; generic or missing Content-Type such as `application/octet-stream` is rejected with `422`. SVG is only for `logo` with model `All`; JPEG/PNG exclude `All`; MP4/QuickTime are only for SFO1/M450; GIF excludes SFO1/M450.
- The `model` query allows `All` only for `logo`; `idleScreen` and `shopperEngagementScreen` require SFO1/M450. Maximum upload size is 100 MB for SFO1/M450 and 10 MB for other models. The raw table owns the full screen-type descriptions and combinations.
- A `200` returns asset `model`, `type`, and tokenized CDN `url` valid for 24 hours. This is asset replacement readback, not evidence that the theme has been applied to a terminal or displayed. The `403` example shows a theme-specific logo-modification denial; `404` examples distinguish missing theme from absent asset pair.

### Detail locators · 2026-11-07

- Replacement prerequisite, media mapping, size limits, role and TEST server: raw lines 5–32.
- Required path/query fields and multipart file: lines 34–53.
- `200` response and 24-hour URL: lines 55–65; example: 95–106.
- Errors: `400` lines 68–69 and 108–118; `401` 72–73 and 120–130; `403` 76–77 and 132–144; `404` 80–81 and 146–168; `422` 84–85 and 170–188; `429` 88–89 and 190–201; `500` 92–93 and 203–213.

### Related · 2026-11-07

- [[adyen-android-terminals]] — Android terminal customization context.
- [[adyen-terminal-management]] — terminal administration.

## Raw Sources

- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/replace/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Management/latest/post/companies/(companyId)/terminalThemes/(id)/assets/replace/2026-11-07|Replace terminal-theme asset reference (2026-11-07)]]
