<!-- Source URL: https://docs.stripe.com/issuing/purchases/enriched-merchant-data -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Enriched merchant data

Use comprehensive merchant data to understand your customers' spending patterns to stop fraud.

Enriched merchant data refers to the comprehensive information Stripe provides on card transactions, and uses a database of merchant data in the US. It’s available for Stripe Issuing users in the US.

## Use cases 

You can use enriched merchant data to:

- **Improve fraud prevention**: The data Stripe uses can improve fraud detection by providing detailed merchant information and transaction activity.
  - **Use counterparty IDs in fraud detection models**: The unique counterparty ID associated with businesses helps track spending patterns and identify anomalies across multiple locations. You can integrate this data into both rule-based algorithms and ML-based fraud models.
  - **Restrict cards based on business location**: Apply precise geospatial data to restrict transactions to specific locations and to reduce card misuse or fraudulent activities.
  - **Improve authorization logic**: Access to enriched information provides additional context during transaction evaluations, rather than only relying on generic merchant category codes. This reduces the likelihood of declines because of insufficient or incorrect information.
- **Provide personalized notifications and spending alerts**: For example, instead of a generic alert such as “You made a purchase at Powdur,” use location details to send a contextual notification such as “You made a purchase at Powdur on Frederick Avenue in Brothers, OR.”
- **Gain insights into customer preferences**: Gain insights into customer behavior among various segments and spending patterns. This can enable personalized services, such as tailored cash-back offers for frequent suppliers, using counterparty IDs rather than manually consolidating information across multiple merchant IDs.

## Access enriched merchant data 

Stripe sends [events](https://docs.stripe.com/api/events.md) for each authorization attempt and enriches the data. You don’t need to perform additional steps to access enriched transaction details. You can create detailed authorization rules using the [enriched_merchant_data](https://docs.stripe.com/api/issuing/authorizations/object.md#issuing_authorization_object-enriched_merchant_data) property of the `Authorization` object.

- **Counterparty ID**: Every matched counterparty has a counterparty ID that remains consistent across transactions, regardless of location. If no ID is returned, it indicates no counterparty match in the merchant database, and Stripe won’t enrich the data.
- **Location details**: Each counterparty object includes precise geographic data (latitude and longitude). Each location (such as a specific store name) is assigned a unique location ID. This allows issuers on Stripe to take advantage of geospatial signals in transaction decision making. For example, a fleet card (truckers’ gas card) startup might use latitude and longitude to determine whether the particular gas station is on a driver’s route to prevent unauthorized use or fraud (in this case, fuel theft).
- **Industry**: The primary industry of the counterparty fits into a hierarchical classification system. For example, the industry for a department store is `Retail`, and their sub-industry is `General Goods (Department Stores)`.
- **Website and phone number**: Most businesses have an associated website and phone number. Stripe provides these fields in the enriched merchant data, but you also can retrieve them from the transaction in the `merchantName` or `city` fields.

Discrepancies can arise between enriched merchant data and data from card networks (such as Visa). If this happens, check timestamps and other relevant fields. Doing so helps identify the sources of discrepancy and you can fall back on the network data when the enriched merchant data isn’t accurate or present.

You can receive enriched merchant data for [issuing_authorization.request](https://docs.stripe.com/api/events/types.md#event_types-issuing_authorization.request), [issuing_authorization.created](https://docs.stripe.com/api/events/types.md#event_types-issuing_authorization.created), and [issuing_authorization.updated](https://docs.stripe.com/api/events/types.md#event_types-issuing_authorization.updated) events. We provide sample data in sandbox requests.

We provide enriched data when available, but it might not always be present. If enriched data is missing, check that your integration is correctly set up to call the Authorizations API and verify that your implementation is listening for authorization events. If you have any questions about the enriched merchant data output, contact [issuing-support@stripe.com](mailto:issuing-support@stripe.com).
