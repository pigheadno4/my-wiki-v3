---
title: "PayPal developer portal · Get started with FXaaS"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/fx/get-started"
raw_files:
  - "paypal-new/v5/checkout/fx/get-started-2026-12-26.md"
  - "paypal-new/v5/checkout/fx/get-started-2026-07-15.md"
tags: [paypal, fxaas]
---

## Overview

This FXaaS guide covers sandbox testing and production PayPal Business account setup. Developers need a developer account, sandbox accounts, app credentials and account logins to test and verify fund transfers (lines 14–34).

The app can use holding currencies for settlement and either holding or presentment currencies for buyer quotes. Presentment currencies cannot hold balances. Default holding currencies depend on the account’s country eligibility, and presentment currencies depend on its currency eligibility (lines 38–48).

For payments outside the account’s holding currencies, merchants must unblock those payments under **Account Settings > Payment Preferences > Block Payments**. They can choose automatic conversion to the primary currency for settlement. Otherwise, payments remain pending until the merchant manually approves them (lines 66–78).

## Changes since July 15, 2026

December lines 26–32 clarify the sandbox testing steps and repair the list formatting in July lines 21–29. December line 48 corrects July line 45’s description of settlement currency codes from quote to base currency values, while the automatic conversion and manual approval instructions remain consistent in July line 65 and December line 68.

## Related

- Company [[paypal]]
- Topic [[paypal-fxaas]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/fx/get-started-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/fx/get-started-2026-07-15|July 15, 2026 comparison snapshot]]
