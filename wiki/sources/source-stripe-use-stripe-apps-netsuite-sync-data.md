---
title: "Stripe — Sync Stripe data to NetSuite"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/sync-data"
raw_files:
  - "stripe-use-stripe-apps-netsuite-sync-data-2026-11-07.md"
tags: [stripe, netsuite-reconciliation]
---

## Overview

The November 7, 2026 guide mapped Stripe webhook events to actions taken by the Stripe Connector for NetSuite when syncing data from Stripe into NetSuite. It covered record creation, matching, invoice and payment handling, and payout reconciliation.

## Key takeaways and detail locators

- The guide separately described Accounts v2 as generally available for Connect users and in public preview for other Stripe users. Preview participants had to specify a preview version in code. To join, users had to enable **Reusable payment methods for Global Payouts** under Dashboard account previews and features. Stripe recommended customer-configured Account objects for most use cases. L9–L17
- For `charge.captured`, `charge.succeeded` and `charge.updated`, the connector created a `CustomerPayment`, created a NetSuite invoice for a charge associated with a Stripe invoice, and created a `Customer` if missing. It took no action on `charge.failed` because it synced only successful payments. L30–L34
- For `charge.refunded`, `charge.dispute.created` and `charge.dispute.funds_withdrawn`, an associated Stripe invoice led to a `CreditMemo` for the invoice and a `CustomerRefund` for that memo. Without an associated invoice, the refund applied to the `CustomerPayment`. Dispute closure and funds reinstatement triggered no direct action. The respective funds appeared as line items on the payout that included them. Dispute updates followed the creation or reinstatement logic depending on the change. L32–L39
- On `customer.created`, the connector could create a NetSuite `Customer`, take no action with the global customer workflow enabled, or associate an existing NetSuite customer ID through customer matching or the `netsuite_customer_id` metadata key supplied at creation. L43–L47
- The connector synced only finalized invoices. `invoice.created` triggered no action. Both successful and failed invoice payments created the customer and invoice in NetSuite. On success, the connector represented each `InvoiceItem` as a `ServiceSaleItem` and applied a `CustomerPayment` to the invoice. On failure, the invoice stayed open until paid. For `invoice.updated`, it checked for changes that might affect the general ledger and updated NetSuite as needed. L60–L63
- The connector synced subscription invoices rather than subscriptions and did not represent customer payment sources in NetSuite. Only invoice-associated coupons synced as `DiscountItem` records. Coupon and customer deletion events did not delete or deactivate NetSuite records. L40–L42, L48–L59
- The connector synced child prices rather than products. On `price.created`, it could create a `ServiceSaleItem`, take no action with the global price workflow enabled, or associate an existing NetSuite item ID through price matching or creation metadata. The supported keys were `netsuite_service_sale_item_id`, `netsuite_service_resale_item_id`, `netsuite_non_inventory_sale_item_id` and `netsuite_non_inventory_resale_item_id`. Price deletion left the item status unchanged. L67–L82
- On `payout.created`, including Connect payouts, the connector validated underlying transactions without syncing the payout. On `payout.paid`, it validated the transactions and created deposits for successful payouts. It ignored failed payouts and took no action on reversals. On `payout.updated`, it synced the payout only if it had not already synced successfully. L83–L87

## Related

- [[stripe]]
- [[stripe-netsuite-reconciliation]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-sync-data-2026-11-07|use-stripe-apps/netsuite/sync-data · 2026-11-07]]
