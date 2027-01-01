---
title: "PayPal developer portal · Log in with PayPal button construction"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/log-in/build-button"
raw_files:
  - "paypal-new/log-in/build-button-2026-12-26.md"
  - "paypal-new/log-in/build-button-2026-07-15.md"
tags: [paypal, login-with-paypal]
---

## Overview

Developers can manually build a **Log in with PayPal** button using a custom design or PayPal’s branded image. PayPal advises against self-hosting the branded image (lines 17–25).

Each selection calls the authorization URL. Lines 29–39 show a sandbox `/connect` template. The guide lists sandbox or live app client IDs but gives only a sandbox endpoint. Include `openid` in the space-separated scopes and encode `redirect_uri` to match the Return URL in **Apps & Credentials**.

Use `response_type=id_token` only on direct instruction from your integration team (line 56). In the code flow, PayPal appends an authorization code to the Return URL after the user logs in successfully and consents to share information (lines 59–65).

## Changes since July 15, 2026

The sandbox authorization template changed from `/signin/authorize` (July line 26) to `/connect` (December line 32). Both multiline examples already use `/connect/` (July lines 38–41 and December lines 44–47).

## Related

- Company [[paypal]]
- Topic [[paypal-login-with-paypal]]

## Raw Sources

- [[raw/paypal-new/log-in/build-button-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/log-in/build-button-2026-07-15|July 15, 2026 comparison snapshot]]
