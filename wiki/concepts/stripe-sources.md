---
title: "Stripe Sources API and migration"
type: concept
category: technology
tags: [stripe, sources, migration, legacy]
---

## Overview

The deprecated Sources API supported multiple payment methods through one integration. Stripe’s November 7, 2026 documentation directs existing integrations to migrate to Payment Intents and Payment Methods. The dated method guides below document legacy behavior.

## Sources

- [[source-stripe-sources-alipay]] — Legacy Alipay Sources guide covering redirect authorization, webhook-driven charging, expiration, automatic refunds and settlement currencies.

> [!warning] Contradiction
> The legacy Sources guide described disputes over goods or services and balance deductions, while the separate Alipay guide described no standard dispute process or balance withdrawal. See [[source-stripe-sources-alipay]].

- [[source-stripe-sources-bancontact]] — Legacy Bancontact Sources guide covering bank authorization, webhook-driven charging, expiration and refunds for payments from Belgian customers.

> [!warning] Contradiction
> The legacy Bancontact Sources guide specified a 1 EUR minimum and 180 days for refunds, while the November Bancontact overview specified 0.50 EUR and 730 days. Live applicability remains undetermined. See [[source-stripe-sources-bancontact]].

- [[source-stripe-sources-best-practices]] — Deprecated Sources best practices guide covering the Source-to-Charge order lifecycle, polling and webhook races, confirmation and failure recovery.
- [[source-stripe-sources-connect]] — Deprecated Connect guide covering Source placement, destination charge attribution and card Source cloning for direct charges.

> [!warning] Contradiction
> The guide named `source.stripeAccount` in prose but set `stripeAccount` during Stripe.js initialization in its iDEAL example. See [[source-stripe-sources-connect]].

- [[source-stripe-sources-customers]] — Deprecated Sources and customers guide covering reusable source attachment, default selection, detachment, and single-use payment association.
- [[source-stripe-sources-giropay]] — Deprecated giropay Sources guide covering German bank authorization, single-use euro charges, webhook handling and expiration refunds.

> [!warning] Contradiction
> The legacy Sources guide described accepting giropay, but the giropay payments overview reported that onboarding and transactions ended June 30, 2024. See [[source-stripe-sources-giropay]].

- [[source-stripe-sources-ideal]] — Legacy iDEAL Sources guide covering Dutch bank authorization, webhook-driven charging, expiration and refunds for European and US Stripe users.
- [[source-stripe-sources-multibanco]] — Deprecated Multibanco Sources guide covering Portuguese customer transfers, receiver funding, Charges webhooks, expiration and IBAN refunds.

> [!warning] Contradiction
> The legacy Sources guide specified a 180-day refund window, while the separate Multibanco guide recorded 365 days in May and 456 days in November. The evidence does not reconcile their applicability to individual charges. See [[source-stripe-sources-multibanco]].

- [[source-stripe-sources-p24]] — Deprecated Przelewy24 Sources guide covering bank authorization, webhook-driven charging, expiration and refunds for payments from customers in Poland.

> [!warning] Contradiction
> The Przelewy24 guide showed a reference on a pending Source but described reference storage upon customer approval. See [[source-stripe-sources-p24]].

- [[source-stripe-sources-sepa-credit-transfer]] — Deprecated SEPA Credit Transfer guide covering reusable EUR Sources in Europe, partial funding, charges, refunds and test transactions.
- [[source-stripe-sources-sepa-debit]] — Legacy SEPA Direct Debit Sources guide covering mandate acceptance, reusable Sources, asynchronous Charges, debit notices, disputes and refunds for European and US Stripe users.
- [[source-stripe-sources-wechat-pay]] — Deprecated WeChat Pay Sources guide covering QR authorization, webhook-driven charging, settlement deadlines and migration.

## Related

- [[stripe-payment-intents]]
- [[stripe-payment-methods]]
- [[stripe]]
