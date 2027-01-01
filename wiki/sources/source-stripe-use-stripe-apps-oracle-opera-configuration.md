---
title: "Stripe — Configure the app for Oracle Opera"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/oracle/opera/configuration"
raw_files:
  - "stripe-use-stripe-apps-oracle-opera-configuration-2026-11-07.md"
tags: [stripe, terminal-partner-apps]
---

## Overview

The November 7, 2026 capture documented how to configure the installed Stripe app for Oracle Opera with Stripe Terminal, coordinate Oracle Payment Interface settings, restart the Windows service and configure charge-specific refunds in Opera Cloud where supported.

## Key takeaways and detail locators

- Before the Oracle consultant configured OPI, the hotel needed to contact its Stripe account executive or Stripe Support to enable the required account features. The hotel supplied its property code for the Site ID and each reader’s Opera Terminal ID, which doubled as the dashboard Workstation ID with a 16-character limit. Oracle supplied transactional port `8999`, tokenization port `8990`, chain code `STRIPE` and `https://127.0.0.1:8999` for both primary and failover hosts (L9–L22).
- The guide directed administrators to edit `appsettings.json` in the Windows installation directory. It covered allowed hosts, web interface and transactional settings, certificates and logging. The `Token` settings applied to on-premises Opera installations. The guide instructed administrators to leave the `Using` modules unchanged. The JSON illustrated sample values, including certificate paths and passwords (L24–L97).

> [!warning] Contradiction
> The parameter descriptions gave `127.0.01` for the default self-signed certificate, while the sample hosts used `127.0.0.1`. The Token table listed `ServerCertificatePath` twice for different purposes and spelled the authentication key `ClientCertiticateAuth`, while the sample used one `ServerCertificatePath` and `ClientCertificateAuth`. The guide did not resolve these discrepancies (L33–L47, L55–L81).

- After editing the file, administrators were to restart **Stripe OPI App Service** in Windows Services to access the web interface (L100–L107).
- Opera sent only the most recent charge reference by default. To target an earlier charge, the Oracle representative first needed to confirm property support, then disable **Rebate Validation Check** in Opera Cloud and clear its cache. With the check disabled, the app used `AlternateTransRef` to identify the Stripe PaymentIntent and charge. Each charge required a separate refund request (L109–L117).
- Stripe rejected requests above the referenced charge’s refundable balance even when other booking charges had funds available. Before going live, the guide called for testing a full refund on an earlier charge, a partial refund, another partial refund on the same charge and rejection of an excessive refund (L119).

## Related

- [[stripe]]
- [[stripe-terminal-partner-apps]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-oracle-opera-configuration-2026-11-07|use-stripe-apps/oracle/opera/configuration · 2026-11-07]]
