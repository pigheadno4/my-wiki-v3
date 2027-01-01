---
title: "PayPal developer portal · Agent Ready overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/agent-ready/overview"
raw_files:
  - "paypal-new/agent-ready/overview-2026-12-26.md"
  - "paypal-new/agent-ready/overview-2026-07-15.md"
tags: [paypal, agentic-commerce]
---

## Overview

Agent Ready connects Braintree and PayPal merchants to AI shopping assistants that handle product discovery and orchestrate checkout on customers’ behalf.

- For ChatGPT Apps, the Agentic Commerce Protocol (ACP) lets customers authorize PayPal. The app receives a delegated token for processing through Braintree.
- For Google AI Mode and Gemini, the Universal Commerce Protocol (UCP) uses Google Pay. Braintree merchants process a single-use token from Google. PayPal merchants forward Google’s encrypted credential through Orders v2 for PayPal to decrypt and process.

Lines 51–54 compare merchant fit and credential handling. The guide recommends the Google paths for Braintree merchants already using Google Pay and PayPal merchants with Google Pay enabled on direct, connected, or embedded integrations.

## Changes since July 15, 2026

July lines 9–16 and 41–44 describe ACP and UCP through Braintree. December lines 13–21 and 51–54 retain both paths and add a PayPal UCP path for Google AI Mode and Gemini that sends encrypted Google Pay credentials to PayPal through Orders v2.

## Related

- Company [[paypal]]
- Topic [[agentic-commerce]]

## Raw Sources

- [[raw/paypal-new/agent-ready/overview-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/agent-ready/overview-2026-07-15|July 15, 2026 comparison snapshot]]
