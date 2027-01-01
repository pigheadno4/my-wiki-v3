---
title: "Stripe Customer Email Domain"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/account/email-domain"
raw_files:
  - "stripe-get-started-account-email-domain-2026-11-07.md"
tags: [stripe, email, dns, dashboard]
---

## November 2026 Stripe customer email domain setup

Stripe uses `stripe.com` by default for customer invoices, receipts and failed-payment notices. The guide’s overview says to add a domain in Customer email settings, verify it and set it as sender. The detailed sending section identifies the **Verified** badge and says sending then uses the domain. It does not show a separate selector. Send a test email from the overflow menu.

### DNS and fallback

Publish the Dashboard-provided proof-of-ownership TXT record, the Mail From CNAME for SPF and the DKIM CNAME records. On Cloudflare, keep the provided records unproxied. Confirmation can take up to 72 hours. If verification stalls, check for typos, existing records at the same CNAME names, duplicate domain suffixes and unpublished records.

Keep the records while using the domain. Stripe rechecks them, notifies you of invalid or missing records and says it uses `stripe.com` if the problem is not corrected within 48 hours, until resolution. The guide requires a `_dmarc` TXT policy with `v=DMARC1` and a `p` policy of `none`, `quarantine` or `reject`. `rua` is optional for aggregate reporting. Strict SPF alignment `aspf=s` is unsupported. Check existing mail configuration before changing its DMARC policy.

### Sender and reply addresses

Supported usernames include `billing`, `card-expiring`, `failed-payments`, `invoice`, `invoice+statements`, `receipts`, `support`, `support+express`, `trial-ending` and `upcoming-invoice`. Replies go to the support email in public business information.

Verify each new sending domain. You can switch back to `stripe.com`. To remove an unused domain, remove it in Customer email settings before deleting its unused DNS records. When using the same domain on multiple Stripe accounts, create one ownership TXT record per account or, if the DNS provider does not support separate records, one TXT record with one account per line.

- [[source-stripe-issuing-consumer-issuing-email-configuration]] — November 2026 Consumer Credit Issuing email and No-reply configuration. See the product guide for its separate reply-address scope.

## Related Pages

- [[stripe]]
- [[source-stripe-email-receipts#Checkout Sessions Path]]
- [[source-stripe-billing-revenue-recovery-customer-emails#Notifications and audiences]]
- [[source-stripe-connect-account-emails-config#November 2026 Connect account emails]]
- [[source-stripe-get-started-account-branding#November 2026 Stripe account branding]]

## Raw Sources

- [[raw/stripe-get-started-account-email-domain-2026-11-07|November 2026 capture]]
