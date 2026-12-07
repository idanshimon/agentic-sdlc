"""HYBRID precedent reuse must reuse the precedent, and say so.

Two defects, both found while preparing a customer walkthrough:

1. The HYBRID path found a precedent and then applied the card's *recommended*
   option, not the precedent's resolution. If a human had overridden the
   recommendation on run A, run B silently re-applied the recommendation the
   human rejected: the same mistake twice, recorded as "hybrid-precedent".
2. The auto-decision ledger entry never recorded WHICH precedent it reused
   (`precedent_id` stayed None), so the Lineage view could never draw the
   reuse edge and the audit could not answer "why did the agent decide this?".
"""
from __future__ import annotations

import asyncio

import apps.orchestrator.main as m
from apps.orchestrator.models import AmbiguityCard, ResolutionOption, RunMode, RunState


def _card() -> AmbiguityCard:
    return AmbiguityCard(
        card_id="card-2", ambiguity_class="data-retention", slot_value_hash="h1",
        title="Retention window", detail="", is_gating=True,
        options=[
            ResolutionOption(label="7y", resolution="Retain 7 years", rationale="p",
                             downstream_impact="x", recommended=True),
            ResolutionOption(label="10y", resolution="Retain 10 years", rationale="p",
                             downstream_impact="x"),
        ],
    )


class _Prec:
    id = "prec-human-1"
    resolution_text = "Retain 10 years (state law override)"
    decision_kind = "swap"
    confidence_source = "human"


class _Ledger:
    def __init__(self, precedent):
        self.precedent = precedent
        self.writes = []

    async def find_precedent(self, team_id, ambiguity_class, slot_value_hash):
        return self.precedent

    async def write_decision(self, entry):
        self.writes.append(entry)
        return entry


def _run(monkeypatch, precedent):
    import apps.orchestrator.autonomy as a
    monkeypatch.setattr(a, "AUTONOMY_MATRIX", a.AutonomyMatrix(loaded=False))
    led = _Ledger(precedent)
    monkeypatch.setattr(m, "_ledger", led)
    run = RunState(run_id="r2", team_id="team-x", mode=RunMode.HYBRID)
    run.cards = [_card()]
    asyncio.run(m._run_autopilot(run))
    return run, led


def test_hybrid_reuses_the_precedent_resolution_not_the_recommendation(monkeypatch):
    run, led = _run(monkeypatch, _Prec())
    assert run.autopilot_decisions == ["card-2"]
    assert run.decisions[0].resolution_text == _Prec.resolution_text
    assert led.writes[0].resolution_text == _Prec.resolution_text


def test_hybrid_records_which_precedent_it_reused(monkeypatch):
    _, led = _run(monkeypatch, _Prec())
    assert led.writes[0].precedent_id == "prec-human-1"


def test_hybrid_without_precedent_still_gates(monkeypatch):
    run, led = _run(monkeypatch, None)
    assert run.autopilot_decisions == []
    assert led.writes == []


def test_extended_hard_gate_class_is_never_autopiloted(monkeypatch):
    """HARD_GATE_CLASSES extends the floor; autopilot must honour it too."""
    import apps.orchestrator.config as cfg
    monkeypatch.setattr(cfg, "HARD_GATE_CLASSES", cfg.HARD_GATE_CLASSES | {"data-retention"})
    run, led = _run(monkeypatch, _Prec())
    assert run.autopilot_decisions == []
    assert "card-2" in run.autopilot_overrides
    assert led.writes == []
