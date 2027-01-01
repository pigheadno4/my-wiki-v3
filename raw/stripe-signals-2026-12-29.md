<!-- Source URL: https://docs.stripe.com/signals -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Signals

Identify and evaluate fraud, account abuse, delinquency risk, and grow your business.

Stripe Signals give you access to insights derived from interaction data across the Stripe network. You can incorporate signals into your models, agents, and workflows—whether or not you process payments through Stripe.

## How Stripe Signals work 

Stripe Signals provide access to information about the activity and interactions of your business, and has the following capabilities:

- **Multiprocessor interoperability**: You can receive signals for transactions and events that are processed through Stripe or another payments processor. Integrate Stripe network intelligence by passing in relevant metadata or linking an existing entity.
- **Control over decisions**: Signals behave like inputs to your own models, agents, or workflows. You review the risk scores and explanations, and make decisions based on your business goals.
- **Signal accuracy improvements**: Based on the outcomes you report (for example, payment success, dispute filing, or account legitimacy), Stripe continuously improves the accuracy of the signals you receive.

## Secure transactions 

[Fraudulent payment](https://docs.stripe.com/radar/multiprocessor.md#fraudulent-payment): Identify whether a payment is high risk before it settles. Use this signal to block fraud, flag payments for review, or feed your own risk engine.

[Fraudulent dispute](https://docs.stripe.com/radar/multiprocessor.md#fraudulent-dispute): Identify whether a payment is likely to result in a fraudulent dispute. Use this signal to issue refunds, gather evidence, or adjust your dispute strategy.

[Early fraud warning](https://docs.stripe.com/radar/multiprocessor.md#early-fraud-warning): Identify whether a payment is likely to trigger an early fraud warning from the card network. Use this signal to refund proactively and protect your dispute rate.

[Bot detection](https://docs.stripe.com/radar/multiprocessor.md#bot): Identify whether a payment was likely initiated by a bot or another automated process. Use this signal to flag suspicious automated activity, inform blocking decisions, or feed your own risk engine.

[Card testing](https://docs.stripe.com/radar/multiprocessor.md#card-testing): Identify whether a payment is likely part of a card testing attack. Use this signal to block suspected card testing attempts, flag payments for review, or feed your own risk engine.

[Name verification](https://docs.stripe.com/radar/multiprocessor.md#name-verification): Evaluate whether the cardholder name matches the name inferred from Stripe’s network data. Use this signal alongside other risk indicators to identify suspicious activity and guide blocking decisions.

[Pay-as-you-go abuse (Public preview)](https://docs.stripe.com/radar/pay-as-you-go-abuse.md): Identify subscription customers who are likely to abuse the platform by intentionally not paying their next invoice. Use this signal to review high-risk accounts, issue early invoices, or limit access before losses accrue.

[Fraudulent issuing authorization (Private preview)](https://docs.stripe.com/radar/issuing-authorization-risk-prevention.md): Evaluate in real time whether an issued card authorization is fraudulent. Use this signal to auto-decline suspicious authorizations, trigger step-up verification, or feed your own risk engine.

[Smart Retries (Private preview)](https://docs.stripe.com/billing/revenue-recovery/smart-retries-signal.md): Identify when retrying a failed off-session payment is likely to succeed. Use this signal to retry immediately when recommended and help recover failed payments.

## Understand your customers 

[Account sharing abuse](https://docs.stripe.com/radar/customer-account-evaluations.md#account-sharing-abuse): Identify whether a single user account is being used simultaneously in multiple locations. Use this signal to restrict access or flag the account for review.

[Multi-account abuse](https://docs.stripe.com/radar/customer-account-evaluations.md#multi-account-abuse): Evaluate whether a single fraudulent actor is operating multiple accounts to abuse your service. Use this signal to block duplicate accounts, restrict access, or flag an account for review.

## Understand the businesses on your platform

[Fraudulent merchant](https://docs.stripe.com/radar/fraudulent-merchant.md): Identify whether a new or existing account poses a fraud risk. Use this signal to flag suspicious accounts for review, restrict payouts, or automate your trust decisions.

[Fraudulent website](https://docs.stripe.com/radar/fraudulent-website.md): Evaluate whether a website belonging to a business contains suspicious or misleading content. Use this signal to automate onboarding verifications, flag accounts for manual review, or improve your own risk scoring.

[Merchant delinquency risk (Private preview)](https://docs.stripe.com/radar/merchant-delinquency-risk.md): Identify which accounts are at risk of carrying a negative balance for more than 90 days. Use this signal to proactively adjust payout schedules, require reserves, or flag an account for review.

[Payment delinquency exposure (Private preview)](https://docs.stripe.com/radar/payment-delinquency-exposure.md): Estimate the dollar amount at risk from disputes and refunds if a connected account becomes delinquent. Use this signal to prioritize account reviews, size reserves appropriately, or determine the appropriate account intervention.

## Grow your business

[User affinity (Private preview)](https://docs.stripe.com/signals/growth-signals/user-affinity.md): Estimates how favorably a US-based Link customer views your products and services.

[User buyer classification (Private preview)](https://docs.stripe.com/signals/growth-signals/user-buyer-classification.md): Estimates the likelihood that a customer is purchasing on behalf of a business.
