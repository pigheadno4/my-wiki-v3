<!-- Source URL: https://docs.stripe.com/treasury/connect/examples/closed-loop-respend-wallet -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Marketplace closed-loop respend wallet

Allow consumer connected accounts to store funds and withdraw to bank accounts.
Available in: US
Contact your Stripe representative for pricing information.

Consumer financial accounts let platforms offer embedded wallet functionality for consumers on Custom Connect. With this integration, you can store funds for consumers, move money into a financial account, and support spending with `stripe_balance`.

Consumer financial accounts are currently available only to supported platforms. Contact your Stripe representative if you want to learn more.

### Get early access to Marketplace closed-loop respend wallet.

Enter your email and we'll be in touch.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/treasury/connect/examples/closed-loop-respend-wallet" \
  -d '{"email": "EMAIL", "preview": "marketplace_respend"}'
```

## FDIC pass-through insurance

USD held in financial accounts (other than indicated accounts) are eligible for [FDIC pass-through deposit insurance](https://www.fdic.gov/financial-institution-employees-guide-deposit-insurance/pass-through-deposit-insurance-coverage) if they meet certain requirements. Funds held in the accounts are eligible only to the extent pass-through insurance is permitted by the rules and regulations of the FDIC, and if the requirements for pass-through insurance are satisfied. The FDIC insurance applies up to 250,000 USD per depositor, per financial institution, for deposits held in the same ownership category. The FDIC’s deposit insurance coverage only protects against the failure of an FDIC-insured depository institution and Stripe isn’t an FDIC-insured depository institution. Funds eligible for FDIC pass-through deposit insurance are held at Fifth Third Bank, N.A., Member FDIC.
