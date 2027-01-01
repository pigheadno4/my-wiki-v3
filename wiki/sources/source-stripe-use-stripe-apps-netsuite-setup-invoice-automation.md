---
title: "Stripe — Set up invoice automation in Stripe Connector for NetSuite"
type: source
date_ingested: 2026-12-26
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/use-stripe-apps/netsuite/setup/invoice-automation"
raw_files:
  - "stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-12-29.md"
  - "stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-11-07.md"
tags: [stripe, netsuite-payments]
---

## December 29, 2026 · Set up invoice automation

Stripe Connector for NetSuite (SCN) creates NetSuite accounting records from Stripe Billing subscription invoices and Stripe Invoicing. Its automatic customer credit workflow covers the customer invoice balance and excludes billing credit grants and customer cash balances.

- Install and connect SCN, configure general settings and account mappings, and save the appropriate field mapping template before enabling the connector and automatic record sync. Concurrent Payment Linker use requires denylist timing controls. (L13–L15, L33–L49, L126–L134)
- Once an invoice balance credit is applied, SCN creates a full NetSuite invoice, a payment for any amount charged and a credit memo for the applied credit. For amounts under 0.50 USD or negative totals, SCN creates a 0 USD invoice with offsetting records and accounts for the amount when applied to the next chargeable invoice. (L216)

> [!warning] Contradiction
> The November 7, 2026 custom payment application guide (L77) and prices and coupons guide (L48, L54) described price matching as overriding `netsuite_service_sale_item_id`. The latter excluded one-time price metadata. The December 29, 2026 Invoice Automation guide gives metadata priority over dynamic linking for both recurring and one-time prices (L180–L185). Precedence and one-time metadata support remain unresolved where those workflows overlap.

November 7, 2026 (L216) referred to a customer credit balance without defining its scope. December 29, 2026 (L216) identifies it as the customer invoice balance and explicitly excludes billing credit grants and customer cash balances. Both captures describe the same application trigger, accounting records and treatment of amounts under 0.50 USD or negative totals.

Evidence — [[raw/stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-12-29|Set up invoice automation, December 29]] · L214–L216, Customer balance applied to Stripe invoices

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 setup guide described how Stripe Connector for NetSuite (SCN) created accounting records in NetSuite from Stripe Billing subscription invoices and Stripe Invoicing records. It covered initial configuration and testing, invoice and item synchronization, tax handling, optional revenue recognition and reconciliation of payments received outside Stripe. (L5–L23, L155–L165, L233–L235, L286–L300)

## Key takeaways and detail locators

