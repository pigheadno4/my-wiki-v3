<!-- Source URL: https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use Stripe Tax for California software tax (SB 122)

Configure tax collection, manage customer exemptions and allocations, and track purchases for California's software tax rules.

Starting January 1, 2027, California generally applies sales and use tax to qualifying prewritten software under [Senate Bill 122](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB122). The change includes software that customers download or access remotely, including many software-as-a-service (SaaS) products. Work with your tax advisor to determine how these rules apply to your products and customers.

Stripe Tax automatically applies the updated taxability rules to transactions on or after January 1, 2027.

To collect California tax on affected sales:

- [Use the correct product tax codes](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#review-affected-product-tax-codes).
- [Maintain an active California registration in Stripe Tax](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#review-your-california-registration).
- [Enable tax calculation in each sales flow you use](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#enable-automatic-tax-in-every-sales-flow).

You can also [record eligible customer exemptions and multiple points of use (MPU) allocations](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions) in the Dashboard.

This guide provides general information and isn’t legal or tax advice.

## Before you begin

- [Activate Stripe Tax](https://docs.stripe.com/tax/set-up.md) on your account.
- Work with your tax advisor to determine whether California’s software tax rules apply to your products and customers.

## Confirm your Stripe Tax settings

Review the settings Stripe Tax uses for your transactions:

1. Open [Tax settings](https://dashboard.stripe.com/settings/tax) in the Dashboard.
2. Confirm that your **Head office address** is complete and current. Stripe uses it as an input when determining tax treatment.
3. Review the **Preset product category**. You can change the preset in **Tax settings**. Stripe Tax uses it for products that don’t have an explicit tax code.

## Review affected product tax codes

Use the [product tax code reference](https://docs.stripe.com/tax/tax-codes.md) to match your products to product tax codes (PTCs):

1. Confirm whether you provide downloaded or remotely accessed software, and whether you sell it for personal or business use.
2. Assign the PTC that matches what you sell. We recommend explicit codes for each product. A correct preset code is also appropriate when it accurately classifies products without an explicit code.
3. Create separate products when different uses require different PTCs.
4. Ask your tax advisor to review ambiguous classifications. Don’t select a code only to produce a preferred tax result.

The following table lists the product taxability changes in Stripe Tax effective January 1, 2027. This is a list of taxability changes, not a list of the codes eligible for customer exemptions.

| Product tax code | Name | Expected change effective January 1, 2027 |
| --- | --- | --- |
| `txcd_10103000` | Software as a service (SaaS) - personal use | Becomes taxable |
| `txcd_10103001` | Software as a service (SaaS) - business use | Becomes taxable |
| `txcd_10103100` | Software as a service (SaaS) - electronic download - personal use | Becomes taxable |
| `txcd_10103101` | Software as a service (SaaS) - electronic download - business use | Becomes taxable |
| `txcd_10202000` | Downloadable Software - personal use | Becomes taxable |
| `txcd_10202001` | Downloadable Software - non-recreational - personal use | Becomes taxable |
| `txcd_10202003` | Downloadable Software - business use | Becomes taxable |
| `txcd_10105001` | Artificial Intelligence as a Service (AIaaS) - Cloud Based - Personal Use | Becomes taxable |
| `txcd_10105002` | Artificial Intelligence as a Service (AIaaS) - Cloud Based - Business Use | Becomes taxable |
| `txcd_10105003` | Artificial Intelligence as a Service (AIaaS) - Cloud Based & Downloaded - Personal Use | Becomes taxable |
| `txcd_10105004` | Artificial Intelligence as a Service (AIaaS) - Cloud Based & Downloaded - Business Use | Becomes taxable |
| `txcd_10504003` | Electronic software documentation or user manuals - Prewritten, electronic delivery | Becomes taxable |
| `txcd_10702000` | Online Dating Services | Becomes taxable |
| `txcd_10701400` | Website Information Services - Business Use | Becomes taxable |
| `txcd_10701401` | Website Information Services - Personal Use | Becomes taxable |
| `txcd_20060158` | On demand Online Courses - pre-recorded audio or audio visual content (streamed) | Becomes taxable |
| `txcd_20060258` | On demand Online Courses - pre-recorded audio or audio visual content (streamed and downloadable) | Becomes taxable |
| `txcd_20060358` | On demand Online Courses - written material content (viewable or viewable and downloadable) | Becomes taxable |
| `txcd_20120002` | SaaS Implementation and Setup Services - Mandatory | Becomes taxable |
| `txcd_37071001` | Software Maintenance Agreement - Optional, Prewritten, Electronic Delivery, Updates Only | Becomes taxable |
| `txcd_37071002` | Software Maintenance Agreement - Optional, Prewritten, Electronic Delivery, Updates and Services | Becomes taxable |
| `txcd_37071101` | Software Maintenance Agreement - Mandatory, Prewritten, Electronic Delivery | Becomes taxable |

> #### PaaS tax treatment in California
> 
> Starting January 1, 2027, Stripe Tax will continue to treat Platform as a Service (PaaS) PTCs as nontaxable by default in California. California’s [revised proposed emergency regulations](https://cdtfa.ca.gov/taxes-and-fees/Reg1600-Emergency-Text.pdf) no longer name PaaS as an example of digital infrastructure excluded from tax, so we’ve asked the state to clarify their position. This default doesn’t mean every offering marketed as PaaS qualifies for the exclusion. If you determine that your offering is taxable and the PaaS code still accurately describes it, you can use [Stripe Tax customizations](https://docs.stripe.com/tax/tax-customizations.md) to set the applicable code to **Taxable** at the **Standard rate** for California without changing its treatment in other states.

## Review price tax behavior

Confirm how each affected price presents tax to your customer:

- **Exclusive**: Stripe adds tax to the price, increasing the customer’s total when tax applies.
- **Inclusive**: The existing total includes tax. When tax applies, the amount you receive excluding tax decreases instead of the customer’s total increasing.
- **Unspecified**: Your default tax behavior can apply where the price doesn’t define one. Review **Include tax in prices** in [Tax settings](https://dashboard.stripe.com/settings/tax).

After you explicitly set `tax_behavior` to `inclusive` or `exclusive` on a `Price`, you can’t change it. If you need different behavior, create a replacement price and update the relevant integration, subscription, or payment link to use it. See [Tax behavior](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md#tax-behavior).

## Review your California registration

Review [Stripe Tax obligation monitoring](https://docs.stripe.com/tax/monitoring.md) and your California sales records with your tax advisor. A monitoring alert doesn’t determine your legal obligation. Review the [monitoring exceptions and assumptions](https://docs.stripe.com/tax/monitoring.md#exceptions-and-assumptions).

Choose the registration path that applies to your business:

- **Already registered and collecting in Stripe Tax**: Review your existing California registration in [Tax locations](https://dashboard.stripe.com/tax/locations). Don’t add a duplicate or move its start date to January 1, 2027 solely because software taxability changes.
- **Registered directly with CDTFA**: After you register with the California Department of Tax and Fee Administration (CDTFA), [add your existing registration to Stripe Tax](https://docs.stripe.com/tax/registering.md). Start collecting if it’s already active, or schedule collection for its effective date. Adding a registration to Stripe doesn’t register your business with California.
- **Registering through Stripe**: If eligible, [ask Stripe to register for you](https://docs.stripe.com/tax/use-stripe-to-register/united-states.md). The registration appears automatically in the Dashboard. Review its status and effective date instead of adding it manually.

Don’t collect California tax in live mode before your legal registration takes effect. This restriction doesn’t prevent you from adding a sandbox registration for testing.

## Enable automatic tax in every sales flow

Review each integration and existing reusable object, even if automatic tax is already enabled for some sales:

1. For API-created Checkout Sessions, invoices, subscriptions, and payment links, set `automatic_tax[enabled]=true` on the applicable creation request. For transactions created in the Dashboard, enable automatic tax calculation in that workflow.
2. [Update existing subscriptions](https://docs.stripe.com/tax/subscriptions/update.md) that don’t use automatic tax. If you replaced prices to change tax behavior, update the relevant subscriptions to use the replacement prices.
3. [Update existing payment links](https://docs.stripe.com/tax/payment-links.md) to enable automatic tax and use the intended prices. Enabling tax on new creation requests doesn’t update existing subscriptions or reusable payment links.
4. For a custom `PaymentIntent` integration, follow [Stripe Tax with PaymentIntents](https://docs.stripe.com/tax/payment-intent.md) to calculate tax, collect payment, and record transactions and refunds. Don’t add `automatic_tax` to a `PaymentIntent` request.

See [Set up Stripe Tax](https://docs.stripe.com/tax/set-up.md) for detailed instructions for your integration.

## Verify the address Stripe Tax uses

Provide complete, accurate billing and shipping addresses where applicable. Review the [address hierarchy for each integration](https://docs.stripe.com/tax/customer-locations.md#address-hierarchy), especially when billing and shipping addresses differ. Stripe Tax generally prioritizes shipping over billing for invoices and subscriptions. Checkout and payment links use addresses available during the session. In Checkout, that can include a saved shipping address for an existing customer.

You don’t need the billing-priority preview if your integration already provides a complete, accurate billing address for tax calculation and doesn’t use a competing shipping address.

### California billing-address priority (Private preview)

If your integration has both addresses and needs to prefer billing when it resolves to California, contact [Stripe support](https://support.stripe.com/contact) or your Stripe sales or account team to request access. Stripe configures the preference for your account. There’s no Dashboard setting or API parameter to enable it.

Before requesting the preference, review these limits:

- The preference depends on the billing address resolving to California. A California shipping address alone doesn’t trigger it.
- The preference isn’t limited to SB 122 product tax codes. It can affect tax calculations for other products.
- Checkout can only choose between addresses available for tax calculation. Collecting shipping doesn’t guarantee that a separate billing address is available.
- If you pass an address in `customer_details` to the Tax Calculations API, you supply one address and its source. Stripe uses that address instead of choosing between billing and shipping.

### Export customer address changes 

[California Regulation 1600(d)(3)(C)](https://cdtfa.ca.gov/taxes-and-fees/Reg1600-Final-Emerg-Text.pdf) requires you to obtain the exemption certificate described in Regulation 1600.3 if a customer gives you only an out-of-state address at the time of a covered software sale and your records show that they gave you a California address in the previous 12 months. If the customer doesn’t provide the certificate, the regulation presumes their known address is in California for purposes of determining where the sale took place.

Use this CSV to find covered software sales that might need review under California’s rules. The export flags a sale when all of the following apply:

- Stripe Tax resolved the sale to an address outside California.
- The customer provided no more than one billing or shipping address.
- Stripe Tax resolved a transaction for the same customer to California in the 12 months before the sale.

Each row shows the customer’s latest flagged sale, the preceding California transaction, and the resolved address for each. It also shows the number of flagged sales for that customer in the selected date range. A flag doesn’t determine where the sale took place.

1. In the Dashboard, select **Tax** > **Locations** > [California](https://dashboard.stripe.com/tax/locations/us-ca).
2. Under **Resources**, select **Export customer address changes (SB 122)**.
3. Select a date range starting on or after January 1, 2027, and then select **Download**.
4. Use `customer_id` to match customers to your records. Compare the `current_` and `previous_in_jurisdiction_` columns, and use `flagged_transaction_count` to see how many sales the export flagged.

The export uses recorded Stripe Tax transactions with a saved customer. It excludes sale transactions from invoices that were later voided, whether they’re outside-California sales or preceding California transactions. It still considers sales that were later reversed by refunds or credit notes. The export doesn’t account for addresses stored only in your other records or filter out customers who already provided an exemption certificate. It doesn’t recalculate tax or change the address Stripe Tax uses. An unflagged sale doesn’t establish that California tax doesn’t apply. Review flagged sales against your records with your tax advisor to determine whether to request an exemption certificate or apply California tax.

## Track buyer purchase volume

California’s buyer direct-payment rule can shift responsibility for paying use tax to a buyer whose qualifying purchases from one seller exceed 5 million USD. When direct payment applies, the seller doesn’t collect the tax on covered purchases. The buyer reports and pays any tax due directly to CDTFA. Work with your tax advisor to determine which purchases count and what permits, certificates, or waivers apply.

### Count purchases toward the threshold

In 2027, assess qualifying purchases in that calendar year. Starting in 2028, check the current and previous calendar years separately. Don’t add the amounts for the 2 years together.

### Automatic buyer purchase volume tracking

Live-mode monitoring starts on January 1, 2027. You can [simulate purchases in a sandbox](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#check-recorded-purchase-volume) using Subscription simulations.

Stripe Tax tracks purchasing volume by Stripe account and `Customer` record for supported, recorded Stripe Tax transactions. It doesn’t combine purchases across Stripe accounts or across multiple `Customer` records for the same buyer, and doesn’t include purchases outside Stripe Tax. For Connect, monitoring supports a transaction only when the account liable for the tax also owns the `Customer` record. It doesn’t support any Stripe Managed Payments activity. Stripe sends monthly emails when it identifies customers approaching or exceeding the threshold.

### Export software purchases by customer 

Use this CSV to identify customers whose monitored California software purchases are approaching the 5 million USD buyer direct-payment threshold. The export shows the volume Stripe counted for each saved customer record for one calendar year. It doesn’t combine separate customer records or Stripe accounts. Transactions can take up to 3 hours to appear in the export. For Connect, the export includes a transaction only when the account liable for the tax also owns the `Customer` record. It excludes any Stripe Managed Payments activity. It shows purchase volume, not the tax treatment of individual invoice lines. Checking the export or receiving a notification doesn’t change how Stripe Tax collects tax.

Live-mode monitoring starts on January 1, 2027. If you test before January 1, 2027, [simulate recorded purchases in a sandbox](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#check-recorded-purchase-volume) using Subscription simulations.

1. In the Dashboard, open [California](https://dashboard.stripe.com/tax/locations/us-ca) in **Tax** > **Locations**. Under **Resources**, select **Export software purchases by customer (SB 122)**.
2. Select a **Tax year**, then select **Download**. To get an email when this download is ready, select **Send export to** and add your email address.
3. Use `customer_id` to match a row to your records. `threshold_progress_amount` is the monitored purchase amount in dollars, not cents. `threshold_exceeded_at` shows when Stripe first recorded the monitored volume reaching the threshold, in UTC. It’s blank if Stripe hasn’t recorded that event. Use `updated_at` to see when the monitored volume last changed.

This export isn’t a filing report or a determination of who owes tax. Review it alongside your own records, including sales Stripe doesn’t monitor.

### Automatically apply buyer direct payment  (Private preview)

If direct payment applies, you can record the treatment manually in the Dashboard using [California software exemptions](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#prepare-to-manage-customer-exemptions). Automatic buyer direct payment requires a separate private preview in addition to customer-volume monitoring. With that access, Stripe Tax can add a direct-payment exemption after it processes a transaction that takes a customer’s tracked volume past the threshold. Don’t rely on the preview to stop collection on the transaction that crosses the threshold or to verify the buyer’s eligibility. Contact [Stripe support](https://support.stripe.com/contact) or your Stripe sales or account team to request access.

## Add an exemption for covered software

Use [location-based tax exemptions](https://docs.stripe.com/tax/exemptions.md) to record a customer’s California software exemption or multiple points of use (MPU) allocation in the Dashboard. To [create California tax exemptions through the API](https://docs.stripe.com/tax/exemptions.md?dashboard-or-api=api#california-software-api), you need access to the private preview. Contact [Stripe support](https://support.stripe.com/contact) or your Stripe sales or account team to request access.

Work with your tax advisor to determine which treatment applies. Gather the `Customer` ID, applicable dates, and required documentation before adding the exemption.

When you select California as the location of an exemption, choose what the exemption covers:

- **All transactions in California**: The customer is exempt from all California sales tax.
- **Only software and digital services (SB 122)**: The exemption applies only to covered software and digital services, such as SaaS, downloadable software, and AI services. Stripe Tax continues to tax the customer’s other products.

To add an exemption for covered software:

1. In the Dashboard, open the customer’s details page.
2. In **Tax information**, find **Exemptions** and click **Add exemption**.
3. Select **California** as the location and choose **Only software and digital services (SB 122)**.
4. Choose an **Exemption type** and enter the applicable dates. For **Multiple points of use (MPU)**, choose **Allocated by percentage of use** or **Not allocated (blanket)**. If you choose **Allocated by percentage of use**, enter the customer’s California-use percentage in **Usage in California**. For **Other**, describe the exemption in **Reason**.
5. Optionally upload a supporting PDF under **Exemption certificate (optional)**. See [Manage an exemption certificate](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#manage-an-exemption-certificate).
6. Save the exemption, then save the customer.

The customer’s global **Tax status**, if set to **Exempt** or **Reverse charge**, takes precedence over location-specific exemptions. An exemption for all California sales also takes precedence over a California software-specific exemption. See [Interact with overlapping tax exemptions](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#overlapping-exemptions).

The following exemption reasons determine how Stripe Tax treats covered software purchases.

### Direct pay permit

Work with your tax advisor to determine whether a customer qualifies for direct payment and has the necessary permit or documentation. Gather the `Customer` ID and applicable dates, and review purchases outside Stripe Tax or under other `Customer` records before recording the treatment.

Choose **Direct pay permit** when the customer holds a direct pay permit. Buyer direct payment shifts responsibility for paying tax to the buyer; it doesn’t eliminate tax owed. The [automatic buyer direct-payment preview](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#automatic-buyer-direct-payment) doesn’t stop collection on the transaction that crosses the threshold.

### Legacy contracts

Choose **Legacy contract** for qualifying purchases and enter the dates the treatment applies. Prepare the `Customer` IDs and exemption start and end dates.

You and your tax advisor determine which purchases qualify. A contract signed before January 1, 2027 doesn’t automatically qualify for an exemption.

### Multiple points of use

Use **Multiple points of use (MPU)** when a customer purchases covered software for use in multiple jurisdictions and qualifies for MPU treatment. Work with your tax advisor to determine which treatment applies.

Under **Which type of MPU applies?**, choose one of the following options:

- **Allocated by percentage of use**: Stripe calculates California tax only on the allocated percentage of each covered purchase. Enter the customer’s California-use percentage in **Usage in California**. The Dashboard accepts percentages from 0.0001% to 99.9999%.
- **Not allocated (blanket)**: Stripe doesn’t calculate California tax on covered purchases. You don’t enter a percentage. A blanket MPU exemption has the same California tax treatment as a 0% allocation.

The selected treatment applies to covered purchases for that customer during the exemption’s effective dates. Stripe Tax continues to calculate tax on products outside the exemption’s scope.

For percentage allocations, you can’t set different percentages by product, invoice, or line item, or add overlapping MPU date ranges for the same customer. An applicable full exemption takes precedence over an MPU allocation.

For a percentage allocation, Stripe Tax calculates California tax on the California share, but doesn’t calculate other states’ taxes on the remainder as part of the allocation. Work with your tax advisor to determine the appropriate MPU treatment and handle obligations outside California.

For example, for a 1,000 USD pre-tax covered purchase with a 60% California allocation, Stripe Tax calculates California tax on 600 USD. For a supported, recorded transaction, customer-volume monitoring counts the 600 USD taxable in California toward the tracked buyer direct-payment threshold. With a blanket MPU exemption, Stripe Tax doesn’t calculate California tax on that covered purchase.

A percentage allocation reduces the taxable amount. If a matching [custom tax rate](https://docs.stripe.com/tax/tax-customizations.md) applies, Stripe Tax can apply that rate to the reduced amount.

### Other

Choose **Other** for a different applicable exemption for covered software. Enter the basis for it in **Reason**.

### Manage an exemption certificate 

Open the exemption and upload a PDF under **Exemption certificate (optional)**, or replace or remove the attached file. Click **Save changes**, then save the customer. Stripe stores the file but doesn’t verify it or use its contents to calculate tax. Uploading a file doesn’t establish eligibility or replace your legal recordkeeping obligations.

If the exemption has an attached certificate, deleting the exemption also deletes the associated certificate record. Retain any documentation you’re required to keep. To remove only the attachment without changing the tax treatment, remove the certificate instead.

### Interact with overlapping tax exemptions 

A customer can have more than one active California exemption that covers the same transaction. When exemptions overlap, the exemption that ranks highest in the following list supersedes the others:

1. Location-based exemptions for all transactions in California
2. Software and digital services exemptions with the **Legacy contract** reason
3. Software and digital services exemptions with the **Other** reason
4. Software and digital services exemptions with the **Direct pay permit** reason
5. Software and digital services exemptions with the **Multiple points of use** reason

MPU allocations for the same customer can’t have overlapping date ranges. Other exemption types can have overlapping date ranges, provided the exemptions aren’t exact duplicates with the same start and end dates.

Avoid adding an exemption that a customer’s existing exemptions override. For example, if a customer has an exemption for all transactions in California, an MPU allocation for the same dates has no effect on their tax calculations.

## Reconcile California tax in your reports

Use [itemized tax exports and Stripe Tax data in Stripe Sigma](https://docs.stripe.com/tax/reports.md) to identify why a recorded California line item has zero or reduced tax. Filter to California and check the line item’s taxability reason. Don’t infer buyer direct payment from a zero tax amount alone.

| Treatment | Reporting `taxability_reason` |
| --- | --- |
| Buyer direct payment | `direct_payment_exempt` |
| Qualifying legacy contract | `legacy_contract_exempt` |
| Multiple points of use — allocated by percentage of use | `mpu_taxable_basis_reduced` |
| Multiple points of use — not allocated (blanket) | `mpu_taxable_basis_exempt` |

Use the [customer volume export](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#download-the-customer-volume-export) to review progress toward the threshold. Use [transaction reporting](https://docs.stripe.com/tax/reports.md) to reconcile tax calculations for recorded sales. Neither calculates or remits use tax on the buyer’s behalf.

## Test your integration

Use a sandbox to verify product taxability, customer exemptions and allocations, and buyer purchase volume tracking before collecting tax in live mode.

### Test the PTC taxability changes 

Use a sandbox to test the California taxability changes for the PTCs in the table. Follow [Testing Stripe Tax](https://docs.stripe.com/tax/testing.md) to configure your test environment. Rules can change before January 1, 2027, including changes by the applicable tax authority.

1. Configure your sandbox’s Stripe Tax settings and add a California registration effective by the simulated transaction date. Live-mode settings and registrations don’t automatically configure your sandbox.
2. [Create a simulation](https://docs.stripe.com/billing/testing/test-clocks/api-advanced-usage.md#create-clock) with its frozen time set to January 1, 2027.
3. [Create a new customer inside the simulation](https://docs.stripe.com/billing/testing/test-clocks/api-advanced-usage.md#setup-simulation) and provide a complete California address. For API setup, associate the customer with the simulation’s test clock.
4. Use a sandbox product with an affected PTC and a valid price with the intended tax behavior. Create a subscription or standalone invoice for that clock-associated customer and enable automatic tax.
5. Inspect the invoice generated by the subscription, or the standalone invoice, and finalize it if it’s still a draft. Finalize the invoice, not the subscription. If you’re testing payment collection, pay the invoice using a test payment method.
6. Check the invoice’s calculated tax. Separately, verify the successful test payment and recorded tax transaction when applicable. Calculated tax doesn’t by itself mean Stripe collected payment.

If tax is zero, review [Zero tax amounts](https://docs.stripe.com/tax/zero-tax.md), including registration, location, and product taxability. Use separate checks for customer exemptions, MPU allocations, and purchase tracking.

### Verify exemptions and allocations

First, verify that a covered software line calculates California tax without an exemption. Then add a treatment to the same saved customer and create a new test transaction within its effective dates.

- With a matching **Direct pay permit**, **Legacy contract**, or **Other** exemption, Stripe Tax calculates no California tax on the covered line. Include a normally taxable line outside the exemption’s scope and verify that its treatment doesn’t change.
- With a **60% MPU allocation**, Stripe Tax calculates California tax on 600 USD of a 1,000 USD pre-tax covered line. Repeat outside the allocation’s effective dates to confirm it doesn’t apply.
- With **Not allocated (blanket)**, verify that Stripe Tax calculates no California tax on a covered software line and returns `not_subject_to_tax`. Include a normally taxable line outside the exemption’s scope and verify that its treatment doesn’t change. Repeat outside the exemption’s effective dates to confirm it no longer applies.
- For subscriptions, check a renewal invoice as well as the initial invoice. Adding or changing an exemption doesn’t recalculate invoices you already finalized.

To verify the treatment with the [Tax Calculations API](https://docs.stripe.com/tax/standalone-tax-api.md), pass the saved customer’s ID and expand `line_items.data.tax_breakdown`. Use a customer with a complete California address, a **Taxable** global tax status, and an active **Direct pay permit** exemption for covered software. This example assumes a calculation date on or after January 1, 2027, within the exemption’s effective dates.

```curl
curl https://api.stripe.com/v1/tax/calculations \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d currency=usd \
  -d "customer={{CUSTOMER_ID}}" \
  -d "line_items[0][amount]=100000" \
  -d "line_items[0][quantity]=1" \
  -d "line_items[0][reference]=covered-software" \
  -d "line_items[0][tax_behavior]=exclusive" \
  -d "line_items[0][tax_code]=txcd_10103001" \
  -d "expand[0]=line_items.data.tax_breakdown"
```

The response includes zero California tax on the 1,000 USD covered software line and `taxability_reason: "not_subject_to_tax"`. This response excerpt shows the relevant fields.

```json
{
  "object": "tax.calculation",
  "currency": "usd",
  "tax_amount_exclusive": 0,
  "line_items": {
    "data": [{
      "reference": "covered-software",
      "amount": 100000,
      "tax_amount": 0,
      "tax_breakdown": [{
        "taxability_reason": "not_subject_to_tax",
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

The API value `not_subject_to_tax` can indicate either a direct pay permit or a blanket MPU exemption. Use the [reporting taxability reason](https://docs.stripe.com/tax/supported-countries/united-states/california-software-tax.md#reconcile-california-tax-in-your-reports) to distinguish these treatments.

### Check recorded purchase volume

Use a [subscription simulation](https://docs.stripe.com/billing/testing.md#simulate-subscriptions) for a saved customer. Set the simulation clock to a future date on or after January 1, 2027. Create a subscription with automatic tax, a covered product, and a test payment method. Advance the simulation until it generates a paid invoice for a supported test transaction. When the applicable year is available and the report has updated, [download the export](https://dashboard.stripe.com/tax/locations/us-ca). Check the recorded progress amount for that `Customer` ID. A draft invoice or tax calculation alone doesn’t create a recorded sale.

The export’s year selector uses the current and previous Pacific calendar years. Advancing a Billing test clock doesn’t change which years you can select. If the simulated year isn’t selectable yet, check the generated invoice and return to the export when that year is available. Testing the export doesn’t test monthly email delivery or the private preview for automatically applying direct payment.

## Official sources

See [California SB 122](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB122) and the [CDTFA rulemaking materials](https://cdtfa.ca.gov/taxes-and-fees/digital-products-emergency.htm) for current guidance. Proposed regulations can change before they become final.
