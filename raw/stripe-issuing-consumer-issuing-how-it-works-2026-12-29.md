<!-- Source URL: https://docs.stripe.com/issuing/consumer-issuing/how-it-works -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Consumer Credit Issuing works

Learn about the features and APIs you need to create, launch, and manage a credit program for your customers.

> Consumer Credit Issuing is in [private preview](https://docs.stripe.com/release-phases.md) and is only available in the United States. To join the waitlist, [submit your email](https://docs.stripe.com/issuing/consumer-issuing.md#request-access).

Use Consumer Credit Issuing and a bank partner to create, launch, and manage a credit program for your consumers (often referred to as cardholders).

Integrate with the Stripe public APIs to build an integration that enables you to:

|  |
| **Manage a credit program with BIN sponsorship** | Stripe uses [BIN sponsorship](https://docs.stripe.com/issuing/customize-your-program.md#bin-setup) to let you work with [card networks](https://docs.stripe.com/payments/cards.md#online-card-brand-capabilities) without needing your own sponsor bank or bank charter.  Collaborate with our sponsor banks (such as Celtic Bank) to define product terms such as credit limits, APRs, grace periods, fee schedules, and interest accrual terms.  Customize the way your credit program operates, such as determining how your consumers can earn rewards. For example, you can provide access to a credit card that offers 5% cash back on every transaction. |
| **Partner with card networks such as Visa or Mastercard** | Stripe payment processing directly integrates with Visa and Mastercard. This means you can work with a bank partner to issue cards for Visa and Mastercard depending on your location. |
| **Use the Stripe credit ledger** | Stripe provides a credit ledger that serves as a system of record for tracking consumer account balances over time. It maintains a detailed log of all financial activity (such as purchases, payments, interest charges, fees, and adjustments) and applies your program’s rules when calculating interest or allocating payments. The credit ledger is your primary reference for consumer account data. |

## Prerequisites

Before you can use Consumer Credit Issuing, you must have the following:

- **Capital**: You’ll need to bring your own capital or work with a capital provider to purchase the balances of your consumers.
- **Underwriting rules**: Additionally, you must have your own underwriting rules. Stripe can provide the underwriting engine to ingest your predefined rules to make approval or denial decisions subject to the issuing bank’s credit policy.

For eligible programs, [Managed Support](https://docs.stripe.com/managed-support.md) can include a service that helps applicants clear a fraud alert before opening a new line of credit.

## Stripe consumer credit program

Use Consumer Credit Issuing to define:

- **Revolving lines of credit for consumers**: Give consumers access to funds up to a predetermined credit limit, with a minimum payment required each billing cycle.
- **Annual percentage rates (APRs)**: The annual rate charged on a cardholder’s balance, or earned through an investment.
- **Consumer fees**: Charges consumers can incur for activities such as annual membership or late payment.
- **Program benefits**: Additional perks a cardholder can earn and redeem, such as purchase protection.
- **Program rules and policies**: Guidelines that govern how your card program operates, including the standards and obligations of both you and the consumer.
- **Consumer rewards**: Incentives for cardholders such as points, miles, or cash back, redeemable to reduce the cardholder’s balance.

## Stripe APIs

Launching a bank-sponsored credit card program using Stripe involves several stages, with each stage requiring integration with Stripe public APIs.

These are the stages:

| Stage | Description |
| --- | --- |
| **Onboard consumers** | Create the user interface to onboard consumers to your bank-sponsored credit program, and use Stripe’s public APIs to collect KYC data. |
| **Confirm the consumer acceptance** | Confirm and notify the acceptance of a credit application to the applicable consumer. |
| **Save payment methods** | Create a [cardholder object](https://docs.stripe.com/api/issuing/cardholders/object.md) and a [SetupIntent object](https://docs.stripe.com/api/setup_intents/create.md) to save the payment methods of consumers without collecting immediate payment. |
| **Issue cards** | After a consumer successfully onboards, and you’ve created a `Cardholder` object (to save payment methods for future use), issue physical or virtual cards. Physical cards require different APIs to provide shipment tracking details and enable card activation for the consumer. |
| **Authorize payments** | Integrate with Stripe authorization webhooks to approve or deny authorizations for payments based on your own logic. |
| **Manage money movement** | Set up money movement between balances representing Stripe, the consumer, and your business–such as wiring funds to a consumer’s Stripe account balance. |
| **Set up transactions history** | Enable your consumers to view their transaction history for an applicable credit period. |
| **Provide statements** | Provide statements for your consumers to track their credit balance. |
| **Use the Credit ledger** | Monitor each consumer’s balance and their rewards using the credit ledger maintained by Stripe. |
| **Stripe data reports** | Integrate with [Stripe Reports](https://docs.stripe.com/stripe-reports.md) to view insights about your business. |

To learn more about these APIs, contact your Stripe account manager.