- **Prerequisites.** Install the SCN Stripe App, connect it to NetSuite and configure general settings and workflows. Pair a multi-subsidiary NetSuite account with one specific subsidiary for the Stripe account. Enable SCN multiple currencies if NetSuite uses them. Webhook triggers were the default. Using Payment Linker simultaneously required the denylist option, and the allowlist was incompatible. Customer matching could prevent duplicate NetSuite customers. (L11–L36)
- **Account and field mappings.** Configure payment processing fees, undeposited funds, bank deposit accounts and invoice income, including when matching existing items. Configure tax liability and discounts as applicable. Automations began when the connector was enabled, so the guide instructed users to save the appropriate starter template first and retain its fields. The US non-taxable defaults were tax schedule `2` and tax code `-7` to prevent double taxation. Substitute account-specific non-taxable IDs for applicable NetSuite tax integrations. The multi-subsidiary template replaced the general subsidiary mapping and required the subsidiary ID to match the General tab. (L38–L82, L84–L124)
- **Testing and errors.** Map additional mandatory fields on customized forms, then enable both the connector and automatic record sync. Workbench triggers `invoice.payment_succeeded` and `customer.subscription.created` simulated an invoice payment and a subscription with its first payment, respectively. Inspect SCN sync cards, error logs and resulting records. Success established only basic default scenarios. SCN reported invalid mandatory mappings but silently omitted error reporting for invalid optional mappings, so verify mapped values directly in NetSuite. (L126–L153, L218–L231)
- **Invoice lifecycle.** Synchronization was always on at Stripe invoice finalization. SCN skipped zero-dollar trial invoices by default. Voiding an unpaid invoice or marking it uncollectible normally closed its NetSuite counterpart through a credit memo. Optional controls allowed trial invoice sync, leaving unpaid invoices open or using a global writeoff item. (L163–L171)
- **Price matching and timing.** For Stripe Billing, SCN normally created a separate NetSuite service sale item when each recurring price was created in Stripe. Users could defer creation until the first invoice using that price synced, choose a global item or match existing items. One-time prices and invoice items used a global service sale item unless linked to an existing individual item. For both price types, `netsuite_service_sale_item_id` metadata took precedence over dynamic matching on identical configured field values. (L173–L185)
- **Taxes and credit memos.** The guide recommended separate tax lines by default. Tax-inclusive VAT amounts required per-line taxes and an available `gross_amt` field, which some SuiteTax or Advanced Taxes configurations hid. Per-line taxes could cause discrepancies when Stripe credit note synchronization was also enabled. With both settings enabled, credit memo creation failed unless additional unit tax on credit memos was enabled. Refunds, disputes and voided invoices could generate credit memos independently of credit note synchronization. (L193–L201, L206–L212)
- **Customer credits.** SCN synchronized a customer credit balance only when applied to an invoice, creating a full invoice, a payment for any amount charged and a credit memo for the applied balance. For totals below 0.50 USD or negative totals, it created a zero-dollar invoice with offsetting records and accounted for the amount on the next chargeable invoice. (L214–L216)
- **Optional Advanced Revenue Management.** Install the `Stripe Rev Rec Columns` bundle `172164` instead of creating fields manually. Show its columns on both invoice and credit memo forms, map transaction-line start and end dates to arrangement dates and configure items to follow those mappings. Choose or create a suitable recognition rule. For SCN-created service sale items, statically map the rule’s numeric internal ID. For matched items, configure the rule manually before the first sync. (L233–L278)
- **Mixed-item invoices.** Avoid the `Direct Revenue Posting` checkbox and use the `Default One-Time Direct Posting` revenue recognition rule on all items instead. NetSuite required a consistent checkbox state across invoice items. Changing that state after items had transactions required creating new items. (L280–L284)
- **Optional out-of-band payments.** Install the Stripe Connector Add-ons SuiteBundle and configure and test the workflow. A NetSuite user manually recorded and applied a non-Stripe payment. SCN’s saved search identified paid SCN-created invoices with applied payments created outside SCN, allowing SCN to mark the original Stripe invoice paid out of band. (L286–L300)
- **Custom receivables account.** To override NetSuite’s default Accounts Receivable account, create separate static `Account` mappings for Customer Payment, Customer Refund and Invoice using the numeric GL account internal ID. (L304–L312)
- **Direct Stripe–Avalara integration.** Inspect several live Stripe payouts for taxes on fees and configure `Fee taxes` if present. Use separate tax lines and map the non-inventory sale item to the account’s non-taxable tax schedule. Avalara commonly used ID `1`, while NetSuite’s system default was `2`. Choose `Avalara without NetSuite taxes` for Stripe-only calculation or `Avalara with NetSuite taxes` for separate integrations in both systems. The latter required disabling Avalara recalculation on SCN-created invoices through the NetSuite invoice form. The expected result was a separate non-taxable line for Stripe’s tax total and an unpopulated invoice-body `Total Taxes` field. (L314–L345)

> [!warning] Contradiction
> The November 7, 2026 [[source-stripe-use-stripe-apps-netsuite-custom-payment-application|custom payment application guide]] (L77) and [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite|prices and coupons guide]] (L48, L54) say price matching overrides `netsuite_service_sale_item_id` on a price. The latter also rules out metadata for one-time prices. The Invoice Automation setup guide (L180–L185) describes metadata links for both recurring and one-time prices and gives them priority over dynamic linking. The captures leave precedence and one-time metadata support unresolved where these workflows overlap.

## Related

- [[stripe]]
- [[stripe-netsuite-payments]]

## Raw Sources

- [[raw/stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-12-29|December 29, 2026 · Set up invoice automation]]

- [[raw/stripe-use-stripe-apps-netsuite-setup-invoice-automation-2026-11-07|use-stripe-apps/netsuite/setup/invoice-automation · 2026-11-07]]
