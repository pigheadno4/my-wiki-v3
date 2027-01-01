---
title: "Stripe — Oracle Xstore app web interface"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/xstore/web-interface"
raw_files:
  - "stripe-use-stripe-apps-oracle-xstore-web-interface-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide described how administrators could access the Stripe app for Oracle Xstore after configuration, manage user permissions, inspect transactions and maintain Terminal reader and merchant records.

## Key takeaways and detail locators

> [!warning] Contradiction
> The sign-in and user creation instructions linked to `https://127.0.0.1:8443/dashboard`, while the first-login paragraph linked to `https://127.0.0.1:8081`. The guide did not resolve which address to use (L9–L17, L37, L48).

- First login used the default admin credentials. The admin could change the merchant secret key and create super admins, so the guide called for controlling access and recommended changing the password and storing it in a secure password vault. Password requirements appear at L25–L31 (L17–L31).
- Super admins received all permissions, including authority to set merchant private keys and configure accounts and devices. Configuration users could add readers, workstations and users other than super admins. The guide instructed administrators to deselect **Merchant Management** and **User Management** for configuration users, warning that selecting them automatically added the merchant’s secret key and allowed the configuration user to create super admins (L33–L55).
- The **Transactions** tab supported search and sorting by sequence number. Sequence indicated webhook event order. Records included Payment Intent and Charge IDs, transaction type and date, with further details available under **Actions** (L61–L73).
- To add a reader, the guide listed the Stripe-supplied merchant account ID, reader name, reader ID and serial number, the merchant-supplied description of the Stripe reader and the Oracle-supplied workstation ID. **Reader Management** also provided **Edit** and **Delete** actions (L87–L104).
- For merchant setup, Stripe supplied the account ID in `acct_*********` format as the Merchant ID. Oracle supplied the Site ID, for which the guide specified no format. The merchant list labeled this field **OPI Site ID**. Merchant records could be edited or deleted under **Actions** (L106–L132).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-xstore-web-interface-2026-11-07|use-stripe-apps/oracle/xstore/web-interface · 2026-11-07]]
