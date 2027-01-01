---
title: "Stripe Issuing — Real-time authorizations quickstart"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart"
raw_files:
  - "stripe-issuing-controls-real-time-authorizations-quickstart-2026-11-07.md"
tags: [stripe, issuing, authorizations, webhooks, stripe-cli]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] quickstart builds a synchronous webhook for real-time Issuing authorization decisions. Configure the endpoint in Issuing settings, read the Event data, and filter for `issuing_authorization.request`. The guide describes a JSON decision body with Boolean `approved` and says to send `Content-Type: application/json`. After two seconds without a decision, Stripe applies the configured timeout settings. See [[stripe-issuing#Authorizations and transactions]], the [[source-stripe-issuing-controls-real-time-authorizations|full response and fallback guide]], and [[source-stripe-api-events-types#Selection and preview scope|explicit event selection]] (quickstart raw lines 241–261 and 442–448).

## Local forwarding and signed events

- Run the sample server locally and forward sandbox events with the Stripe CLI. The examples target port 4242 at `/webhook`, or `/webhook.php` for PHP. The test command `stripe trigger issuing_authorization.request` simulates a request with a mocked Event. See [[source-stripe-cli-reference#Webhook commands|general CLI webhook commands]] for separate command semantics (quickstart raw lines 263–363).
- Verify the unchanged raw request body with the `Stripe-Signature` header and the endpoint’s unique signing secret. Workbench supplies the configured endpoint secret. For local CLI forwarding, `stripe listen` supplies the local signing secret. The guide lists a wrong header, mismatched secret, and parsed body instead of raw bytes as common verification errors (raw lines 369–395).
- The archived Node sample interleaves `express.raw` and `express.json` handler variants. The verification guidance above specifically requires the raw body. The direct-response guide describes sending the Stripe-specific decision after verification and gives the complete response contract (quickstart raw lines 379–391, 466–500).

## Example scope

The language examples illustrate HTTP 200, a JSON approval decision, and a `2022-08-01` response header. The Node example uses `pending_request.amount`, and other examples compare the top-level `amount`, with differing comparisons and thresholds. The [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization object]] and the full response guide describe the pending-request field separately. The [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization JSON response|March 2025 Basil changelog]] covers versioned JSON negotiation. The quickstart finishes with separate production deployment and CLI navigation (quickstart raw lines 442–500, 597–604, 644–647, 685–695, 734–750, and 797–815).

## Raw Sources

- [[raw/stripe-issuing-controls-real-time-authorizations-quickstart-2026-11-07|November 7, 2026 capture]]
