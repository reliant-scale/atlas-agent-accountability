# What we will and will not say

Atlas is accountability infrastructure. The value of that depends entirely on our own accounts being accurate, so
this file states the boundary publicly and holds us to it.

## Will not be claimed

| Claim | Why not |
|---|---|
| verified · certified · attested | Accountability receipts are durable attributed records, not cryptographically signed attestations. Those words would describe a different object. |
| immutable · tamper-proof | Not a property we have qualified for this path. |
| Merkle or inclusion proof in the receipt | The receipt returns no such field. |
| zero PII | A consequential-action payload may carry whatever the customer sends. |
| compliant with any regulation | A legal conclusion we have not qualified and cannot make. |
| SOC 2 · ISO 27001 · HIPAA · FedRAMP | We hold none of these. |
| any SLA or uptime figure | Never measured. Stating one would be inventing it. |
| deterministic replay or reconstruction of model cognition | The legacy replay route returns a stored record and later admitted changes. It does not re-execute a model, reconstruct a decision, or reproduce reasoning. |
| Docker-native · Kubernetes-native | Production is a hardened Linux service under systemd. OCI packaging with Podman is under qualification. |
| generally available | Controlled enterprise engagements only. |

## Will be claimed, because it is demonstrable on request

- six customer operations live for approved customers and failing closed without a credential
- scoped credentials, revocation effective on the very next request
- accountability records outliving the credential and termination
- receipts, retry-safe metering by idempotency key, and reads with no separate Atlas usage charge
- stored decision-time record inspection that names later admitted changes
- prepaid approved-customer access at $0.10 USD per completed billable Accountability Check
- billing-standing inspection and terms-gated funding Checkout creation
- tenant isolation on reads: another organisation's receipt or replay returns `404`
- a governed customer creation protocol that is payment-gated, atomic, idempotent and attributed
- a Checkout URL is not spendable value; funding is available only after reconciliation of the applicable signed provider event

## Why publish this

A claims ceiling that lives only in internal documents is a discipline control, not a real one. We learned that
the hard way: our own public product page declared for five days that its ceiling was "asserted by" a verifier
that had never been written.

If you find a claim in this repository that the service does not honour, open an issue. That is a defect.
