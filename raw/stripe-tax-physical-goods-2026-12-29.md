<!-- Source URL: https://docs.stripe.com/tax/physical-goods -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax for physical goods

Set up Stripe Tax for your physical goods sales.

If your business sells physical goods that you ship or that the customer receives in person, this guide provides specific steps to implement Stripe Tax according to your business type.

## Availability

Stripe Tax supports the sale of physical goods into any of the [supported countries](https://docs.stripe.com/tax/supported-countries.md#supported-countries) with the **All PTCs** product type. Stripe Tax handles cross-border sale of goods according to regional laws.

Stripe Tax has over 400 Product Tax Codes (PTCs) for physical goods. You can use **General - Tangible Goods** (txcd_99999999) for most physical goods. If your product requires unique tax treatments, you can choose a specific [PTC with the category type Physical goods](https://docs.stripe.com/tax/tax-codes.md?type=physical) that most closely represents your product.

## Set up Stripe Tax for physical goods

1. Follow [Set up your Stripe Tax account](https://docs.stripe.com/tax/set-up.md) instructions, including [automated filing](https://docs.stripe.com/tax/filing.md) and registrations. Use [threshold monitoring](https://docs.stripe.com/tax/monitoring.md) to track where to register based on your sales volume.
2. Configure your [product-specific PTCs and shipping settings](https://docs.stripe.com/tax/products-prices-tax-codes-tax-behavior.md).
3. If you ship goods from locations besides your head office, use [the API](https://docs.stripe.com/tax/ship-from-address.md) to configure ship-from locations.

## In-person and pickup sales

For in-store or pickup sales, you can use the store address as the performance location. Use this option when the customer receives the physical good there and the product tax code lists the `performance_location` requirement as `optional`. Follow the [in-person sales integration guide](https://docs.stripe.com/tax/optional-tax-location/integration-guide.md) to configure a performance location for each eligible line item.

For a purchase made in person that you ship to the customer, use the customer’s ship-to address instead of the store performance location. You can also provide [ship-from information](https://docs.stripe.com/tax/ship-from-address.md) when applicable.

## Regional considerations for physical goods

Some jurisdictions have specific requirements for physical goods sales.

### United States

If your business delivers physical goods in Colorado and Minnesota and is subject to retail delivery fees, add a [retail delivery fee registration](https://docs.stripe.com/tax/registering.md#state-retail-delivery-fee) in those states. Your standard sales tax registration stays in place alongside it, so you can properly collect fees. The retail delivery fee is a flat fee triggered by the delivery of taxable goods, not by the shipping charge, so it also applies to free shipping orders. Learn how to [calculate the retail delivery fee](https://docs.stripe.com/tax/standalone-tax-api.md#retail_delivery_fee).

### European Union

Add the registration that best represents your specific situation. Commonly used registration types include:

- [Domestic](https://docs.stripe.com/tax/supported-countries/european-union.md#eu-businesses-domestic-registration): Local sales within an EU country.
- [One Stop Shop (OSS)](https://docs.stripe.com/tax/supported-countries/european-union.md#outside-eu-businesses-union-oss): Sales of goods located in one EU country that ship to other EU countries. If your business is located outside of the EU, you can choose any destination EU country registration.
- [Import One Stop Shop (IOSS)](https://docs.stripe.com/tax/supported-countries/european-union.md#outside-eu-businesses-ioss): Shipments less than 150 EUR of physical goods into the EU.

## Cross-border sale of goods

If you sell physical goods into a country outside your own, you might choose to tax those sales at the customer’s location. The following countries require adding an [inbound goods registration](https://docs.stripe.com/tax/registering.md?registrationTypeRegion=europe#standard-registration-type-eu) in these cases. By default, Stripe treats the sale of goods to other countries as exports and applies a [zero rate](https://docs.stripe.com/tax/zero-tax.md). However, some cases, such as when you act as the importer for customs purposes, require you to apply local tax to these sales. Adding the inbound goods registration applies tax, irrespective of the value of the goods.

- [All EU countries](https://docs.stripe.com/tax/supported-countries/european-union.md#physical-goods)
- [AU](https://docs.stripe.com/tax/supported-countries/asia-pacific.md?tax-jurisdiction-asia-pacific=australia)
- [CH](https://docs.stripe.com/tax/supported-countries/europe.md?tax-jurisdiction-europe=switzerland-and-liechtenstein)
- [GB (UK)](https://docs.stripe.com/tax/supported-countries/europe.md?tax-jurisdiction-europe=united-kingdom)
- [JP](https://docs.stripe.com/tax/supported-countries/asia-pacific.md?tax-jurisdiction-asia-pacific=japan)
- [NO](https://docs.stripe.com/tax/supported-countries/europe.md?tax-jurisdiction-europe=norway)
- [NZ](https://docs.stripe.com/tax/supported-countries/asia-pacific.md?tax-jurisdiction-asia-pacific=new-zealand)
- [SG](https://docs.stripe.com/tax/supported-countries/asia-pacific.md?tax-jurisdiction-asia-pacific=singapore)
- [UAE](https://docs.stripe.com/tax/supported-countries/asia-pacific.md?tax-jurisdiction-asia-pacific=united-arab-emirates)

You can calculate Canadian HST/GST on cross-border sales into Canada by adding a normal GST/HST registration. Stripe doesn’t calculate tax on cross-border sales into Canada for businesses with a simplified GST/HST registration.

Cross-border sales of [physical goods into the US](https://docs.stripe.com/tax/supported-countries/united-states.md#sales-to-us-customers-from-abroad) apply tax at the customer location by default (if you have a sales tax registration in the states where you ship goods.)

## Multi-channel support

If you sell products on other platforms including [WooCommerce](https://docs.stripe.com/use-stripe-apps/woocommerce.md), [BigCommerce](https://docs.stripe.com/use-stripe-apps/bigcommerce.md), [Adobe Commerce](https://docs.stripe.com/use-stripe-apps/adobe-commerce.md), or [Magento](https://marketplace.stripe.com/apps/payments-for-magento-2), you can install the applicable Stripe Tax connector to calculate tax for sales on that platform. The connectors automatically redirect transactions back to Stripe Tax to enable accurate reports and filing.

If you have off-Stripe sales, you can [import them](https://docs.stripe.com/tax/imports.md) to Stripe to centralize your data and use threshold monitoring, reports, and automated filing.

If you have sales on Shopify, you can use the [Stripe Tax for Shopify app](https://docs.stripe.com/use-stripe-apps/shopify.md), which automatically imports Shopify transactions to Stripe Tax for reporting and filing.

## B2B sales and exemption certificates

Your EU cross-border sales to business customers (B2B sale) might require reverse charges. You must collect your customer’s VAT number to apply the [zero VAT rate](https://docs.stripe.com/tax/zero-tax.md#exempt-customers) to these sales.

Learn more how to collect Tax IDs in [Checkout](https://docs.stripe.com/tax/checkout/tax-ids.md) and display them on [invoices](https://docs.stripe.com/tax/invoicing/tax-ids.md).

Manage exemption certificates with the [EXEMTAX Stripe App](https://support.stripe.com/questions/tax-exemption-certificate-management).

## Customization

You can [customize](https://docs.stripe.com/tax/tax-customizations.md) our taxability logic for unique cases, such as to:

- Apply special taxability rules, such as exemptions, to your business.
- Change the Stripe local district defaults to opt in or out of local rule taxes. For example, Denver, CO subjects businesses to up to five different taxes, including state, county, city, and district. If you don’t qualify to pay tax in one or more of these categories, you can exclude it from collection by adding a “non-taxable” customization for the administrative area and PTCs.
