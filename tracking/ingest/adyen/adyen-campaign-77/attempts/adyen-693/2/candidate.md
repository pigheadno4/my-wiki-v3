---
title: "Adyen · Generate HAR file"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/create-har-file"
raw_files:
  - "adyen/docs/online-payments/create-har-file/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen Support may ask you for a browser-generated HTTP Archive (HAR) file when you report a front-end integration issue. The file records webpage network requests and can help Support diagnose rendering or performance problems with Web Drop-in or Components (lines 17–21).

## Key takeaways

Open the payments page containing Drop-in or Components, use your browser’s developer tools, reproduce the issue and save the recorded requests as a HAR file. In Chrome’s Network tab, ensure Record is red, check Preserve log and clear existing logs before reproducing the issue. Then select Save as HAR with Content (lines 33–53). In Firefox’s Network tab, recording starts automatically as you interact with the browser. After reproducing the issue, right-click under the File column and select Save All as HAR (lines 62–73). Safari uses Web Inspector’s Network tab and Export, with instructions for enabling the Develop menu if hidden (lines 82–96). Internet Explorer uses F12, Network and Save with the .har file type (lines 105–117). In Edge, press F12, reproduce the issue and press Ctrl+S to export the requests (lines 126–136).

HAR files can contain cookies, passwords, credit card numbers and other information downloaded or submitted during recording. Before sending the file to Adyen, remove sensitive information or encrypt it (line 31). If you are unsure how to remove sensitive information, send Support a password-protected ZIP containing the HAR and provide your email address separately. Support will contact you at that address to obtain the password (lines 55–60, 75–80, 98–103, 119–124 and 138–143).

> [!info] Scope and limitations
> The December 27 guide describes how to record browser network requests for troubleshooting Web Drop-in or Components. Its browser list does not establish checkout compatibility for particular browser versions, and a HAR recording alone does not confirm a payment outcome (lines 19–29, 33–53 and 126–136).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/online-payments/create-har-file/2026-12-27|December 27, 2026 snapshot]]
