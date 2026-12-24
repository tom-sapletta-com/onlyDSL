"""Tests for OD-01 no-effect comparison separating intent from ready adapters."""

from no_effect_comparison import compare_no_effect_case


def test_compares_states_and_separates_ready_adapters_from_planned_intent():
    res = compare_no_effect_case(
        source="fixture:onlydsl-2f7761e",
        version="1.0.0",
        input_state={"mode": "dry_run"},
        proposed_state={"mode": "dry_run", "target": "noop"},
        accepted_state={"mode": "dry_run", "target": "noop"},
        ready_adapters=["local_json"],
        planned_intents=["local_json", "future_cluster_adapter"],
        deployed=False,
    )
    assert res["side_effects_executed"] is False
    assert res["proposal_matches_accepted"] is True
    assert res["state_changed_from_input"] is True
    assert res["ready_adapters"] == ["local_json"]
    assert res["planned_intent_only"] == ["future_cluster_adapter"]
    assert res["status"] == "DRAFT_NOT_DEPLOYED"
    assert res["deployment_status"] == "NOT_DEPLOYED"
