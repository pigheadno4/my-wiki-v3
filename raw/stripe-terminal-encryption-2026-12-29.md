<!-- Source URL: https://docs.stripe.com/terminal/encryption -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Encryption

Learn how Terminal encrypts payment data.

Businesses using Terminal for in-person payments can choose between two levels of encryption. All payments using Terminal are securely encrypted using end-to-end encryption (E2EE) by default. Businesses in certain industries, such as healthcare and education, can also use the PCI-audited point-to-point encryption (P2PE) solution from Stripe.

P2PE standards, which are developed by the PCI Council, add an additional decryption step through hardware security modules (HSM) before Stripe sends payment data to card networks. Our P2PE solution simplifies PCI compliance and reduces PCI audit scope and audit costs. It’s validated by a third party, ensuring compliance with PCI P2PE standards, and doesn’t require any additional integration to get started.

Stripe P2PE is an optional paid feature. See [Terminal pricing](https://stripe.com/pricing#terminal) for more information. To use P2PE, [check your eligibility and enable the feature](https://docs.stripe.com/terminal/encryption/p2pe.md).

If you’ve enabled P2PE, consult the [P2PE Instruction Manual (PIM)](https://docs.stripecdn.com/Stripe_PCI-P2PE-PIM_v2.4.pdf) for detailed guidance. This manual provides instructions on how to properly implement our validated P2PE solution.
