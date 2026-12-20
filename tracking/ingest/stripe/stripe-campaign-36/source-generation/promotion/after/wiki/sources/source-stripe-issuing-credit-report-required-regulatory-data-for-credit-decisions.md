---
title: "Stripe Issuing — Report regulatory data for credit decisions"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/report-required-regulatory-data-for-credit-decisions"
raw_files:
  - "stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions-2026-11-07.md"
tags: [stripe, issuing, credit-underwriting, regulatory-reporting, files]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes the File upload and CreditUnderwritingRecord handoff for Issuing platforms subject to additional regulatory reporting. The documented file requirement applies to those platforms. See [[stripe-issuing#Overview]] and the separate [[source-stripe-issuing-credit-report-credit-decisions-and-manage-aans|credit decisions and notices workflow]] (regulatory guide raw lines 5–13).

## File and decision record

1. Upload a JSON File with `purpose=issuing_regulatory_reporting`. The document shows a `connect_account_id` and a `required_regulatory_reporting` object containing the applicable keys and values. The displayed `marketing_channel`, `digital_native`, and `mailing_list_size` are example keys in a schematic example. See [[source-stripe-api-files-create#Purpose and optional File Link|Files Create purpose and upload scope]], whose separate capture also lists this purpose (regulatory guide raw lines 15–29 and Files Create raw lines 48–73).
2. Pass the returned File ID as `regulatory_reporting_file` for application-based decision reporting and proactive credit decisions. For a correction, include it when correcting previously reported regulatory data. The guide describes it as optional for other corrections (regulatory guide raw lines 9–13).

## Configuration readback

Both the Testing and Live views in the capture show the sampled platform as unconfigured for additional reporting and point to Support for an apparent configuration error. The capture provides no platform-specific field list for configured accounts (raw lines 31–39).

## Raw Sources

- [[raw/stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions-2026-11-07|November 7, 2026 capture]]
