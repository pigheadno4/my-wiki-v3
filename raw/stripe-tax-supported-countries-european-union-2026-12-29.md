<!-- Source URL: https://docs.stripe.com/tax/supported-countries/european-union -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax in the European Union

Learn how to use Stripe Tax to register, collect, and file tax in the EU.

If you’re selling goods and services to customers in the European Union (EU), you might need to collect value added tax (VAT). This applies even if your business isn’t established (based) in the EU. Although the VAT laws are similar across the EU, the tax rates and rules vary per country.

## Countries in the EU 

Stripe can calculate tax in all of the countries in the European Union. For country-specific registration resources and special tax rules, see [Collect tax in a country in the European Union](https://docs.stripe.com/tax/supported-countries/european-union/collect-tax.md).

## When and how to register 

Different rules determine when and how you need to register for VAT, depending on the country your business is located in. After you register with a country, go to [Locations](https://dashboard.stripe.com/tax/locations) to add your registrations to Stripe in the Dashboard to start collecting tax on your transactions. Learn more about the different registration schemes [in our guide](https://stripe.com/guides/introduction-to-eu-vat-and-vat-oss).

See [Thresholds](https://dashboard.stripe.com/tax/thresholds) to get insights about your potential tax registration obligations in each country in the European Union. Stripe also notifies you with email and Dashboard alerts when you need to register to collect tax. Learn more about how the [monitoring tool works](https://docs.stripe.com/tax/monitoring.md).

## Businesses based in the EU 

### Domestic registration 

Domestic registration is the standard VAT registration for businesses selling goods and services within an EU country. Any business can register, regardless of their physical location.

Some EU countries allow businesses to wait to register for VAT until their sales exceed a certain amount (tax registration threshold). Those countries use tax collection thresholds. Businesses below the threshold can apply for special schemes that exempt them from VAT collection obligations. However, other EU countries require all businesses to register, regardless of sales volume. For detailed information, visit the tax administration websites of each country.

You can go to [Locations](https://dashboard.stripe.com/tax/locations) to add your domestic registrations to Stripe in the Dashboard and start collecting tax. Stripe monitors your registration obligations in the EU countries other than the country where your business is based.

If you sell digital services or imported low-value goods exclusively through online marketplaces and the marketplace operator is responsible for collecting tax on these sales, you aren’t required to register for VAT in the countries where your customers are located.

### Small sellers 

If you sell to individuals in other EU countries, you might need to register for VAT in those countries too. However, registration isn’t required if all of the following is true:

- Your total sales across the EU are below 10,000 EUR in a calendar year.
- You sell digital products or physical goods.
- Your sales are to individuals (not businesses) in another EU country.

In this case, the VAT rate of your business’ origin country applies, a rule that Stripe calls the “small seller option”.

When you select the domestic registration option, you’re asked whether your business qualifies as a small seller (based on the conditions above). This option is only available for the country that you set as your [head office](https://docs.stripe.com/tax/set-up.md#head-office).

If you select **Yes**, Stripe tracks your total EU sales against the 10,000 EUR threshold, instead of monitoring individual country thresholds, and notifies you when you exceed it.

After you surpass the threshold, you must collect VAT in your customers’ countries. You can do one of the following:

- Register for VAT in each EU country where you have customers.
- Register for the [Union One Stop Shop (OSS) scheme](https://vat-one-stop-shop.ec.europa.eu/one-stop-shop_en) in your home country.

To reflect this change in Stripe, follow these steps:

1. End your small seller registration in Stripe under the [Locations](https://dashboard.stripe.com/tax/locations) section.
2. Add a new domestic registration for the location where your business is based and select **No** when you’re asked if you’re a small seller.
3. Add any other new domestic or One Stop Shop registrations to start collecting tax in those locations.

### Union One Stop Shop (OSS) 

If you sell goods or services to individuals (and not to businesses), you can register for the Union One Stop Shop (OSS) scheme in the EU country your business is based in. You won’t have to register with each EU country you sell goods or services to. Instead you can register for OSS through your home country VAT website and submit one return for your sales across the EU. You remit all VAT to your local tax authority, who distributes it to the countries where your customers are located.

Learn more about [One-Stop Shop](https://stripe.com/guides/introduction-to-eu-vat-and-vat-oss). Select the country your business is based in [from the dropdown menu](https://docs.stripe.com/tax/supported-countries/european-union/collect-tax.md) if you need help finding the right links.

### Import One Stop Shop (IOSS) 

If you sell physical goods to individuals in the EU, you can register for Import One Stop Shop in the EU country where you’re based. The goods must be imported from outside the EU in packages (consignments) valued at or below 150 EUR. This means you charge your customer VAT at checkout and no VAT is payable when the goods arrive at the border in the EU. After you register, you can collect VAT on your sales of these goods to customers across the EU without having to register in every country. You also only submit one return to the country you’re based in for the sales of these goods. Stripe assumes that goods purchased together are shipped together. If a transaction is over 150 EUR, IOSS won’t apply. In that case, customs charges your customers taxes and customs duties when the goods arrive at the border in the EU.

## Businesses based outside the EU 

If your business is based outside the EU, you might need to register to collect VAT from your first sale in an EU country. There are different VAT registration options for businesses based outside the EU. You are a business based outside the EU if:

- Your head office is based outside of the EU
- You have no fixed establishment in the EU

### Domestic registration 

You can register to collect VAT in each EU country your customers are based in. You might be required to appoint a tax representative, depending on the country you and your customer are located in. If you sell digital services or goods exclusively through online marketplaces and the marketplace operator is responsible for collecting tax on these sales, you’re not required to register for VAT. To see the EU country’s registration resources, go to [Collect tax in a country in the European Union](https://docs.stripe.com/tax/supported-countries/european-union/collect-tax.md).

### Non-Union One Stop Shop (OSS) 

This scheme is for businesses based outside the EU selling services to individuals in the EU. You can choose which EU country you register in. After you register, you can collect VAT on your sales to customers across the EU without having to register in every country. You also only need to submit one return for all your EU sales to the country you registered in. You don’t need to appoint a tax representative to use the OSS non-Union scheme.

### Import One Stop Shop (IOSS) 

If you sell physical goods to individuals in the EU and the goods are imported in packages (consignments) that are valued at or under 150 EUR, you can register for Import One Stop Shop. You choose the EU country in which you register. This means you charge your customer VAT at checkout and no VAT is payable when the goods arrive at the border in the EU. After you register, you can collect VAT on your sales of these goods to customers across the EU without having to register in every country. You also only need to submit one return for all your EU sales to the country you registered in. Businesses based outside the EU normally need to appoint a local intermediary to register for IOSS. Stripe assumes that goods purchased together are shipped together. If a transaction is over 150 EUR, IOSS won’t apply. In that case, customs charges your customers taxes and customs duties when the goods arrive at the border in the EU.

### Union One Stop Shop (OSS) 

Businesses based outside of the EU can use this scheme if they sell physical goods that are located in an EU country and shipped to individuals in other EU countries.

## How we calculate taxes 

Stripe calculates VAT on a transaction using the following pieces of information:

- The location of your business.
- The location where the activity is performed.
- The tax registrations you added to Stripe.
- The location of the customer.
- The type of the product sold (based on the [product tax code](https://docs.stripe.com/tax/tax-codes.md) you assigned to your product).
- The status of the customer (whether or not they’re a VAT-registered business).

## Sales of services 

When your business is located in the same country as your customer, Stripe calculates VAT by applying that country’s tax rates. When you and your customer are in different countries (cross-border sales), there are more complicated rules that apply. These rules determine where the services are considered to be delivered and which country is entitled to collect the tax. Here’s a summary of how Stripe applies tax on sales of services:

- **Digital goods or electronically supplied services**: Generally taxable in the customer’s country. For cross-border sales of digital services within the EU, Stripe Tax prioritizes a [single address](https://docs.stripe.com/tax/customer-locations.md#address-hierarchy) as the customer’s location when calculating tax instead of comparing two pieces of non-conflicting evidence. However, we store and retain all location evidence used in the transaction on the Customer object. If you indicated your business is a [small seller](https://docs.stripe.com/tax/supported-countries/european-union.md#eu-businesses-domestic-registration-small-sellers), the VAT of the country your business is based in applies.

- **Services related to immovable property**: Taxable in the country where the property is located. Stripe assumes that the property is located in the customer’s country.

- **Services involving work on movable property**: Taxable in the customer’s country as Stripe assumes that the work is performed in the customer’s country.

- **Services that can be delivered remotely**: Taxable in the customer’s country when they’re provided to individuals outside the European Union or other businesses. When they’re provided to individuals in other EU countries, they’re taxable in the seller’s country.

- **Services related to admission to events and other venues**: Taxable in the country where the venue or the event is located.

- **Other services**: Taxable in the country your business is based in when provided to individuals. Taxable in the customer’s country when provided to other businesses. These rules apply if you select [product tax code](https://docs.stripe.com/tax/tax-codes.md) `txcd_20030000` General - Services.

### Reverse charge

In some cases, when you sell services to a VAT-registered business in another EU country, the customer is responsible for calculating and remitting the VAT. Those transactions are called *reverse charge* (A reverse charge is a transaction where the responsibility for calculating and remitting tax shifts from the seller to the buyer). Your business must provide an invoice that specifies the reverse charge instead of including a tax amount.

If your customer is eligible for a reverse charge and provides their European VAT number in Stripe, we treat their transactions as a reverse charge. In that case, we don’t calculate tax for them. If your customer provides a domestic tax identification number, reverse charge doesn’t apply. The transaction is treated as a business-to-consumer (B2C) sale, and VAT rules for B2C transactions are followed. For information about which tax IDs Stripe validates, see [customer tax IDs](https://docs.stripe.com/invoicing/customer/tax-ids.md). You can enforce reverse charge as an override for a customer in the Dashboard or using the API, even if you haven’t collected a tax ID. When set, reverse charge applies regardless of jurisdiction or other conditions.

Stripe doesn’t support the following types of reverse charge:

- **Domestic reverse charge**: In some EU countries, a reverse charge can apply to the sale of some goods and services between businesses in that country. Stripe supports reverse charge only for cross-border sales, not for sales within the same country.

- **Cross-border conditions**: Some EU countries have conditions under which types of services are eligible for reverse charge. For example, a country can require you to have a domestic registration. Stripe assumes that all services sold to customers with a business tax ID are eligible for reverse charge.

## Sales of physical goods 

When your business is located in the same country as your customer and the goods are shipped within that country, Stripe calculates tax by applying that country’s tax rates.

When the goods are shipped to a customer in a different EU country to your business, Stripe calculates the tax based on the type of customer. Different rules apply depending on if your customer is an individual or a VAT registered business.

- **Sales to an individual**: if the sales are to an individual and your business arranges the delivery (transport), then the goods are taxed using the rules of the country your customer is based in. The exception is if you’re an EU-based business and have indicated your business is a [small seller](https://docs.stripe.com/tax/supported-countries/european-union.md#eu-businesses-domestic-registration-small-sellers) in Stripe. The tax of the country your business is based in applies instead.

- **Sales to a VAT registered business**: the sales are taxable in the country your business is based in. Stripe applies the zero rate if the customer provides their VAT ID number. If you sell to a business in another EU country and your customer doesn’t provide a valid VAT ID number, Stripe processes these sales in the same way it processes a sale to an individual.

### Cross-border sales of goods from outside the EU to an EU country 

When goods are shipped into the EU from abroad, Stripe treats the sale as an export and applies the [zero rate](https://docs.stripe.com/tax/zero-tax.md). You can instead calculate tax on cross-border sales of goods into the EU through the [tax registration settings](https://docs.stripe.com/tax/registering.md#track-your-registrations-in-the-tax-dashboard). Generally, businesses need to collect tax on these sales if they act as the importer for customs purposes. If goods are imported in the customer’s name, the sale is considered to occur outside the EU, and no EU VAT is due.

With an [IOSS registration](https://docs.stripe.com/tax/supported-countries/european-union.md#eu-businesses-ioss), Stripe calculates tax on imported low-value goods shipped into the EU in packages valued at up to 150 EUR. This applies regardless of your choice to calculate tax on cross-border sales of goods into the EU.

Cross-border sales of goods into the EU might also be subject to import taxes and customs duties in the EU, which Stripe doesn’t calculate.

## Marketplace tax liability 

The EU uses the term “deemed sellers” to refer to marketplace operators that might have tax collection obligations. To qualify as a deemed seller, the business must set terms or conditions for the sale, process or enable customer payments, or handle ordering or delivery of the product. A business isn’t considered a deemed seller if it only processes payments, lists or advertises goods, or redirects customers to other websites or apps without further involvement in the sale.

The tax collection obligation for marketplace operators usually applies to:

- Sales of digital services.
- Sales of goods by non-EU sellers to EU individuals, if the goods are located in the EU at the point of sale.
- Sales of goods to EU individuals, where the goods are imported into the EU in packages valued at 150 EUR or less.

Marketplace operators facilitating other types of sales might be required to collect VAT on these sales based on other indicators and contractual arrangements.

A marketplace operator that collects VAT on a sale is treated as if it were buying the product from the business and selling it to the customer. This only applies for VAT purposes and doesn’t change the commercial position where the title to the product passes from the seller to the customer.

## Report and file your taxes

Stripe provides itemized and summarized exports of your completed tax transactions. To download the exports:

1. Go to the [Tax](https://dashboard.stripe.com/tax) page in the Dashboard.
2. Select **Quick actions** > **Export transactions**.

For the remaining steps, see [Itemized and summarized exports](https://docs.stripe.com/tax/reports.md#accessing-exports).

To export transactions for one country, including a country in your One Stop Shop (OSS) registration, select that country in **Select a location**. To decide which export to use, see [Choose a report](https://docs.stripe.com/tax/reports/choosing-a-report.md).

The way you file tax returns and pay (remit) your taxes depend on which types of registrations you have:

- **Domestic registration**: You file your tax returns in each country you have a registration. Some EU countries might require you to appoint a local tax representative to do this if you’re not based in the EU.

- **One Stop Shop**: You file your tax returns for all your eligible sales across the EU with the country you have a One Stop Shop registration in. If you use different OSS schemes, you need to submit a separate return for each scheme. Learn more about [One-Stop Shop](https://stripe.com/guides/introduction-to-eu-vat-and-vat-oss#4-file-vat-returns).

To see your country’s registration resources, go to [Collect tax in a country in the European Union](https://docs.stripe.com/tax/supported-countries/european-union/collect-tax.md).

Stripe Tax offers automated filing of non-Union One Stop Shop (OSS) VAT returns in Ireland for eligible businesses. We also have filing partners such as Taxually, Marosa, and Hands-off Sales Tax (HOST) to help automate your tax filing in supported locations. These partners automatically sync your tax transaction data in real time, eliminating the need for manual data entry or file transfers. Learn more about [tax filing](https://docs.stripe.com/tax/filing.md).

## See also

- [Introduction to EU VAT and European VAT OSS](https://stripe.com/guides/introduction-to-eu-vat-and-vat-oss)
- [Navigate the VAT registration process in Europe](https://stripe.com/guides/tax-registration-process-europe)
