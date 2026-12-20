<!-- Source URL: https://docs.stripe.com/payments/3d-secure/data-only -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Data Only

Improve authorization rates by sharing transaction data with issuers through 3D Secure without requiring cardholder authentication.

Data Only is an optimization available to [Authorization Boost](https://stripe.com/authorization-boost) merchants. It uses 3D Secure (3DS) infrastructure to share transaction and cardholder data with issuing banks without presenting a challenge to the cardholder. The issuer uses this additional signal to make better authorization decisions, which can increase approval rates. For IC+ merchants, Data Only can also reduce costs.

Data Only is also referred to as Data Share Only (DSO) in the EMVCo 3D Secure specification.

## Availability

Data Only is available only to Authorization Boost merchants. Contact your Stripe representative to learn more about enabling it for your account.

## Understand Data Only

In a Data Only flow, Stripe sends an authentication request through the 3DS protocol with data about the transaction and cardholder. Unlike standard 3DS authentication:

- A challenge isn’t possible in data share mode, so the cardholder isn’t asked to authenticate.
- Liability generally doesn’t shift to the issuer.

The issuer receives the data and uses it as additional context when deciding whether to approve the subsequent authorization request. This frictionless process is invisible to the cardholder and requires no action from your integration.

Stripe’s AI model determines when a Data Only flow is likely to improve authorization outcomes and applies it automatically for eligible transactions.

When Stripe performs Data Only on a transaction, you can see it in your [Transactions dashboard](https://dashboard.stripe.com/payments) recent activity as “Data Only 3D Secure authentication was performed.”

## Digital Commerce Authentication Program (DCAP) 

Digital Commerce Authentication Program (DCAP) is Visa’s framework for card-not-present transactions that sends additional cardholder data during authentication to the issuer. DCAP requires specific data fields that vary by region, including:

- Cardholder IP address
- Device ID, except in Europe
- Billing address
- Email address
- Phone number, except in the US

For IC+ merchants, DCAP can provide interchange benefits in certain regions and reduce costs. In the United States and Canada, Visa has introduced specific interchange programs for transactions that qualify for DCAP, with additional benefits when DCAP is combined with network tokens.

For transactions to qualify for DCAP, provide all required data fields for the transaction’s region. These fields can include the billing address, email address, and phone number. Providing these fields on more transactions increases your DCAP coverage. Stripe automatically captures the device ID and IP address.

For eligible Authorization Boost transactions, Stripe submits the available data using Data Only during authentication when its models predict that DCAP will reduce net costs while maintaining or improving authorization performance.

## View Data Only in the Dashboard

When Stripe applies a Data Only optimization to a transaction, you can see it in the payment timeline on the transaction details page. The timeline shows “Data Only 3D Secure authentication was performed.” to indicate that Stripe shared data with the issuing bank to help with the authorization decision.

## View Data Only in the API

Starting with API version `2026-09-30.endive`, a [Charge’s 3D Secure result](https://docs.stripe.com/api/charges/object.md?api-version=2026-09-30.endive#charge_object-payment_method_details-card-three_d_secure-result) is `data_share_only` when Stripe performs Data Only 3DS. You can find this value at `payment_method_details.card.three_d_secure.result`. This change applies only to Data Only transactions after September 30, 2026. Previously, `three_d_secure` was `null` for both Data Only transactions and charges without 3DS.

Charge events, including `charge.succeeded` and `charge.captured`, also include `three_d_secure` for Data Only transactions.

See the [Data Share Only API changelog](https://docs.stripe.com/changelog/endive/2026-09-30/data-share-only.md) for details.
