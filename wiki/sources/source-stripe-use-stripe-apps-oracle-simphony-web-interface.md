---
title: "Stripe — Oracle Simphony app web interface"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/simphony/web-interface"
raw_files:
  - "stripe-use-stripe-apps-oracle-simphony-web-interface-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide described how administrators could access the local web interface after configuring the Stripe App for Oracle Simphony, manage users, inspect transactions, map Terminal readers and merchants, and configure Oracle authentication for Pay at Table.

## Key takeaways and detail locators

- After app configuration, the first sign-in at `https://127.0.0.1:8443/dashboard` used `admin` for both username and password. The default admin could change the merchant secret key and create super admins. The guide recommended changing the password and storing it in a secure password vault. Under **Account** > **My Account**, enter the current and new passwords and save. The new password must contain at least six characters, including a digit, a lowercase letter, an uppercase letter and a non-alphanumeric character (L9–L29).
- Super admins received all permissions, including setting merchant private keys and configuring accounts, merchants and devices. Configuration users could add readers, workstations and users other than super admins. The guide warned to deselect both **Merchant Management** and **User Management** for configuration users. Selecting those permissions automatically added the merchant secret key and allowed the configuration user to create super admins (L31–L53).
- **Transactions** supported searching the transaction list and sorting by webhook event sequence. The table displayed transaction metadata, including Payment Intent and Charge IDs, and offered access to transaction details (L59–L71).
- **Reader Management** associated the merchant name, Stripe reader ID and serial number with the Oracle workstation ID (L86–L99). **Merchant Management** used the Stripe account ID as the Merchant ID and the Oracle site ID in the format `STRIPE|"site ID"` as the OPI Site ID (L118–L135).

> [!warning] Contradiction
> The reader table described **Actions** as updating or deleting a merchant, while the reader instructions directed users to select **Edit** or **Delete** for the reader. The guide did not resolve which record the action affected (L100–L105).

- For Pay at Table, the guide required Oracle Security Token Service (STS) configuration for each location so the app could authenticate with Oracle’s identity provider. Obtain STS credentials from Oracle first, then select **Manage STS** for the merchant. The fields covered the STS host and API base, OAuth client ID, organization, location, revenue center, tender and merchant site IDs. Oracle environments using user-based authentication required the STS username. The password field paired with that username. The procedure ended at **Save** and did not establish successful authentication (L137–L155).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-simphony-web-interface-2026-11-07|use-stripe-apps/oracle/simphony/web-interface · 2026-11-07]]
