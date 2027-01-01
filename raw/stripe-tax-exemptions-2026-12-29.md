<!-- Source URL: https://docs.stripe.com/tax/exemptions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax exemptions

Apply tax exemptions to specific US states, Canadian provinces, or countries for a customer and manage California software tax exemptions and allocations.

> #### Sign in to enable Stripe Tax
> 
> [Log in](https://dashboard.stripe.com/settings/tax) or [sign up](https://dashboard.stripe.com/register) to enable Stripe Tax.

Tax exemptions let you attach one or more exemptions to a customer in the Dashboard, each scoped to a jurisdiction and date range. Stripe Tax automatically applies or removes tax per transaction depending on whether an active exemption covers that transaction’s tax jurisdiction.

For California software exemptions, including multiple points of use (MPU) exemptions and allocations, see [Add an exemption for covered software](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions).

These exemptions only affect tax calculations made by Stripe Tax. They don’t affect tax calculations performed by third-party tax providers, including Avalara and Anrok.

You’re responsible for determining eligibility and retaining any required documentation. For supporting PDFs attached to California software exemptions, see [Manage an exemption certificate](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#manage-an-exemption-certificate).

## Before you begin

- [Activate Stripe Tax](https://docs.stripe.com/tax/set-up.md) on your account.
- Set the customer’s **Tax status** to **Taxable**. If **Tax status** is set to **Exempt** or **Reverse charge**, that global setting takes full precedence over any exemptions you’ve added. See [Interact with the global tax status](https://docs.stripe.com/tax/exemptions.md#interact-with-the-global-tax-status).

## How it works

When you add an exemption to a customer, Stripe Tax uses it during calculation as follows:

1. Stripe loads all active exemptions for the customer.

2. Stripe matches those exemptions against the jurisdiction where tax is owed.

3. A matching full exemption results in zero tax for the covered items in that jurisdiction. For exemptions covering all purchases in the jurisdiction, Stripe Tax sets `taxability_reason` to `customer_exempt`. For California MPU exemptions and allocations, see [Multiple points of use](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#multiple-points-of-use).

   For California software exemptions, the `taxability_reason` [depends on the treatment](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#verify-exemptions-and-allocations).

4. Stripe taxes transactions for jurisdictions without a matching exemption normally.

## Supported locations

| Region | Granularity | Notes |
| --- | --- | --- |
| United States | State level | A state-level exemption applies to all local jurisdictions within that state, including home rule jurisdictions. |
| Canada | Province and tax type | You can apply exemptions on two levels: for federal GST/HST for all Canadian provinces, and for each of the provincial taxes. See [Add Canada exemptions](https://docs.stripe.com/tax/exemptions.md#add-canada-exemptions). |
| Other countries | Country level | One entry covers all transactions in that country. |

## Add an exemption 

#### Dashboard

1. In the Dashboard, open the customer’s details page.
2. In the **Tax information** section, find the **Exemptions** subsection and click **Add an exemption**.
3. Under **Location**, select the jurisdiction.
   - **United States**: Select the applicable state. For California software exemptions, including MPU exemptions and allocations, see [Add an exemption for covered software](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions).
   - **Canada**: Select the applicable **Province**. To exempt GST and HST across all Canadian provinces, select **Canada GST and HST**.
4. Optionally set the date range:
   - **Start date**: If left blank, the exemption starts immediately. Set a future date to schedule the exemption.
   - **End date**: Set a date if the exemption expires. Leave blank for no expiration.
5. Click **Save**.

The exemption appears in the customer’s **Exemptions** list. You can add as many exemptions as needed for different locations.

If the customer’s global **Tax status** is set to **Exempt** or **Reverse charge**, a warning appears. Set **Tax status** to **Taxable** first for exemptions to take effect.

#### API

Tax exemptions are generally available in the Dashboard. The Tax Exemptions API is in [private preview](https://docs.stripe.com/release-phases.md).

You can also [upload and manage tax certificates](https://docs.stripe.com/tax/certificates.md) through the Tax Certificates API, which is in private preview. Attaching a certificate doesn’t change how Stripe Tax calculates tax.

### Request early access to the Tax Exemptions API

The Tax Exemptions API is in private preview. Register your interest and we'll follow up to confirm if you're eligible.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/tax/exemptions" \
  -d '{"email": "EMAIL", "preview": "stripe_tax_exemptions_preview"}'
```

Use the Tax Exemptions API to manage exemptions instead of the Dashboard. To create a tax exemption, provide the customer ID, a two-letter `country` code, and an `effective_date`.

For US exemptions, include the `us` parameter with a supported two-letter state code.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=US \
  -d "us[state]=OH" \
  -d effective_date={{EFFECTIVE_DATE}}
```

Stripe returns a `customer_tax_exemption` object:

```json
{
  "id": "txe_1AbCdEfGhIjKlMnO",
  "object": "customer_tax_exemption",
  "customer": "{{CUSTOMER_ID}}",
  "country": "US",
  "us": {
    "state": "OH"
  },
  "effective_date": "{{EFFECTIVE_DATE}}",
  "expiration_date": null,
  "created": 1798761600,
  "livemode": false
}
```

### Canada exemptions 

For Canadian exemptions, include the `ca` parameter with a `tax_type` of `gst_hst`, `pst`, `qst`, or `rst`.

- `gst_hst` applies throughout Canada. Omit `state`.
- `pst` requires `state: "BC"` or `state: "SK"`.
- `rst` requires `state: "MB"`.
- `qst` requires `state: "QC"`.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=CA \
  -d "ca[tax_type]=gst_hst" \
  -d effective_date={{EFFECTIVE_DATE}} \
  -d expiration_date={{EXPIRATION_DATE}}
```

### Other countries

For countries other than the US and Canada, omit both the `us` and `ca` parameters:

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d country=NL \
  -d effective_date={{EFFECTIVE_DATE}}
```

### Requirements for all exemptions

- `effective_date` must be today or later in UTC. You can’t backdate an exemption. If a certificate is already in effect, use the current UTC date.
- `expiration_date` is optional and must be on or after `effective_date`. Omit it for an exemption with no expiration date.
- A customer can have up to 500 non-deleted exemptions in each mode.
- You can create overlapping exemptions for the same jurisdiction. This lets you create a renewed exemption before you delete the exemption it replaces. Stripe rejects exact duplicates. See [Add multiple exemptions and overlapping date ranges](https://docs.stripe.com/tax/exemptions.md#multiple-exemptions).

## Manage exemptions 

### View exemptions 

#### Dashboard

The **Tax information** section of the customer’s details page contains all active and expired exemptions. Each row shows the location, start date, and end date, or **No end date** if the exemption doesn’t expire. Open any exemption to review it. For California software-specific controls, see [Add an exemption for covered software](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions).

#### API

List a customer’s exemptions to retrieve them. The response excludes deleted exemptions. To retrieve a deleted exemption, retrieve it by ID.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions \
  -u "<<YOUR_SECRET_KEY>>:"
```

Retrieve an exemption with the exemption ID. You can also retrieve deleted exemptions, which include `deleted: true`.

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions/txe_1AbCdEfGhIjKlMnO \
  -u "<<YOUR_SECRET_KEY>>:"
```

### Delete an exemption 

#### Dashboard

To delete an exemption:

1. Click the exemption to open it, then click **Delete exemption**.
2. Confirm the deletion.
3. Save the customer.

Deletion is permanent. To reinstate the exemption, add it again.

#### API

Delete an exemption to remove it. Deleted exemptions don’t appear in list results, but remain retrievable by ID with `deleted: true`.

```curl
curl -X DELETE https://api.stripe.com/v1/customers/{{CUSTOMER_ID}}/tax_exemptions/txe_1AbCdEfGhIjKlMnO \
  -u "<<YOUR_SECRET_KEY>>:"
```

## Add US exemptions 

Each US exemption is scoped to a single state. A state-level exemption applies to all local jurisdictions within that state, including home rule jurisdictions such as cities in Colorado that administer their own local sales tax.

### California software and digital services exemptions (SB 122) 

For California software and digital services, you can [add an exemption for covered software](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions), including a percentage-based or blanket multiple points of use (MPU) exemption. You can also [manage a supporting exemption certificate](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#manage-an-exemption-certificate) in the Dashboard.

#### Interact with overlapping tax exemptions 

If a customer has more than one applicable exemption, review [how overlapping tax exemptions interact](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#overlapping-exemptions) to understand which takes precedence.

## Add Canada exemptions 

The Canadian tax system consists of a combination of federal (GST/HST) and provincial (PST, QST, or RST) taxes. An exemption for the federal GST and HST applies to sales in all provinces, but an exemption for a provincial tax only applies to that tax in that province.

### Understand GST and HST cross-province behavior 

GST and HST both represent the federal component of Canadian tax. HST is the combined federal and provincial rate used in participating provinces. Because of this, an active GST or HST exemption for any province also exempts the GST or HST component in every other province.

To exempt a customer from GST and HST tax across all provinces, add a **Canada GST and HST** exemption.

To exempt a customer from provincial tax in a single province, add an exemption for that province.

## Add multiple exemptions and overlapping date ranges 

You can add multiple exemptions to the same customer. These can be across different locations, or for the same location with different date ranges. This covers common scenarios:

- **Annual exemption renewals**: A customer’s 2026 exemption expires December 31. You receive confirmation of their 2027 exemption in November. Add it with a January 1, 2027 start date. The two exemptions can overlap.
- **Replacement exemptions**: A customer receives a new tax exemption mid-year. Add it immediately. It can run concurrently with the existing one.

Stripe rejects exact duplicates. Two exemptions aren’t necessarily duplicates because they cover the same location and dates. For California MPU allocation date-range restrictions, see [Multiple points of use](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#multiple-points-of-use).

## Interact with the global tax status 

When you set a customer’s global tax status in the Dashboard, Stripe Tax uses that status globally by default. As a result, a customer is either taxable, fully exempt, or subject to reverse charge everywhere.

The customer’s **Tax status** controls a global override that takes precedence over all exemptions:

| Customer Tax status | Exemptions present | Result |
| --- | --- | --- |
| Taxable | None | Tax calculated normally |
| Taxable | Active exemptions | Exemptions applied |
| Exempt | Any | Customer is exempt on all transactions |
| Reverse charge | Any | Reverse charge on all transactions |

Set the customer’s **Tax status** to **Taxable** in the **Tax information** section to activate behavior.

## Exemptions and customizations 

If you use [Stripe Tax customizations](https://docs.stripe.com/tax/tax-customizations.md) to set custom tax rates, a matching full exemption takes precedence over a custom rate. For California MPU exemptions and allocations, see [Multiple points of use](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#multiple-points-of-use).

## Unsupported scenarios 

The following scenarios aren’t supported:

- **Local jurisdiction exemptions**: You can’t scope an exemption to a specific city or county within a state, such as Chicago within Illinois. A state exemption applies to the entire state including all locals.
- **Exemption reasons**: Outside California software exemptions, you can’t record an exemption category, such as resale, government, or nonprofit. For California software exemption reasons, see [Add an exemption for covered software](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions).
- **Exemption certificate validation**: Stripe Tax doesn’t validate exemption certificates. You remain responsible for checking that each certificate supports the exemption.
- **Partial exemptions**: Outside California software exemptions, an exemption applies in full to the covered jurisdiction. For California software, [MPU allocations](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#multiple-points-of-use) can reduce the taxable amount, rather than the tax rate.
- **Reverse charge per jurisdiction**: You can’t set a reverse charge for a single jurisdiction. Collect your customer’s tax ID or use the global **Reverse charge** tax status. See [Zero tax and reverse charges](https://docs.stripe.com/tax/zero-tax.md#reverse-charges).

## Test with the Tax Calculations API 

If you use the [Tax Calculations API](https://docs.stripe.com/tax/standalone-tax-api.md), exemptions apply automatically when you pass a `customer` ID — you don’t need any additional parameters. Stripe loads the customer’s active exemptions and factors them into the calculation.

```curl
curl https://api.stripe.com/v1/tax/calculations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d currency=eur \
  -d "customer={{CUSTOMER_ID}}" \
  -d "line_items[0][amount]=1000" \
  -d "line_items[0][quantity]=1" \
  -d "line_items[0][reference]=line item 1" \
  -d "line_items[0][tax_behavior]=exclusive" \
  -d "line_items[0][tax_code]=txcd_10000000"
```

In this example, a **full** customer exemption applies. The line item returns zero tax with `taxability_reason: "customer_exempt"`:

```json
{
  "object": "tax.calculation",
  "currency": "eur",
  "tax_amount_exclusive": 0,
  "line_items": {
    "data": [{
      "reference": "line item 1",
      "amount": 1000,
      "tax_amount": 0,
      "tax_breakdown": [{
        "taxability_reason": "customer_exempt",
        "tax_rate_details": null,
        "amount": 0
      }]
    }]
  }
}
```

When a California software and digital services exemption determines the tax treatment for a line item, check `taxability_reason` in that item’s `tax_breakdown`:

| California exemption reason | Tax Calculations API `taxability_reason` | Result for the covered line item |
| --- | --- | --- |
| Direct pay permit | `not_subject_to_tax` | The seller doesn’t collect California tax on the line. This doesn’t mean the buyer owes no tax. |
| Legacy contract | `product_exempt` | Stripe Tax applies zero California tax to the line. |
| Multiple points of use — allocated by percentage of use | `taxable_basis_reduced` | Stripe Tax calculates California tax on the allocated share. The allocation reduces the taxable amount, not the tax rate. |
| Multiple points of use — not allocated (blanket) | `not_subject_to_tax` | Stripe Tax doesn’t calculate California tax on the covered line. |
| Other | `customer_exempt` | Stripe Tax applies zero California tax to the line. |

When no exemption applies, Stripe taxes the transaction at the rate for the transaction’s jurisdiction:

```json
{
  "object": "tax.calculation",
  "currency": "eur",
  "tax_amount_exclusive": 210,
  "line_items": {
    "data": [{
      "reference": "line item 1",
      "amount": 1000,
      "tax_amount": 210,
      "tax_breakdown": [{
        "taxability_reason": "standard_rated",
        "tax_rate_details": {
          "percentage_decimal": "21.0",
          "tax_type": "vat"
        },
        "amount": 210
      }]
    }]
  }
}
```

The customer’s shipping or billing address is one of the factors that determines the situs. Stripe matches that situs against the customer’s active exemptions, so the same customer can return exempt on one transaction and taxable on another depending on where each transaction ships.

## Use with Invoices, Subscriptions, and Checkout Sessions 

Exemptions apply automatically to Invoices, Subscriptions, and Checkout Sessions when you pass a `customer` ID. Pass `customer` as a reference to an existing Customer object (not as inline `customer_details` or `customer_email`), so Stripe can load the customer’s active exemptions. Enable `automatic_tax` as you would for any automatic tax integration. No additional parameters are required.

### Invoices 

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "automatic_tax[enabled]=true"
```

### Subscriptions 

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "items[0][price]={{PRICE_ID}}" \
  -d "automatic_tax[enabled]=true"
```

Stripe evaluates the customer’s active exemptions on each invoice generated by the subscription. If an exemption expires between billing cycles, the next invoice taxes the customer normally for that jurisdiction.

### Checkout Sessions 

```curl
curl https://api.stripe.com/v1/checkout/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "line_items[0][price]={{PRICE_ID}}" \
  -d "line_items[0][quantity]=1" \
  -d mode=payment \
  -d "automatic_tax[enabled]=true" \
  --data-urlencode "success_url=https://example.com/success"
```

In all three cases, a matching full exemption applies zero tax for the covered jurisdiction. For exemptions covering all purchases in the jurisdiction, Stripe Tax sets `taxability_reason` to `customer_exempt`. For California MPU exemptions and allocations, see [Multiple points of use](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#multiple-points-of-use).

For California software exemptions, the `taxability_reason` [depends on the treatment](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#verify-exemptions-and-allocations).

The field appears at a different path depending on the Stripe product:

- **Invoice**: `lines.data[].taxes[].taxability_reason`
- **Subscription**: on each generated invoice at `lines.data[].taxes[].taxability_reason`
- **Checkout Session**: `line_items.data[].taxes[].taxability_reason`, available when the session is expanded with `?expand[]=line_items.data.taxes`

## See also

- [Zero tax amounts and reverse charges](https://docs.stripe.com/tax/zero-tax.md)
- [Determine customer locations](https://docs.stripe.com/tax/customer-locations.md)
- [Set up Stripe Tax](https://docs.stripe.com/tax/set-up.md)
- [Tax customizations](https://docs.stripe.com/tax/tax-customizations.md)
- [Use Stripe Tax for California software tax](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md)
