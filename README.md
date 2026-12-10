# Evidence Superior Court

An adversarial, provenance-first engine for testing whether evidence-backed findings survive contradiction, counterfactual removal, and deterministic verification.

## Can an AI prove itself wrong?

Evidence Superior Court does not reward the most convincing story. A finding must preserve its provenance, disclose material contradictions, survive adversarial challenge, and pass deterministic rules before it can become eligible for human approval and certification.

This project is evidence-integrity software. It does not determine legal truth, legal liability, or a legal burden of proof.

## Evidence Inferior Court

Every serious court needs a terrible lower court to reverse.

**Evidence Inferior Court** is our deliberately unreliable benchmark. It accepts the shortcuts that Evidence Superior Court is built to expose:

- It treats `MENTIONS` as `SUPPORTS`.
- It mistakes repeated copies of one allegation for independent corroboration.
- It turns `UNKNOWN` into fact.
- It overlooks inconvenient contradictions.
- It skips adversarial challenge when the theory sounds persuasive.
- It hides keystone-document dependencies.
- It may preserve a finding after a critical premise has failed.

Inferior Court is not a production system and never receives real case evidence. It runs only controlled synthetic fixtures.

The same synthetic case is submitted to both courts:

1. Inferior Court accepts the intentionally defective finding.
2. Superior Court attacks the finding.
3. The Executioner identifies the exact failure rule.
4. The Flight Recorder preserves why the finding was executed, downgraded, or quarantined.

> Inferior Court asks, “Can we make this theory sound convincing?”  
> Superior Court asks, “What remains defensible after the theory has been attacked?”

Every failure that fools Inferior Court becomes a permanent Superior Court regression test.

## Core safeguards

- Immutable artifact IDs and cryptographic hashes
- Explicit evidence relationships
- Deterministic Executioner rules
- Adversarial review with isolated attacker context
- Counterfactual and remove-one-document testing
- Human approval before any Proof Certificate is issued
- Hash-chained Flight Recorder events

## Current status

Early architecture and benchmark development. All fixtures must be synthetic. Do not submit confidential, privileged, personal, medical, legal, or real case evidence.
