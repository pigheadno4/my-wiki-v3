---
title: "Stripe — Alipay payments with Sources"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/sources/alipay"
raw_files:
  - "stripe-sources-alipay-2026-11-07.md"
tags: [stripe, sources]
---

## Overview

The November 7, 2026 guide documented the legacy Alipay Sources and Charges flow for payments from customers in China. Stripe had deprecated Sources, planned to remove local payment method support and required existing Alipay Sources integrations to migrate to the Payment Methods API. The capture did not establish completed removal, live availability or account eligibility.

## Key takeaways and detail locators

- The guide described a single-use push payment with synchronous payment confirmation. The integration created an Alipay Source through Stripe.js on the client or the Source creation endpoint on the server, then redirected the customer to Alipay for authorization. L9–21, L25–30.
- The legacy Source currency parameter specified CNY or the country’s default currency and listed AUD, CAD, CNY, EUR, GBP, HKD, JPY, NZD, SGD and USD. Users in Denmark, Norway, Sweden and Switzerland had to use EUR. Settlement used the account’s default currency. Users with a bank account in another currency could contact Stripe about creating Sources in that currency, subject to case-by-case support. These conditions apply to the legacy guide separately from the current Alipay currency table. L26, L185–187.
- A `pending` Source could not be charged. The return redirect occurred regardless of authorization outcome. Stripe supplied `client_secret` to confirm that the returning customer had initiated Source creation. Source IDs were not secret. A declined authorization produced `failed`. L94–104.
- The guide required webhooks for Source and Charge status changes. The transition to `chargeable` was asynchronous, and customers could return before it occurred or close their browser without returning. The `source.chargeable` handler could make one charge request using the Source ID. L118–145.
- The authorized charge was expected to succeed immediately unless an unexpected error occurred. Stripe recommended relying on `charge.succeeded` to confirm the order and notify the customer. L150–169.
- An unused `pending` Source was canceled after one hour. A `chargeable` Source had to be charged within six hours of becoming chargeable or before 23:45 China Standard Time (GMT+8). Missing the deadline triggered `source.canceled` and an automatic refund of the authorized payment without funds entering the merchant’s account. The guide instructed merchants to cancel the order and notify the customer. L179–183.
- Refund requests for completed charges had to be submitted within 90 days of the original charge. L175–177.

> [!warning] Contradiction
> The legacy guide said Alipay and Stripe handled illicit account use internally, while complaints about goods or services could trigger `charge.dispute.created` and a deduction from the merchant’s Stripe balance (L171–173). The separate Alipay payments guide described no standard dispute process or balance withdrawal. The capture did not resolve the difference.

## Related

- [[stripe]]
- [[stripe-sources]]

## Raw Sources

- [[raw/stripe-sources-alipay-2026-11-07|sources/alipay · 2026-11-07]]
