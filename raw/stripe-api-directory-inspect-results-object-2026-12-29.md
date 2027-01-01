<!-- Source URL: https://docs.stripe.com/api/directory/inspect-results/object -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# The StripeDirectoryInspectResult object

## Attributes

- `id` (string)
  Unique identifier for this Stripe Directory entry.

- `object` (string, value is "directory.inspect_result")
  String representing the object type. Always ‘directory.inspect_result’.

- [`agent_integration_actions`](https://docs.stripe.com/api/directory/inspect-results/object.md?query=agent_integration_actions) (array of objects, nullable)
  The next actions available for agents to interact with this merchant.

- `context` (string, nullable)
  Additional context about this merchant entry.

- `description` (string, nullable)
  A text description describing this merchant’s business - including products and services offered.

- `display_name` (string, nullable)
  The display name for this merchant entry.

- `documentation` (array of strings, nullable)
  URLs to this merchant’s documentation files, if any.

- `network_business_profile` (string, nullable)
  The Stripe Profile ID associated with this merchant entry, if any.

- `suggested_payment_mechanisms` (map, nullable)
  The payment mechanisms referenced by this merchant’s next actions, keyed by name.

- `url` (string)
  The URL for this merchant entry.
