<!-- Source URL: https://docs.stripe.com/use-stripe-apps/oracle/simphony/overview -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe app for Oracle Simphony

Use the app to integrate Stripe Terminal into Oracle Simphony.

The Stripe app for Oracle Simphony allows restaurants that use Oracle Simphony as their point of sale (POS) system to accept in-person payments using Stripe. After you set up and configure the app within your Simphony environment, you can use [Stripe Terminal](https://docs.stripe.com/terminal.md) devices to process in-person payments. All transactions processed through this system link directly to your Stripe account.

## Before you begin

- Create a [Stripe account](https://stripe.com).
- [Order](https://docs.stripe.com/terminal/fleet/order-and-return-readers.md) a supported [internet-connected reader](https://docs.stripe.com/terminal/payments/setup-reader.md#capabilities), or use a *simulated reader* (Stripe Terminal SDKs and server-driven integrations come with a built-in simulated card reader, so you can develop and test your app without connecting to physical hardware. Whether your integration is complete or you're still building it, use the simulated reader to emulate all the Terminal flows in your app) for testing. The app supports Stripe Reader S700/S710 and Verifone readers.
- Set up Stripe Terminal. To learn more about how Stripe Terminal works, see [How Terminal works](https://docs.stripe.com/terminal/overview.md). Then [install](https://docs.stripe.com/use-stripe-apps/oracle/simphony/installation.md) and [configure](https://docs.stripe.com/use-stripe-apps/oracle/simphony/configuration.md) the app.

## Supported Features

The Stripe app for Simphony allows you to perform actions such as:

- Process sales transactions
- Issue refunds
- Void or reverse transactions
- Collect customer information
- Perform incremental authorizations
- Accept payments when you have internet connectivity issues
- Allow customers to pay in their local currencies
- Accept tableside payments

## Pay at Table

The Stripe Payments for Simphony Pay at Table app enables servers at Oracle Simphony restaurants to log in to a Stripe Terminal device, select their open checks, and hand the device to guests to pay, tip, and receive a receipt in one flow. This app is installed separately from the Stripe app for Oracle Simphony as a [Terminal App on Device](https://docs.stripe.com/terminal/features/apps-on-devices/overview.md) and is supported on Stripe S700 and S710 readers.

The Pay at Table app uses Oracle’s STS Gen2 API to:

- Authenticate restaurant staff using their Simphony employee ID
- Retrieve a server’s open checks and their line item details
- Receive push notifications for check and configuration changes

When a guest initiates payment, the Stripe App for Oracle Simphony handles the full payment process, including card-present transactions (dip, tap, and swipe), tip collection, signature capture, and email receipt delivery.

To set up Pay at Table, see [Install the app](https://docs.stripe.com/use-stripe-apps/oracle/simphony/installation.md).

## See also

- [Install the app](https://docs.stripe.com/use-stripe-apps/oracle/simphony/installation.md)
- [Configure the app](https://docs.stripe.com/use-stripe-apps/oracle/simphony/configuration.md)
