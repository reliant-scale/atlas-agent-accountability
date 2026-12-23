# Billing and funding

Atlas is available to approved customers on prepaid, pay-as-you-go terms. One completed billable Accountability
Check costs $0.10 USD. The first funding is exactly $2.00; later funding is at least $2.00. There is no subscription
or automatic recharge.

## Read billing standing

`GET /v1/atlas/billing` returns the authenticated organisation's account state, usage, funded value, provider
standing, calling-principal usage, and current funded-terms state. This read has no separate Atlas usage charge.

## Create a funding Checkout

`POST /v1/atlas/funding/checkout` requires:

- an approved customer and active credential;
- an active API administrator who has completed the required identity checks;
- acceptance of the current funded-access terms on Billing;
- an `Idempotency-Key`; and
- an integer `amount_minor` permitted by the current funding contract.

A Checkout response is `AWAITING_SIGNED_PAYMENT_EVENT`. The URL and session do not establish spendable value.
Funding becomes available only after RST receives and reconciles the applicable signed provider event.

Authentication, entitlement, malformed-request, insufficient-funding, and quota refusals that occur before
accountability processing are not completed billable Checks.
