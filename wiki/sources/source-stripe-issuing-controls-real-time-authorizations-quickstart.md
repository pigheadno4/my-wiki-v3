---
title: "Stripe Issuing — Real-time authorizations quickstart"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/controls/real-time-authorizations/quickstart"
raw_files:
  - "stripe-issuing-controls-real-time-authorizations-quickstart-2026-12-29.md"
  - "stripe-issuing-controls-real-time-authorizations-quickstart-2026-11-07.md"
tags: [stripe, issuing, authorizations, webhooks, stripe-cli]
---

## December 29, 2026 · Set up and manage real-time authorizations

Configure a synchronous webhook in Stripe Issuing settings to approve or decline purchase authorization requests. If Stripe receives no decision within 2 seconds, it automatically approves or declines the Authorization according to your timeout settings.

- Filter the Event body for `issuing_authorization.request`. To return a decision in the response body, set `Content-Type` to `application/json`. The examples return a Boolean `approved` and show `Stripe-Version` set to `2022-08-01`.
- For local sandbox forwarding, use Stripe CLI v1.51.0 or later with `stripe listen --all-snapshot --forward-to localhost:4242/webhook` or `/webhook.php` for PHP. Verify the raw body with `Stripe-Signature` and the signing secret from `stripe listen` for local forwarding or Workbench for the configured endpoint. The Node capture interleaves raw and parsed handlers. A parsed body can break verification.

November 7, 2026 showed `stripe listen --forward-to` without a stated CLI minimum. December 29, 2026 specifies CLI v1.51.0 or later and adds `--all-snapshot` to both forwarding examples. The mocked trigger and synchronous JSON response and timeout instructions remain unchanged (November lines 241–261, 333–363, December lines 257–277, 349–381). December aligns the approval examples on `pending_request.amount <= 1000`, which Node already used in November. This is sample business logic (November lines 444, 494, 599, 646, 689, 743, 801, December lines 463, 513, 618, 665, 708, 761, 819).

Evidence — [[raw/stripe-issuing-controls-real-time-authorizations-quickstart-2026-12-29|Set up and manage real-time authorizations, December 29]] · Configure your endpoint through Respond to the request, lines 257–277. Local testing and signature verification, lines 349–413. Ruby and Node handlers, lines 447–519. Other decision examples, lines 616–623, 663–666, 704–714, 752–769, 815–824.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] quickstart builds a synchronous webhook for real-time Issuing authorization decisions. Configure the endpoint in Issuing settings, read the Event data, and filter for `issuing_authorization.request`. The guide describes a JSON decision body with Boolean `approved` and says to send `Content-Type: application/json`. After two seconds without a decision, Stripe applies the configured timeout settings. See [[stripe-issuing#Authorizations and transactions]], the [[source-stripe-issuing-controls-real-time-authorizations|full response and fallback guide]], and [[source-stripe-api-events-types#Selection and preview scope|explicit event selection]] (quickstart raw lines 241–261 and 442–448).

## Local forwarding and signed events

- Run the sample server locally and forward sandbox events with the Stripe CLI. The examples target port 4242 at `/webhook`, or `/webhook.php` for PHP. The test command `stripe trigger issuing_authorization.request` simulates a request with a mocked Event. See [[source-stripe-cli-reference#Webhook commands|general CLI webhook commands]] for separate command semantics (quickstart raw lines 263–363).
- Verify the unchanged raw request body with the `Stripe-Signature` header and the endpoint’s unique signing secret. Workbench supplies the configured endpoint secret. For local CLI forwarding, `stripe listen` supplies the local signing secret. The guide lists a wrong header, mismatched secret, and parsed body instead of raw bytes as common verification errors (raw lines 369–395).
- The archived Node sample interleaves `express.raw` and `express.json` handler variants. The verification guidance above specifically requires the raw body. The direct-response guide describes sending the Stripe-specific decision after verification and gives the complete response contract (quickstart raw lines 379–391, 466–500).

## Example scope

The language examples illustrate HTTP 200, a JSON approval decision, and a `2022-08-01` response header. The Node example uses `pending_request.amount`, and other examples compare the top-level `amount`, with differing comparisons and thresholds. The [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Authorization object]] and the full response guide describe the pending-request field separately. The [[source-stripe-api-issuing-authorizations-object#March 2025 Basil Issuing authorization JSON response|March 2025 Basil changelog]] covers versioned JSON negotiation. The quickstart finishes with separate production deployment and CLI navigation (quickstart raw lines 442–500, 597–604, 644–647, 685–695, 734–750, and 797–815).

## Raw Sources

- [[raw/stripe-issuing-controls-real-time-authorizations-quickstart-2026-12-29|December 29, 2026 · Set up and manage real-time authorizations]]

- [[raw/stripe-issuing-controls-real-time-authorizations-quickstart-2026-11-07|November 7, 2026 capture]]
