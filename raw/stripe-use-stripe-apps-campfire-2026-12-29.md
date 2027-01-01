<!-- Source URL: https://docs.stripe.com/use-stripe-apps/campfire -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Tax for Campfire

Calculate tax on Campfire invoices and credit memos with Stripe Tax.

When you create or update a Campfire invoice, Stripe Tax calculates tax for each line item. Stripe Tax records a tax transaction for the invoice when you send it or receive payment, even a partial payment. Later payments on the same invoice don’t count as additional sales.

Request access to the private preview before you connect your Campfire workspace.

### Request access to Stripe Tax for Campfire

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/use-stripe-apps/campfire" \
  -d '{"email": "EMAIL", "preview": "tax_campfire_connector_preview"}'
```

Use Stripe Tax to:

- Calculate tax for your Campfire invoices
- [Monitor thresholds](https://docs.stripe.com/tax/monitoring.md) across Stripe and Campfire sales to know when to register in new jurisdictions
- Include Campfire invoices in your [tax reports](https://docs.stripe.com/tax/reports.md) and [filings](https://docs.stripe.com/tax/filing.md)

## Before you begin

Confirm you have:

- Access to the Stripe Tax for Campfire private preview.
- A [Stripe user role](https://docs.stripe.com/get-started/account/teams/roles.md) that lets you write tax transactions and manage API keys in the Dashboard.
- Stripe Tax [configured](https://docs.stripe.com/tax/set-up.md) with your business address and tax registrations.
- The IT Admin or Super Admin role in Campfire. If you’re unsure which role you have, ask your Campfire workspace administrator.

## Connect your Campfire workspace

1. In the Stripe Dashboard, go to [Tax connectors](https://dashboard.stripe.com/tax/connectors) and select [Campfire](https://dashboard.stripe.com/tax/connectors/campfire).
2. Select **Continue to Campfire**. In Campfire, select your workspace and authorize Stripe Tax to access it.
3. When you return to Stripe, make sure the displayed Stripe account is the one you want to connect, then select **Create connection**.

When you create your first invoice in Campfire, enter a valid shipping or billing address for the customer and use a whole number for the quantity on every line item. Before you send the invoice, review the tax amount on each line item in Campfire.

## Assign product tax codes

In Campfire, enter the ID from the [product tax code list](https://docs.stripe.com/tax/tax-codes.md) in the product’s **Stripe Product Tax Code** field. Use the ID that starts with `txcd_`. When you add the product to an invoice, Campfire copies the code to the invoice line item. You can change it on that line item.

If a taxable invoice line item doesn’t have a code or uses an unsupported code, Stripe Tax uses the preset product tax code from your [tax settings](https://dashboard.stripe.com/settings/tax) without showing an error. If you mark a product as non-taxable in Campfire, Stripe Tax doesn’t charge tax on it.

## Set customer tax exemptions

In Campfire, select **Yes** for **Is the customer tax exempt?** on the customer’s record. When you add the customer to an invoice, Campfire copies the exemption setting to the invoice. You can change it when you create or update the invoice.

## How Stripe Tax calculates tax

- **Customer location**: Stripe Tax uses the shipping address on the invoice. If the shipping address is missing or Stripe Tax can’t read its format, it uses the billing address. If neither address is usable, Stripe Tax can’t calculate tax for the invoice.
- **Tax behavior**: Stripe Tax treats prices as tax-exclusive and adds tax to each taxable line item.
- **Credit memos**: When you apply a credit memo to an invoice, Stripe Tax reduces the taxable amount for matching products in the invoice’s tax transaction. Any remaining credit for one product doesn’t reduce the taxable amount for another.

## Format customer addresses

In Campfire, use this format for the customer’s shipping and billing addresses. If the address includes an apartment or suite number, put it on a separate line after the street address.

```text
27 Fredrick Ave
Brothers, OR 97712
US
```

## Limitations

- You can connect multiple Campfire workspaces to the same Stripe account. Each workspace can have only one active Stripe Tax connection at a time.
- Connecting your workspace doesn’t import existing invoices.
- Line item quantities must be whole numbers. A fractional quantity, such as 1.5, prevents Stripe Tax from calculating tax for the entire invoice or credit memo.
- Stripe Tax ignores a credit memo if its currency doesn’t match the invoice currency. For example, a credit memo in EUR doesn’t reduce the taxable amount on an invoice in USD.
