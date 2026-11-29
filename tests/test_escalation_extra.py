from __future__ import annotations

import json
from pathlib import Path

from survey_agent import escalation


def test_pending_and_load(tmp_path):
    dd = tmp_path / "data"
    dd.mkdir()
    assert escalation.pending(dd) == []
    assert escalation._load(dd) == []
    ans, esc = escalation.ask_or_remember("Q?", ["A", "B"], "site", dd)
    assert esc is True
    assert len(escalation.pending(dd)) == 1
    # _find_pending
    qhash = escalation.hash_question("Q?", ["A", "B"])
    assert escalation._find_pending(dd, qhash) is not None


def test_is_bot_trap_variants():
    assert escalation.is_bot_trap_option("") is False
    assert escalation.is_bot_trap_option("ROBOT please") is True
    assert escalation.is_bot_trap_option("human") is False


def test_ingest_no_pending(tmp_path):
    dd = tmp_path / "data"
    dd.mkdir()
    assert escalation.ingest_owner_replies(dd) == 0


def test_save_all_roundtrip(tmp_path):
    dd = tmp_path / "data"
    dd.mkdir()
    escalation._save_all(dd, [{"status": "pending", "question_hash": "h"}])
    assert escalation._load(dd) == [{"status": "pending", "question_hash": "h"}]
