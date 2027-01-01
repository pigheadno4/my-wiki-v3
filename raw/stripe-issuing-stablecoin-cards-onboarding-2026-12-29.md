<!-- Source URL: https://docs.stripe.com/issuing/stablecoin-cards/onboarding -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Onboard and launch a stablecoin-backed card program

Learn the onboarding steps, timeline, and launch requirements for a stablecoin-backed card program.

Launching a stablecoin-backed card program requires approval from Stripe, the sponsor bank, and the card network. A dedicated Stripe implementation expert guides you through these requirements and helps you launch. You can build your integration while completing onboarding.

## Get access

To start onboarding, [contact Stripe sales](https://stripe.com/contact/embedded-finance). After you sign the program addendum, Stripe schedules a kickoff meeting and sets up your sandbox and Bridge developer account.

## Onboarding flows

Stripe offers two onboarding flows for different program configurations:

- **Managed**: Go live in 4 weeks rather than 2-3 months with a simpler implementation using Stripe-managed products and preapproved UX flows.
- **Bespoke**: Customize your program with custom branding and design, owning and maintaining the core card activities yourself.

Managed onboarding is best if you want a simpler approval process and a quicker time to launch. Bespoke onboarding is designed for enterprise companies wanting a customized card program. Your Stripe sales contact can help you choose an onboarding flow.

## Onboarding timeline

Onboarding has three stages:

| Stage | Cardholders | Typical timing |
| --- | --- | --- |
| Kickoff | None. You build and test in a sandbox. | After you sign the program addendum |
| Production testing | Up to 10 internal employees with 50 USD lifetime limits | About 2 weeks after contract signature |
| Launch | External customers, with no limit | Managed: 4 weeks after contract signatureBespoke: 8-12 weeks after contract signature |

After kickoff, you receive a project board that lists the documents your program requires and their deadlines for your launch date. Upload each document to the board so that Stripe and its partners can review it and approve your launch.

## Launch requirements

Before you launch to external customers, make sure your program meets these requirements:

- **Integration**: Your integration creates customers, cardholders, and cards, and handles [authorization and webhook events](https://docs.stripe.com/issuing/stablecoin-cards/authorizations.md). You’ve tested it in a [sandbox](https://docs.stripe.com/issuing/stablecoin-cards/testing.md) and with internal employees in production.
- **Cardholder terms**: You present the issuing bank’s cardholder terms to each cardholder and record their acceptance.
- **Statements**: You provide cardholders with [statements](https://docs.stripe.com/issuing/stablecoin-cards/manage.md#statements) at least monthly.
- **Support**: You provide [cardholder support](https://docs.stripe.com/issuing/stablecoin-cards/manage.md#support) as card network rules require, or you use [Managed Support](https://docs.stripe.com/managed-support.md).
- **Complaints**: You have a process to receive, resolve, and report [complaints](https://docs.stripe.com/issuing/stablecoin-cards/manage.md#complaints) each month.
- **Marketing**: Stripe and its bank partners approve your marketing materials before you publish them. Your materials follow the Issuing [marketing guidelines](https://docs.stripe.com/issuing/commercial-compliance.md) and the additional guidelines for stablecoin-backed cards that Stripe shares during onboarding.
