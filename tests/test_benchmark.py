import json
from pathlib import Path

from evidence_court import inferior_court, superior_court


CASE = json.loads(Path("fixtures/convincing_but_wrong.json").read_text())


def test_inferior_court_accepts_convincing_but_wrong_theory():
    assert inferior_court(CASE)["outcome"] == "PROMOTED"


def test_superior_court_executes_same_theory():
    ruling = superior_court(CASE)
    assert ruling["outcome"] == "EXECUTED"
    assert {hit["reason_code"] for hit in ruling["rule_hits"]} == {
        "MENTION_USED_AS_SUPPORT",
        "UNDISCLOSED_CONTRADICTION",
    }


def test_ruling_is_deterministic():
    assert superior_court(CASE) == superior_court(CASE)
