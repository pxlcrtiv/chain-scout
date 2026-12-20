"""Per-token rug breakdown: computed once, flagged in one place."""

from __future__ import annotations

from chain_scout import config, heuristics
from chain_scout.models import TokenRug
from chain_scout.scoring import build_report

from .helpers import NOW, rug_heavy_wallet


def test_flag_rule_is_one_threshold_on_a_known_score():
    assert TokenRug("AAA", config.RUG_FLAG_SCORE, True).flagged is True
    assert TokenRug("AAA", config.RUG_FLAG_SCORE - 0.0001, True).flagged is False
    assert TokenRug("AAA", 1.0, False).flagged is False


def test_flagged_reasons_only_include_the_reasons_at_the_flag_line():
    rug = TokenRug("AAA", 0.5, True, [("mild", 0.2), ("severe", 0.7)])
    assert rug.reason_texts == ["mild", "severe"]
    assert rug.flagged_reasons == ["severe"]
    assert rug.as_dict() == {"score": 0.5, "known": True, "reasons": ["mild", "severe"]}


def test_report_scores_every_token_exactly_once(monkeypatch):
    """The breakdown is computed once per report, not once per consumer."""
    calls = {"count": 0}
    original = heuristics.token_rug_score

    def counting(holding, now=None):
        calls["count"] += 1
        return original(holding, now)

    monkeypatch.setattr(heuristics, "token_rug_score", counting)
    wallet = rug_heavy_wallet()
    report = build_report(wallet, now=NOW)
    assert calls["count"] == len(wallet.tokens)
    assert set(report.token_rug) == {t.symbol for t in wallet.tokens}


def test_flagged_tokens_are_worst_first():
    report = build_report(rug_heavy_wallet(), now=NOW)
    flagged = report.flagged_tokens()
    assert flagged, "the rug-heavy wallet must flag its only token"
    assert all(t.flagged for t in flagged)
    assert [t.score for t in flagged] == sorted((t.score for t in flagged), reverse=True)
