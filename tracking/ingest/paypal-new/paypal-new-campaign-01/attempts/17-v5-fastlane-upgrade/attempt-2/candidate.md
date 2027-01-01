---
title: "PayPal developer portal · Upgrade to Fastlane on the v5 route"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/fastlane/upgrade"
raw_files:
  - "paypal-new/v5/fastlane/upgrade-2026-12-26.md"
  - "paypal-new/v5/fastlane/upgrade-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

This BETA JavaScript SDK v5 guide covers adding Fastlane to an existing PayPal or card integration using Orders v2. Developers need a sandbox business account and should verify that Fastlane and Vault are enabled (lines 9–46).

After email lookup, buyers with Fastlane profiles must authenticate by mobile one-time password before Fastlane retrieves saved details, reversing the concept’s member-flow sequence. Missing profiles and failed or cancelled authentication lead to guest checkout (lines 72–110). For guest payment and billing collection, PayPal integrations use quickstart and card integrations retain their existing flow (lines 186–190, 476–478).

The sandbox server examples submit the client’s single-use token with `CAPTURE` intent. Production depends on the business account meeting Fastlane requirements (lines 244–260, 318–326, 480–496, 554–562).

## Changes since July 15, 2026

December adds explicit BETA and JavaScript SDK v5 badges and corrects the malformed client ID placeholders in both upgrade examples (July lines 5–9, 45, 323 and December lines 9–16, 64, 344). Both captures require authentication before saved information retrieval and distinguish guest collection by integration type (July lines 63, 169, 341, 457 and December lines 82, 188, 362, 478).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/v5/fastlane/upgrade-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/fastlane/upgrade-2026-07-15|July 15, 2026 comparison snapshot]]
