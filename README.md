# Evidence Superior Court

An adversarial, provenance-first engine for testing whether evidence-backed findings survive contradiction, counterfactual removal, and deterministic verification.

> **Status:** First executable benchmark. Synthetic data only. Not legal advice and not a legal burden-of-proof system.

## Can an AI prove itself wrong?

The first benchmark gives the same persuasive-but-defective synthetic finding to two engines:

- **Evidence Inferior Court** treats a repeated allegation as support and promotes it.
- **Evidence Superior Court** detects `MENTION_USED_AS_SUPPORT` and an `UNDISCLOSED_CONTRADICTION`, then executes the finding.

If the defective finding receives a Superior Court Proof Certificate, the build must fail.

## Run it

```bash
python -m pip install pytest
pytest -q
```

Expected result: three passing tests proving the inferior engine accepts the planted error while the deterministic Executioner rejects it for the declared reasons.

## Current deterministic rules

- `EX-001`: Broken provenance chain
- `EX-004`: `MENTIONS` used as `SUPPORTS`
- `EX-005`: `UNKNOWN` promoted into fact
- `EX-006`: Undisclosed material contradiction

## Repository map

```text
fixtures/                     Synthetic benchmark cases
src/evidence_court/engine.py  Inferior and Superior engines
tests/                        Deterministic regression suite
.github/workflows/test.yml    GitHub Actions test gate
```

## Safety boundary

Do not submit confidential, privileged, personal, medical, legal, or real case evidence. This repository is for synthetic fixtures and evidence-integrity research.

## Roadmap

Next: immutable artifact verification, the Flight Recorder event chain, complete Executioner rules, counterfactual removal testing, isolated adversarial agents, and Proof Certificates requiring human approval.
