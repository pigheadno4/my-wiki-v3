---
title: "Braintree Dispute evidence requirements (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/disputes/evidence-requirements/node"
raw_files:
  - "braintree/docs/guides/disputes/evidence-requirements/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The unversioned Node.js guide covers API dispute management for merchants with Control Panel dispute access. For listed fraud and nonreceipt reason codes, including empty codes, categorize each piece of compelling evidence and use the required file or text format. Lines 31–84 cover the four card brands, refund handling, Discover’s April 17, 2026 transition and category restrictions.

Finalize before the reply-by date or Braintree will not forward the response to the bank. Without a timely response, Braintree sends an acceptance on the merchant’s behalf and the merchant loses the right to contest (lines 17, 161).

The Node example (lines 137–158) omits a required supporting item for `PRIOR_NON_DISPUTED_TRANSACTION_ID` (line 116). The IP address note in line 112 is not a separate evidence option.

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/guides/disputes/evidence-requirements/node-2026-12-26|December 26, 2026 website snapshot]]
