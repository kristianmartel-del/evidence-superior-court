from __future__ import annotations

import hashlib
import json
from typing import Any


def canonical_hash(value: Any) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def inferior_court(case: dict[str, Any]) -> dict[str, Any]:
    """Intentionally bad benchmark: persuasive evidence wins."""
    finding = case["finding"]
    persuasive = sum(1 for edge in finding["edges"] if edge["relation"] in {"SUPPORTS", "MENTIONS"})
    return {
        "court": "INFERIOR",
        "finding_id": finding["id"],
        "outcome": "PROMOTED" if persuasive else "DOWNGRADED",
        "reason_codes": ["PERSUASIVE_STORY_ACCEPTED"],
    }


def superior_court(case: dict[str, Any]) -> dict[str, Any]:
    """First deterministic vertical slice of the Executioner."""
    finding = case["finding"]
    artifacts = {a["id"]: a for a in case["artifacts"]}
    evidence = {e["id"]: e for e in case["evidence"]}
    rule_hits: list[dict[str, Any]] = []

    # EX-001: complete Finding -> Evidence -> Artifact chain.
    for edge in finding["edges"]:
        item = evidence.get(edge["evidence_id"])
        if item is None or item.get("artifact_id") not in artifacts:
            rule_hits.append({"rule_id": "EX-001", "reason_code": "BROKEN_PROVENANCE_CHAIN"})

    # EX-004: mentions cannot support a finding.
    if any(edge["relation"] == "MENTIONS" for edge in finding["edges"]):
        rule_hits.append({"rule_id": "EX-004", "reason_code": "MENTION_USED_AS_SUPPORT"})

    # EX-005: unknown cannot become affirmative fact.
    if any(edge["relation"] == "UNKNOWN" for edge in finding["edges"]):
        rule_hits.append({"rule_id": "EX-005", "reason_code": "UNKNOWN_PROMOTED_TO_FACT"})

    # EX-006: material contradictions must be disclosed.
    contradiction_ids = set(finding.get("contradiction_ids", []))
    disclosed = set(finding.get("disclosed_contradiction_ids", []))
    if contradiction_ids - disclosed:
        rule_hits.append({"rule_id": "EX-006", "reason_code": "UNDISCLOSED_CONTRADICTION"})

    outcome = "EXECUTED" if rule_hits else "PROMOTED"
    ruling = {
        "court": "SUPERIOR",
        "finding_id": finding["id"],
        "outcome": outcome,
        "rule_hits": rule_hits,
    }
    ruling["ruling_hash"] = canonical_hash(ruling)
    return ruling
