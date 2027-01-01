---
title: "Stripe — Access and administer the Oracle Opera app web interface"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/opera/web-interface"
raw_files:
  - "stripe-use-stripe-apps-oracle-opera-web-interface-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide described how administrators could use the local web interface after configuring the Stripe app for Oracle Opera to manage users, Terminal readers and merchants and inspect processed transactions.

## Key takeaways and detail locators

- After configuration, administrators signed in at `https://127.0.0.1:8081` using the default admin credentials for the first login. Access to that account needed to be controlled because it could change the merchant secret key and create super admins. L9–L17
- Stripe recommended changing the default password and storing it in a secure password vault. A new password had to contain at least six characters, including a digit, a lowercase letter, an uppercase letter and a non-alphanumeric character. L19–L31
- Super admins could set merchant private keys and configure all accounts, including merchants and devices. The guide instructed administrators to grant them all permissions. L33–L42
- Configuration users could add users other than super admins, readers and workstations. The guide warned administrators to deselect both **Merchant Management** and **User Management** when creating this role. Selecting those permissions would automatically add the merchant’s secret key and allow the configuration user to create super admins. L44–L55
- Administrators had to map workstations in Opera first, then copy the workstation names into **Reader Management**. Opera’s Terminal ID and the app’s Workstation ID could be up to 16 characters long and had to match exactly. A mismatch prevented the app from routing requests to the correct reader. L71–L85
- Merchant setup used the merchant’s Stripe account ID and an Oracle-supplied Site ID combining the Stripe chain code and hotel property code in the format `STRIPE|xxxxxx`. The guide directed administrators to use a restricted API key instead of the account’s full secret key, with permissions for PaymentIntents, Refunds, PaymentMethods, SetupIntents, Transfers, Customers and Terminal, plus read-only Account access. L101–L113
- For merchants using Stripe Connect, the mode choices were **Disabled**, **Destination Charges** and **Direct Charges**. Both charge modes required the connected account ID. L114–L115
- The app logged every merchant secret key change with the operation date, merchant ID and admin username. Stripe advised periodic review to verify that only authorized admins rotated keys. L117–L122
- The **Transactions** page supported sequence-number searches and displayed associated PaymentIntent and charge IDs. **View** showed details including the Terminal ID and transaction type. L124–L136

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-opera-web-interface-2026-11-07|use-stripe-apps/oracle/opera/web-interface · 2026-11-07]]
