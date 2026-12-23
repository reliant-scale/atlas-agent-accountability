# Bring Your Agent to Atlas

**Production-backed infrastructure for AI accountability, evidence intelligence, and governed agent operations.**

Reliant Scale Technologies is accepting technical access requests from agent developers, development teams, and
organizations working on consequential AI systems.

Start with the system. No sales presentation is required.

Bring one agent, one consequential workflow, or one evidence problem. RST will determine which Atlas capabilities
apply now, what requires a controlled qualification, and what remains unsupported.

## What teams can explore

### AI accountability

Examine what an agent did, what it relied on, what it was allowed to do, what happened afterward, and inspect the
stored decision-time record. The six-operation Agent Accountability API is live for approved customers on
prepaid, pay-as-you-go terms.

### Atlas Evidence Check

Use the Atlas Evidence Engine to determine what supplied evidence supports, where it conflicts or contradicts, what
is stale, and what remains unresolved. The first access boundary uses RST-supplied synthetic evidence so teams can
exercise the capability without exposing customer production data.

### VBI and evidence intelligence

Submit a cross-system evidence question for qualification. VBI work is handled through a controlled engagement and
is not automatically included in a Founding Access grant.

### Atlas Vantage Horizon

Bring one enterprise workflow for a read-only demonstration candidate showing how Atlas can project support,
conflict, missing evidence, authority, and change across existing systems. Vantage Horizon is an enterprise
demonstration treatment, not an audit, certification, or standalone product SKU.

## How Founding Access works

```text
YOUR AGENT / DEVELOPMENT TEAM
            ↓
one consequential workflow or evidence need
            ↓
RST capability intake
            ↓
SUPPORTED NOW / QUALIFICATION REQUIRED / CAPABILITY GAP CANDIDATE
            ↓
bounded technical access or the appropriate controlled engagement
```

Every request receives one of these dispositions:

- `SUPPORTED_NOW`
- `QUALIFICATION_REQUIRED`
- `CAPABILITY_GAP_CANDIDATE`
- `OUT_OF_SCOPE`
- `PROHIBITED`
- `DUPLICATE_EXISTING_NEED`

A capability-gap request is market evidence. It does not automatically authorize a feature, expand an agent's
authority, or change the 1V core.

## Send your requirement

Open a [bounded Founding Access request](https://github.com/reliant-scale/atlas-agent-accountability/issues/new?template=bring-your-agent.yml), use the machine-readable
[`capability-request` schema](./schemas/capability-request.json) and
[example request](./examples/json/capability-request.json), or include the same information in an email to
[partnerships@reliantscale.com](mailto:partnerships@reliantscale.com?subject=Bring%20Your%20Agent%20to%20Atlas):

1. the exact question or operation your agent needs to handle;
2. the evidence types and systems involved;
3. the workflow that will consume the result;
4. the authority the agent already has;
5. the authority it must never receive;
6. the expected frequency and consequence of the decision; and
7. the Atlas path you want to explore, or `UNSURE`.

Do not send credentials, tokens, personal records, customer books, restricted information, or production data.
Sending a request does not create a credential, entitlement, charge, customer account, production permission, or
commitment to build a requested capability.

## Current access state

- Request intake is open.
- The founding synthetic evidence set has been admitted at RST HQ.
- The six customer operations are live on RST infrastructure for approved customers. Anonymous requests are
  refused and this repository grants no access.
- A completed billable Accountability Check costs $0.10 USD from prepaid funding. The first funding is exactly
  $2.00 and later funding is at least $2.00. There is no subscription or automatic recharge.
- Billing standing can be inspected with no separate Atlas usage charge. Funding Checkout creation requires an
  active API administrator's completion of the required identity checks and acceptance of the current funded-access terms.
- The public production canary passed 21 of 21 checks, including no-grant refusal, evidence states, authority-field
  refusal, hidden-text rejection, idempotent retry, evidence isolation, zero credit movement, ledger verification,
  and teardown.
- External access requires RST approval, current funded-access terms, and an organization-granted bounded
  credential. There is no public self-service credential issuance.

## The first trust boundary

The starting environment uses synthetic evidence. Results concern that evidence only and are not findings about the
participant's business.

Access is organization-granted, bounded, and revocable. An Atlas Evidence Check has `execution_authority: NONE`.
Founding Access cannot grant an agent authority to modify an external system, move money, or act for an organization.

This is controlled access to production-backed capability. It is not public self-service access.

**Bring your agent. Bring the workflow. Let the evidence establish what comes next.**
