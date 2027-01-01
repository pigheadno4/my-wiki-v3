<!-- Source URL: https://docs.stripe.com/managed-support -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Managed Support

Provide card and account holder support for your Stripe Issuing or Treasury program.

Managed Support lets Stripe run support operations for your Issuing or Treasury program on your behalf. Stripe maintains the support tooling and handles the workflows in your agreed upon service scope, including fielding phone calls about disputes, complaints, and errors. Your team handles platform-specific questions and decisions outside that scope.

Cardholders and account holders call the approved support number and authenticate before an agent accesses their information. Stripe resolves support requests, coordinates investigations, and redirects unrelated questions to your support team.

## Availability 

Managed Support provides consumer-facing support service for US businesses in English and Spanish for your Issuing and Treasury products.

Stablecoin-backed card programs can also support international cardholders, subject to program and regional availability. Contact your Stripe account team to confirm eligibility for your location and issuer arrangement.

[Contact sales](https://stripe.com/contact/sales) to discuss eligibility, scope, availability, and launch requirements.

### Requirements and options

Stripe works with select design partners on refinements of the service. The following table summarizes program requirements and support models. Availability of alternatives depends on your approved scope.

| Program | Managed Support requirement | Default model and coverage | Alternatives | Release phase |
| --- | --- | --- | --- | --- |
| [Consumer credit cards](https://docs.stripe.com/managed-support/programs.md#consumer-credit-and-debit-cards) | Full-service support required unless Stripe approves an exemption. | Branded, full-service support. | Discuss any exemption with your account team before launch. | Public preview |
| [Consumer debit cards](https://docs.stripe.com/managed-support/programs.md#consumer-credit-and-debit-cards) | Regulated support required. Full-service support recommended for US programs. | Broad card servicing under the agreed upon program scope. | Regulated-only coverage when your team retains other servicing. Branding depends on eligibility. | Public preview |
| [Stablecoin-backed cards](https://docs.stripe.com/managed-support/programs.md#stablecoin-backed-cards) | Managed Support required. | Unbranded, full-service support. | Regulated-only coverage if you retain your support operation, or branded support for eligible programs. | Public preview |
| [Treasury consumer wallets](https://docs.stripe.com/managed-support/programs.md#treasury-consumer-wallets) | Regulated support required. | Unbranded, regulated-only support. | Branded support on request for eligible programs. Agree on any broader servicing separately. | Public preview |

Outside the US, confirm whether Stripe requires full-service support for your consumer debit or Treasury program. Don’t assume a US support arrangement applies to another region.

### Exemptions

Stripe might consider exempting your platform if:

- You have an existing audited consumer support operation.
- Your core offering depends on specialized customer service.
- You own the financial account ledger and money movement.

## Support models 

Use the following table to compare the setup and operation of available support models.

| Attribute | Branded Support | Unbranded Support |
| --- | --- | --- |
| Representation | Support agents represent your platform according to your business specifications. | Agents use a generic service identity and standard procedures. They don’t represent your brand or answer questions about your platform-specific policies. |
| Minimum representation | 30,000 projected card or account holders. | None |
| Identity and communications | Your brand, approved IVR scripts, and customized communications. | Generic service identity, standard IVR scripts, and standard communications. |
| Agent preparation | Program-specific training, approved procedures, and access to your customer-facing application for training. | Standard product training and procedures without platform-specific customization. |
| Support number | Dedicated platform number. | Dedicated platform number for financial accounts and consumer wallets. Shared product-line numbers for stablecoin-backed cards. |
| Program management | Dedicated operations manager and agreed upon escalation channels. | Standard operational reporting and agreed upon escalation contacts. |

## Support workflows and optional services 

Your program profile and service scope determine which workflows Stripe handles. Full-service support covers the core card or wallet financial product, not every question a customer might have about your business.

### Regulated workflows

Stripe handles regulated workflows for managed programs, including:

- **Disputes**: Intake and investigation of eligible unauthorized transactions and other transaction disputes, including account takeover reports.
- **Errors**: Intake and resolution of eligible billing, statement, and transaction-record errors.
- **Complaints**: Intake, documentation, resolution or escalation, and applicable reporting for complaints about the financial product or its servicing.

Stripe manages required communications, network or bank coordination, provisional credit where applicable, decisions, and outcome notifications according to your [card and wallet dispute intake requirements](https://docs.stripe.com/managed-support/set-up.md#regulated-workflows) configuration.

Stripe maintains compliance for managed programs. You must still complete your platform’s agreed upon integration, disclosure, routing, and operational [requirements](https://docs.stripe.com/treasury/connect/compliance.md). This model doesn’t transfer responsibility for unrelated products or apply to unmanaged commercial programs.

### Other financial product workflows

Full-service support can also include:

- Product questions, balances, activity, and statements.
- Declines and fraud challenges.
- Card activation, freezing, lost or stolen card reports, and replacements.
- Account changes, closure, and supported money movement inquiries.
- Digital wallet and tokenized-card support, where applicable.

### Clear fraud alerts for consumer credit 

For eligible consumer credit programs, Managed Support can include a separately scoped service to help applicants complete verification to clear a fraud alert before opening a line of credit. Stripe configures identity verification, outreach, and handoffs with your application and underwriting workflow.

## Onboarding workflow 

During onboarding, you and Stripe agree on channels, live support hours, holiday coverage, and launch requirements. You configure phone routing, authentication, agent access, and communications during [setup](https://docs.stripe.com/managed-support/set-up.md), then test before launch.

### Choose an authentication model and customize your IVR

Authentication depends on your product and available account holder information. Review the [authentication requirements](https://docs.stripe.com/managed-support/set-up.md#authentication) and your [program profile](https://docs.stripe.com/managed-support/programs.md) before building your customer-facing interface. Branded programs can also customize IVR scripts.

### Reporting and quality monitoring 

Agree on reporting cadence, delivery, and escalation contacts. Reports can include call volume, case categories, complaint and dispute trends, resolution metrics, and service performance. Stripe can provide support history for urgent investigations, subject to privacy and access controls. Direct access to Stripe’s internal case system isn’t part of the standard offering.

Stripe evaluates interactions against internal quality standards and reviews dispute investigations against applicable procedures. Confirm which quality metrics and customer satisfaction measurements are available for your program and its operating volume.

## See also

- [Customer support for Issuing and Treasury for platforms](https://docs.stripe.com/issuing/customer-support.md)
- [Issuing onboarding overview](https://docs.stripe.com/issuing/onboarding-overview.md)
