<!-- Source URL: https://docs.stripe.com/api/issuing/personalization_designs -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Personalization Designs

## Endpoints

### Create a personalization design

- [POST /v1/issuing/personalization_designs](https://docs.stripe.com/api/issuing/personalization_designs/create.md)

### Update a personalization design

- [POST /v1/issuing/personalization_designs/:id](https://docs.stripe.com/api/issuing/personalization_designs/update.md)

### Retrieve a personalization design

- [GET /v1/issuing/personalization_designs/:id](https://docs.stripe.com/api/issuing/personalization_designs/retrieve.md)

### List all personalization designs

- [GET /v1/issuing/personalization_designs](https://docs.stripe.com/api/issuing/personalization_designs/list.md)

### Activate a personalization design in a sandbox

- [POST /v1/test_helpers/issuing/personalization_designs/:id/activate](https://docs.stripe.com/api/issuing/personalization_designs/activate_testmode.md)

### Deactivate a personalization design in a sandbox

- [POST /v1/test_helpers/issuing/personalization_designs/:id/deactivate](https://docs.stripe.com/api/issuing/personalization_designs/deactivate_testmode.md)

### Reject a personalization design in a sandbox

- [POST /v1/test_helpers/issuing/personalization_designs/:id/reject](https://docs.stripe.com/api/issuing/personalization_designs/reject_testmode.md)

## Events

- `issuing_personalization_design.activated`
Occurs whenever a personalization design is activated following the activation of the physical bundle that belongs to it.

- `issuing_personalization_design.deactivated`
Occurs whenever a personalization design is deactivated following the deactivation of the physical bundle that belongs to it.

- `issuing_personalization_design.rejected`
Occurs whenever a personalization design is rejected by design review.

- `issuing_personalization_design.updated`
Occurs whenever a personalization design is updated.

A Personalization Design is a logical grouping of a Physical Bundle, card logo, and carrier text that represents a product line.
