# Reliant Scale Atlas — Agent Accountability

Atlas is the flagship platform of Reliant Scale Technologies, a boutique technology company.

**Know what your agents did, what they relied on, what they were allowed to do, and what happened afterward.**

Atlas evaluates consequential agent activity and preserves an inspectable accountability record. Six customer
operations, a scoped bearer credential, durable receipts, stored-record inspection, and prepaid funding for
approved customers.

The machine-readable contract is [`openapi.yaml`](./openapi.yaml), also served live at
[reliantscale.com/atlas-openapi.yaml](https://reliantscale.com/atlas-openapi.yaml).

---

## Bring your agent

Atlas gives an application or an AI agent a governed place to record consequential work — and gives you an
inspectable account of it afterwards. Your agent stays the actor; it never becomes the authority over your
business state.

```
your agent ──► POST /v1/atlas/actions ──► receipt (who · on what evidence · under what authority · outcome)
                                              │
                         later, anyone ◄──────┘  GET …/replay  →  the decision-time envelope, and what changed since
```

| Step | What happens |
|---|---|
| 1. Read the contract | [`openapi.yaml`](./openapi.yaml), [`docs/`](./docs), and the [curl](./examples/curl/six-operations.sh) and [Python](./examples/python/atlas_client.py) examples. No credential needed to evaluate. |
| 2. Get approved | Credentials are opened with Reliant Scale after qualification — see [Getting access](#getting-access). There is no public self-service signup. |
| 3. Send one action | One `POST` with an `Idempotency-Key`. You get a receipt, even when the action is refused. |
| 4. Inspect before paid work | Read the credential and billing standing. Reads have no separate Atlas usage charge. |
| 5. Fund approved use | An active API administrator who has completed the required identity checks accepts current funded-access terms before creating a funding Checkout. A Checkout URL is not spendable value. |
| 6. Read it back | `GET` the receipt and stored decision-time record. Reads have no separate Atlas usage charge. |

**Status, plainly:** the six REST customer operations below are live in production for approved customers on
prepaid, pay-as-you-go terms. A completed billable Accountability Check costs **$0.10 USD**. The first funding is
exactly **$2.00** and later funding is at least **$2.00**. There is no subscription or automatic recharge. This
repository and its contract do not issue credentials or approve customers.

---

## The problem this exists for

A single agent is traceable. A fleet of agents calling each other — reusing service identities, spanning systems,
running for hours — produces a causal chain with no single operator who watched it happen.

Application logs record what executed. They rarely record **which principal held which authority, on what
evidence, at that moment**, because nobody needed that until the actor stopped being a person.

So when someone asks about one decision six months later, the answer is archaeology.

Pick a decision an agent made last week that affected a customer, and try to answer four questions about it:

| | |
|---|---|
| **Which actor decided?** | Not which service — which principal, holding which credential, under what scope. |
| **What did it rely on?** | The evidence available *at decision time*, not what that source says today. |
| **Was it allowed to?** | The authority evaluation, recorded as part of the action. |
| **What happened next?** | The observed outcome, and what has changed since. |

Most organisations can answer the first and the last.

---

## Bounded demonstrations

- [Agent Founding Access](./FOUNDING_ACCESS.md) describes a controlled, qualification-led evaluation path for developers. It is not general availability or customer proof.
- [Evidence Conflict](./proofs/evidence-conflict/) shows how Atlas handles two admitted synthetic records that disagree about the same invoice at the same recorded time. The result is `CONFLICTED / HELD`: both origins remain visible, no winner is invented, and execution authority remains `NONE`.
- [Authority Boundary](./proofs/authority-boundary/) shows a synthetic $12,500 request evaluated against an admitted $5,000 limit. The bounded result is `REFUSE`: the recorded actuator invocation count is zero, the observed sandbox target remains unchanged, and the escalation receipt preserves why execution did not proceed.

---

## The six customer operations

```
POST /v1/atlas/actions              submit an accountable action
GET  /v1/atlas/actions/{key}        read the receipt
GET  /v1/atlas/actions/{key}/replay replay the decision-time envelope
GET  /v1/atlas/whoami               ask what a credential may do
GET  /v1/atlas/billing              inspect balance, usage and provider standing
POST /v1/atlas/funding/checkout     create or safely reuse an approved funding Checkout
```

That is the whole contract. The surface is small deliberately: a service holding other organisations'
accountability records should not have a large attack surface.

---

## Behaviour worth checking

These matter mainly when something has already gone wrong, which is exactly when you find out whether they were
implemented.

**Revocation takes effect on the very next request.** There is no session and no cache. Every request re-reads the
credential's state, so a revoked key stops working immediately rather than at the end of a token lifetime.

**A denial is accountable work.** An action refused for being outside its scope returns `403` **with a full
receipt**, not an error — and it is metered. A prevented unauthorised action is the service doing its job.

**The record outlives the credential.** Receipts survive revocation and termination. Revoking access never erases
the account of what was done.

**Retrying is safe and is not billed twice.** `Idempotency-Key` is required, not optional — without it a retry
could be billed twice, so the service refuses rather than guessing. The same key returns the same receipt.

**Reads have no separate Atlas usage charge.** Inspecting your own record must not create a reason to inspect less
of it.

**Reads do not confirm existence across a tenant boundary.** Reading a receipt or replay that belongs to another
organisation returns `404`, not `403`. An unknown credential and a revoked credential are refused identically, so
neither teaches an attacker which keys once existed.

**Use a UUID for idempotency.** A key reused for a different request in the same organisation, or otherwise
unavailable, is refused with `409`. Generate a fresh random key for each logical operation and reuse that exact key
only when retrying the same operation.

**Funding is reconciled, not inferred.** A returned Checkout URL remains `AWAITING_SIGNED_PAYMENT_EVENT`. Funding
becomes available only after RST receives and reconciles the applicable signed provider event.

---

## Replay is stored-record inspection, not re-execution

The legacy `/replay` operation returns the stored decision-time record and later admitted changes.

It does **not** re-execute a model, and it cannot tell you what a model would output today.

The response retains `replay_class: FORENSIC_RECONSTRUCTION` as a compatibility enum. That value is not a current
qualification claim. Atlas does not reconstruct a decision, reproduce model reasoning, or explain causality.

Where nothing has changed, replay says so. "No later change has been admitted" is a finding, not an absence of
one.

---

## What this is not

Honest boundaries, because a technical reviewer rewards what you can show rather than what you can describe:

- **One public REST contract.** The native Atlas contract is the six customer operations above. This repository
  does not claim an A2A endpoint or publish an Agent Card.
- **Not gRPC, not GraphQL, not OAuth2, not JWT.** REST over HTTPS with a scoped revocable bearer credential,
  stored as a hash and re-read on every request.
- **The receipt contract is exactly what is documented here.** It carries the fields in
  [`schemas/receipt.json`](./schemas/receipt.json) and nothing further — no cryptographic inclusion proof, no
  external anchor, no attestation token. If a field is not in that schema, the service does not return it.
- **No zero-PII claim.** A consequential-action payload may carry whatever the customer sends.
- **Not a compliance certification.** Atlas is accountability infrastructure that can *support* oversight, audit,
  examination and incident work. It does not place any organisation in conformance with any regulation, and no
  output here is assurance.
- **Controlled access only.** Atlas runs today as a hardened Linux service under systemd. There is no public
  signup and no self-service credential; access is opened with the customer.

---

## Getting access

Credentials are issued by Reliant Scale with the customer. This repository exists so your engineers can evaluate
the interface **before** anyone talks to sales.

- Agent Founding Access: [bring your agent, development team or consequential workflow](./FOUNDING_ACCESS.md)
- Integration surface: <https://reliantscale.com/atlas/integrate>
- Agent accountability: <https://reliantscale.com/atlas/agent-accountability>
- Replay: <https://reliantscale.com/atlas/replay>
- Working demonstration: <https://reliantscale.com/atlas/demo>
- Request controlled access: <https://reliantscale.com/qualification>
- Funded-access terms: <https://reliantscale.com/atlas/funded-access-terms>
- Self-guided Agent Accountability Quickstart ($36): <https://reliantscale.com/products/agent-accountability-quickstart?utm_source=github&utm_medium=repository&utm_campaign=quickstart_canary&utm_content=QUICKSTART_MC_GITHUB_001>
- partnerships@reliantscale.com

---

## Licence and trademarks

The code, examples and schemas in this repository are released under the [MIT licence](./LICENSE). The Atlas
service itself is proprietary and is not part of this repository. Reliant Scale, Atlas and 1V names and marks are
not licensed — see [TRADEMARKS.md](./TRADEMARKS.md).

---

## Repository contents

```
openapi.yaml          the contract, written from the deployed service
docs/                 receipts, stored-record inspection, credentials, billing and funding
examples/curl/        the six customer operations as shell
examples/python/      a minimal client
schemas/              receipt and replay JSON Schema
proofs/               bounded demonstrations and their public evidence
FOUNDING_ACCESS.md     production-backed Founding Access and capability intake
schemas/capability-request.json  machine-readable capability request contract
CLAIMS.md             what we will and will not say, and why
SECURITY.md           how to report a vulnerability
LICENSE · TRADEMARKS.md
```

Issues and questions are welcome. If you find a claim here that the service does not honour, that is a defect and
we want it reported.

© Reliant Scale Technologies. Atlas is a managed accountability service. *Powered by 1V.*
