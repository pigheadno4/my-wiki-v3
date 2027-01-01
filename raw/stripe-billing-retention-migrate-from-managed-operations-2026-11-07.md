<!-- Source URL: https://docs.stripe.com/billing/retention/migrate-from-managed-operations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Migrate from Managed Operations to retention rules

Move your Managed Operations benefits messages, cancellation surveys, and retention offers to product loss messages, customer portal settings, and retention rules.

We’re deprecating Managed Operations retention settings on January 1, 2027. Before that date, migrate your benefits messages, cancellation surveys, and retention discount offers to product loss messages, customer portal settings, and [retention rules](https://docs.stripe.com/billing/retention/rules.md).

### Request access to join the retention rules preview

Enter your email and we'll contact you.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/billing/retention/migrate-from-managed-operations" \
  -d '{"email": "EMAIL", "preview": "billing_retention_rules_preview"}'
```
