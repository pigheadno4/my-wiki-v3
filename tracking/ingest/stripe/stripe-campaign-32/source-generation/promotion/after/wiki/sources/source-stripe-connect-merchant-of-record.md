---
title: "November 2026 Connect merchant of record"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/merchant-of-record"
raw_files:
  - "stripe-connect-merchant-of-record-2026-11-07.md"
tags: [stripe, connect, merchant-of-record]
---

## November 2026 Connect merchant of record

This [[stripe|Stripe]] Connect guide starts from the commercial relationship in each transaction. The merchant of record is the entity the end purchaser understands they buy from and expects to take responsibility for refunds, disputes and other recourse. Identify that entity before configuring payment flows.

### Identify the merchant for each transaction

Review storefront, checkout, terms, invoice and receipt branding, who handles customer recourse, the final statement descriptor, and who holds title, has a reseller license or sells the service. The party responsible to the customer can differ from the account Stripe directly debits for chargebacks. A brief transfer of title or the business's SaaS or marketplace label is insufficient by itself. The SaaS seller and branded marketplace descriptions are examples of typical models.

- [[source-stripe-connect-saas-platforms-and-marketplaces#November 2026 Connect SaaS platform and marketplace models]] — SaaS and Marketplace roles, merchant responsibilities and charge path selection.

### Align the Connect payment and presentation

| Merchant of record | Charge mapping in this guide |
| --- | --- |
| Platform | Destination charges or separate charges and transfers without `on_behalf_of` |
| Connected account | Direct charges, or destination charges or separate charges and transfers with `on_behalf_of` |

In Accounts v2, a connected account acting as merchant of record must have Merchant configuration. The guide says payments can fail without it. The table describes merchant-of-record mapping. Consult method and capability references for the particular payment.

For non-card payments, the guide allows a per-payment full statement descriptor, otherwise using the merchant's configured default. For cards, use the configured static descriptor or provide a dynamic suffix, which Stripe combines with the merchant prefix using an asterisk and space. The guide says a full static card descriptor cannot be set at payment creation. Align the resulting descriptor, visible brand, invoice, receipt, terms, support and dispute or refund procedures.

The guide warns that even one misrepresented transaction can create compliance exposure. It directs platforms with unresolved cases to legal or other professional advisers and gives no transaction-specific determination.

## Related Pages

- [[source-stripe-connect-charges#Settlement and payment methods]]
- [[source-stripe-connect-charges#Refunds and disputes]]
- [[source-stripe-payment-method-connect-support#Activation and descriptors]]
- [[source-stripe-connect-accounts-v2-connected-account-configuration#Dashboard and KYC]]

## Raw Sources

- [[raw/stripe-connect-merchant-of-record-2026-11-07|Determine and configure the merchant of record]]
