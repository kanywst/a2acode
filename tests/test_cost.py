"""Unit tests for pricing a turn from a session's running cost."""

from __future__ import annotations

from a2acode.backends import cost as cost_mod
from a2acode.backends.cost import SessionCosts


def test_a_turn_costs_what_the_session_grew_by():
    costs = SessionCosts()
    assert costs.grown("a", 0.3) == 0.3
    assert costs.grown("a", 0.42) == 0.12
    # Another session has its own total.
    assert costs.grown("b", 0.5) == 0.5


def test_a_lower_total_means_the_count_started_over():
    costs = SessionCosts()
    costs.grown("a", 0.5)
    assert costs.grown("a", 0.05) == 0.05
    assert costs.grown("a", 0.15) == 0.1


def test_a_zero_from_a_crashed_run_does_not_lose_the_total():
    costs = SessionCosts()
    costs.grown("a", 0.5)
    assert costs.grown("a", 0.0) == 0.0
    assert costs.grown("a", 0.6) == 0.1


def test_remembered_sessions_are_bounded(monkeypatch):
    monkeypatch.setattr(cost_mod, "_MAX_SESSION_COSTS", 2)
    costs = SessionCosts()
    costs.grown("a", 1.0)
    costs.grown("b", 1.0)
    costs.grown("a", 2.0)
    costs.grown("c", 1.0)
    # "b" was quiet the longest; "a" is still known.
    assert list(costs._last) == ["a", "c"]
    assert costs.grown("a", 2.5) == 0.5
