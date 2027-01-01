---
title: "Stripe — Agentic payment detection"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-agentic-commerce]
canonical_url: "https://docs.stripe.com/agentic-commerce/concepts/agent-identification"
raw_files:
  - "stripe-agentic-commerce-concepts-agent-identification-2026-12-29.md"
---

## December 29, 2026 · Agentic payment detection

Stripe detects agent-initiated payments using payment credentials, browser signals and identity presented by the agent. Businesses can use Radar’s `is_agent_initiated` attribute to allow, review or block detected payments according to their policies.

- Accept shared payment tokens or use Stripe agentic checkout to identify agents through payment credentials even without a browser. Other credential examples include cards issued to agents and agentic network tokens.
- Browser signals apply only where Stripe.js or Radar.js runs in a supported Stripe UI. For a custom checkout without Stripe.js, use Radar.js to collect Radar Sessions.
- Agent-presented identity is the strongest signal. Agents can sign requests or present identity credentials. The request recipient can check that identity, and Stripe is sometimes the recipient.

Evidence — [[raw/stripe-agentic-commerce-concepts-agent-identification-2026-12-29|Agentic payment detection, December 29]] · December 29, 2026 capture, lines 9–11 for detection and Radar rules, 13–19 for integration choices, 23–31 for payment credentials, 33–43 for browser signal coverage and 45–47 for agent-presented identity.

## Related

[[stripe]] · [[stripe-agentic-commerce]]

## Raw Sources

- [[raw/stripe-agentic-commerce-concepts-agent-identification-2026-12-29|December 29, 2026 · Agentic payment detection]]

