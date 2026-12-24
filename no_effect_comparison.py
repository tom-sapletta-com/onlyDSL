"""No-effect comparison contract separating architectural intent from ready adapters (OD-01)."""

from __future__ import annotations

import hashlib
import json
from typing import Any, Mapping, Sequence

COMPARISON_SCHEMA = "onlydsl.no-effect-comparison/v1"


def _sha256(payload: Mapping[str, Any]) -> str:
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def compare_no_effect_case(
    *,
    source: str,
    version: str,
    input_state: Mapping[str, Any],
    proposed_state: Mapping[str, Any],
    accepted_state: Mapping[str, Any],
    ready_adapters: Sequence[str] = (),
    planned_intents: Sequence[str] = (),
    deployed: bool = False,
) -> dict[str, Any]:
    """Compare input, proposal, and accepted state without side effects or fake PASS."""
    if not source.strip() or not version.strip():
        raise ValueError("source and version must be non-empty")

    in_hash = _sha256(input_state)
    prop_hash = _sha256(proposed_state)
    acc_hash = _sha256(accepted_state)
    ready_set = sorted(set(ready_adapters))
    planned_only = sorted(set(planned_intents) - set(ready_set))

    return {
        "schema": COMPARISON_SCHEMA,
        "source": source.strip(),
        "version": version.strip(),
        "side_effects_executed": False,
        "hashes": {
            "input": in_hash,
            "proposed": prop_hash,
            "accepted": acc_hash,
        },
        "proposal_matches_accepted": prop_hash == acc_hash,
        "state_changed_from_input": acc_hash != in_hash,
        "ready_adapters": ready_set,
        "planned_intent_only": planned_only,
        "status": "VALIDATED_NO_EFFECT" if deployed else "DRAFT_NOT_DEPLOYED",
        "deployment_status": "DEPLOYED" if deployed else "NOT_DEPLOYED",
    }
