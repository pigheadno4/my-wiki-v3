---
title: "Braintree Dispute file evidence request (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/request/dispute/add-file-evidence/node"
raw_files:
  - "braintree/docs/reference/request/dispute/add-file-evidence/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The December 26, 2026 unversioned Node.js request reference describes how merchants with Control Panel dispute access attach files to an open dispute. First create an `EVIDENCE_DOCUMENT` upload, then pass its ID and the dispute ID to `gateway.dispute.addFileEvidence`. Success returns the evidence object. Otherwise, check validation errors (lines 9–43, 57–59).

For disputes requiring compelling evidence, categorize every item. Additional validation may depend on the dispute reason code (lines 61–80, 96–109).

Each file is limited to 4 MB. The default total is 5 MB per dispute, though some disputes allow more. Check the Control Panel or `remaining_file_evidence_storage` for remaining capacity (lines 82–86, repeated at 88–92).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/request/dispute/add-file-evidence/node-2026-12-26|December 26, 2026 website snapshot]]
