---
title: "Stripe — Troubleshooting the app for Oracle Opera"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/opera/troubleshooting"
raw_files:
  - "stripe-use-stripe-apps-oracle-opera-troubleshooting-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 guide covered Windows installation recovery and upgrades for the Stripe app for Oracle Opera, reader and payment diagnostics, and how hotel operators could configure and test refunds against individual booking charges.

## Key takeaways and detail locators

- The guide directed operators to `C:\Program Files (x86)\Stripe\OpiMiddleware\data\logs\debug.log` on the installation host. For more detail, set the `Serilog` default level to `Verbose` in `appsettings.json` and restart the Windows service. Oracle could supply matching OPI logs and handle Opera or OPI debugging. For unresolved issues, provide Stripe support or the account executive with relevant logs, the property’s Site ID, the affected PaymentIntent or Charge ID and an issue description. L13–L17, L89
- After a failed first installation, uninstall the app, delete the installation folder’s `data` directory and reinstall. Before further troubleshooting, check the connector version in Windows Installed apps. An upgrade also required uninstalling and deleting cached data, then confirming that **Stripe OPI App Service** was absent from Windows Services before installing the new version. L21–L47
- For a missing reader, check Opera’s default reader and clear the cache. Match the Opera Cloud Terminal ID and the logged OPI request’s `WSNo` or `WSNum` to the reader’s Workstation ID in the app dashboard. Error `01` indicated an unreachable reader and called for checking both OPI and app logs. L53, L57
- A missing resource could indicate a previous provider’s token. Check for the `pmu` prefix in Opera and verify that the booking site saved Stripe payment method IDs with that prefix. An incomplete payment could indicate unexpected 3D Secure. Ask Oracle to verify the Payment Services Directive setting first. If correct, contact Stripe Support about possible mail or telephone order handling issues. L54–L55
- Decline `06` usually indicated incompatible test cards. Stripe and Oracle could not process each other’s test cards. The guide advised using a live card only if declines persisted during migration testing. L56
- A charge-already-refunded error usually indicated a wrong charge reference. By default, OPI sent Stripe only the latest charge’s `AlternateTransRef`. A refund intended for an earlier charge could therefore exceed the referenced charge’s balance and be rejected. L58, L62–L69
- To let operators select an earlier charge, the guide directed properties to ask Oracle to disable **Rebate Validation Check** in Opera Cloud. The app then used `AlternateTransRef` for the selected charge. Operators could submit separate refunds for each charge and multiple partial refunds against one charge. Stripe rejected amounts above that charge’s remaining refundable balance regardless of funds on other booking charges. L71–L76, L85
- Before going live, the guide called for testing a full refund on an earlier charge, two successive partial refunds on the same charge and an excessive refund that the app should reject, all in the property’s environment. L78–L85

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-opera-troubleshooting-2026-11-07|use-stripe-apps/oracle/opera/troubleshooting · 2026-11-07]]
