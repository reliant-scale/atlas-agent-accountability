# Stored decision-time record

The legacy `/replay` operation returns the stored decision-time record and later admitted changes. It reports the
decision as stored; it does not decide the action again against today's state.

The response retains `replay_class: FORENSIC_RECONSTRUCTION` as a compatibility enum. The enum is not a current
qualification claim. This operation does not reconstruct a decision, reproduce model reasoning, explain causality,
or re-execute a model.

## What it returns

The response can include:

- the stored decision and evaluation time;
- the stored decision-time fields available under the public schema;
- later admitted changes; and
- a statement describing whether any later change has been admitted.

An empty `changed_since` list means that no later change represented by this contract has been admitted. It does
not establish that nothing outside Atlas changed.

## Claim ceiling

The accepted public integrity claim is limited to the tested record's qualified hash path and recorded evaluation
time. It is not a cryptographic inclusion proof, model-reasoning replay, audit opinion, certification, or causal
explanation.
