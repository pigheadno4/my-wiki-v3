---
title: "PayPal developer portal · Configure role-based access control for embedded integration"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/configure-rbac"
raw_files:
  - "paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-12-26.md"
  - "paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-07-15.md"
tags: [paypal, embedded-integration]
---

## Overview

Platforms can use PayPal’s role-based access control (RBAC) to define organization-specific roles with component-level permissions for merchants’ embedded experiences. Lines 17–24 list the six functional areas and illustrate how a role can allow transaction viewing while restricting refunds. The merchant experience renders dynamically according to the configured permissions.

The platform automatically assigns roles during PayPal Business account creation and maps existing page-level permissions during migration (line 26). **Core money movement permissions, including View Balance and Add Funds, remain enabled by default** (line 28). Contact your account manager to manage configurations and select permissions for each role (line 32).

## Changes since July 15, 2026

The December title explicitly identifies embedded integration (July line 5, December line 11). Both guides describe the same automatic role assignments, migration mapping and default money movement permissions (July lines 20–22, December lines 26–28).

## Related

- Company [[paypal]]
- Topic [[paypal-embedded-integration]]

## Raw Sources

- [[raw/paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/embedded-integration/manage-merchant-services/configure-rbac-2026-07-15|July 15, 2026 comparison snapshot]]
