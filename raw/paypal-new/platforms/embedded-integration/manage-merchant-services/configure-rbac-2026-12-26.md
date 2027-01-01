<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/manage-merchant-services/configure-rbac.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Configure role-based access control for embedded integration
description: Set component-level permissions for your merchants' experiences
  across six functional areas.
---

# Configure role-based access control for embedded integration (/platforms/embedded-integration/manage-merchant-services/configure-rbac)



Use PayPal's role-based access control (RBAC) system to set permissions for individual components in your merchants' experiences. RBAC goes beyond page-level access control. You define roles with their own permissions across 6 functional areas:

* Transaction management
* Reporting
* Analytics management
* Money movement
* Disputes management
* Marketing

You can create organization-specific roles, such as `PARTNER_MANAGED_US_ORG`, and assign permissions in each category. For example, enable transaction viewing while restricting refunds, or provide access to certain report types while hiding others. The merchant experience renders dynamically based on the configured permissions.

The platform automatically handles role assignments during PayPal Business account creation and maps existing page-level permissions during migration.

> **Note:** **Note**: Core money movement permissions, such as **View Balance** and **Add Funds**, remain enabled by default to ensure security and operational continuity.

RBAC works with existing APIs and adds role management endpoints for finer permission control.

Contact your account manager to manage configurations and select the permissions for each role.
