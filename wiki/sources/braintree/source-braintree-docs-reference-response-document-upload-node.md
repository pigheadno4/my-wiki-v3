---
title: "Braintree Document upload response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/document-upload/node"
raw_files:
  - "braintree/docs/reference/response/document-upload/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The 2026-12-26 Braintree Node.js reference describes the server-side `Document Upload` response that `Document Upload: Create` returns directly or within a successful result object (lines 5–9).

Uploaded documents are temporary. The file will be deleted after the date in `expiresAt`, which the reference lists as a string (lines 17–19). It gives no fixed retention period. The `kind` attribute always has the value `EVIDENCE_DOCUMENT` (lines 25–27).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/response/document-upload/node-2026-12-26|December 26, 2026 website snapshot]]
