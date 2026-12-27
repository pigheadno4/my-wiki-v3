---
title: "PayPal developer portal · Sandbox accounts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sandbox-testing/accounts"
raw_files:
  - "paypal-new/sandbox-testing/accounts-2026-12-26.md"
  - "paypal-new/sandbox-testing/accounts-2026-07-15.md"
tags: [paypal, developer-integration]
---

## Overview

Developers can test PayPal transactions without moving real money. At first Developer Dashboard login, PayPal creates a default personal buyer account and a default business seller account with sandbox API credentials (lines 18–25).

- Store changed passwords before closing the dialog. Account details no longer show them (lines 47–56).
- Only successfully created accounts can be duplicated. Copies omit passwords, Pro status and settings configured by an account manager (lines 58–73).
- Sign in with the sandbox account’s credentials to link it to one developer account at a time (lines 75–83).
- Delete up to five accounts at once. Default accounts cannot be deleted. Deleted accounts disappear from the table, but their transactions and notifications remain in the sandbox (lines 85–94).

## Changes since July 15, 2026

July tied default account creation to developer registration (July lines 20–24), while December places it at first Developer Dashboard login (December line 25). Both guides exclude default accounts from deletion (July lines 126–127, December line 94), and December adds the five-account deletion limit and explains that transactions and notifications remain in the sandbox (December lines 92–94).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/sandbox-testing/accounts-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sandbox-testing/accounts-2026-07-15|July 15, 2026 comparison snapshot]]
