#!/usr/bin/env bash
# The six Atlas customer operations. Every status code below is one the live service returns.
#
# Credentials are issued by Reliant Scale with the customer; nothing here creates one.
set -euo pipefail

: "${ATLAS_TOKEN:?export ATLAS_TOKEN with your scoped credential}"
: "${ATLAS_WORKSPACE:?export ATLAS_WORKSPACE with your workspace id}"
BASE="${ATLAS_BASE:-https://api.reliantscale.com}"

# A stable key per logical action. Reuse it on retry — that is the point of it.
# Use a UUID for each logical operation and reuse it only when retrying that operation.
KEY="act-$(uuidgen 2>/dev/null || cat /proc/sys/kernel/random/uuid)"

echo "== 1. submit an accountable action"
# 200 = allowed, 403 = denied WITH A FULL RECEIPT. A denial is accountable work, not an error.
curl -sS -X POST "$BASE/v1/atlas/actions" \
  -H "Authorization: Bearer $ATLAS_TOKEN" \
  -H "Idempotency-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d "{\"action\":\"action.propose\",
       \"workspace_id\":\"$ATLAS_WORKSPACE\",
       \"evidence_ref\":\"doc:example#p1\",
       \"observed_outcome\":\"quote issued\"}" \
  -w '\n  status %{http_code}\n'

echo "== 2. retry the SAME request with the SAME key — same receipt, billed:false, never charged twice"
# The body must be identical: the same key with a different body is a different request and returns 409.
curl -sS -X POST "$BASE/v1/atlas/actions" \
  -H "Authorization: Bearer $ATLAS_TOKEN" \
  -H "Idempotency-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d "{\"action\":\"action.propose\",
       \"workspace_id\":\"$ATLAS_WORKSPACE\",
       \"evidence_ref\":\"doc:example#p1\",
       \"observed_outcome\":\"quote issued\"}" \
  -w '\n  status %{http_code}\n'

echo "== 3. read the receipt (no separate Atlas usage charge)"
curl -sS "$BASE/v1/atlas/actions/$KEY" \
  -H "Authorization: Bearer $ATLAS_TOKEN" -w '\n  status %{http_code}\n'

echo "== 4. replay — what was knowable then, and what changed since"
curl -sS "$BASE/v1/atlas/actions/$KEY/replay" \
  -H "Authorization: Bearer $ATLAS_TOKEN" -w '\n  status %{http_code}\n'

echo "== 5. what may this credential do? (scopes are an upper bound, not a grant)"
curl -sS "$BASE/v1/atlas/whoami" \
  -H "Authorization: Bearer $ATLAS_TOKEN" -w '\n  status %{http_code}\n'

echo "== 6. inspect balance, usage, funded terms and provider standing"
curl -sS "$BASE/v1/atlas/billing" \
  -H "Authorization: Bearer $ATLAS_TOKEN" -w '\n  status %{http_code}\n'

echo "== funding Checkout: shown, not executed by default"
# Funding Checkout creation creates a payment-provider session and requires current terms acceptance. A returned
# URL is not spendable value. To make the approved request deliberately, set both variables below.
if [[ "${ATLAS_CREATE_FUNDING_CHECKOUT:-}" == "YES" ]]; then
  : "${ATLAS_FUND_AMOUNT_MINOR:?set the approved integer funding amount in minor currency units}"
  FUND_KEY="fund-$(uuidgen 2>/dev/null || cat /proc/sys/kernel/random/uuid)"
  curl -sS -X POST "$BASE/v1/atlas/funding/checkout" \
    -H "Authorization: Bearer $ATLAS_TOKEN" \
    -H "Idempotency-Key: $FUND_KEY" \
    -H "Content-Type: application/json" \
    -d "{\"amount_minor\":$ATLAS_FUND_AMOUNT_MINOR}" \
    -w '\n  status %{http_code}\n'
else
  echo "  not called; set ATLAS_CREATE_FUNDING_CHECKOUT=YES only for an approved funding request"
fi
