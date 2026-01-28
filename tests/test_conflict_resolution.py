import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)


from engine.fusion.conflict_resolution import (
    detect_conflicts,
    apply_conflict_effects
)


def build_mock_fused_signals():
    """
    Creates a minimal fused_signals structure for testing.
    """
    return {
        "sentiment": [
            {
                "name": "polarity_score",
                "value": 0.8,
                "confidence": 1.0,
                "severity": 0.8
            }
        ],
        "risk": [
            {
                "name": "toxicity_score",
                "value": 0.9,
                "confidence": 1.0,
                "severity": 0.9
            }
        ]
    }


def test_conflict_detected_between_polarity_and_toxicity():
    fused = build_mock_fused_signals()

    conflicts = detect_conflicts(fused)

    assert len(conflicts) == 1
    assert conflicts[0]["type"] == "sentiment_vs_toxicity"


def test_no_conflict_when_values_are_low():
    fused = build_mock_fused_signals()

    fused["sentiment"][0]["value"] = 0.1
    fused["risk"][0]["value"] = 0.1

    conflicts = detect_conflicts(fused)

    assert conflicts == []


def test_confidence_reduced_on_conflict():
    fused = build_mock_fused_signals()
    conflicts = detect_conflicts(fused)

    updated = apply_conflict_effects(fused, conflicts)

    assert updated["sentiment"][0]["confidence"] < 1.0
    assert updated["risk"][0]["confidence"] < 1.0


def test_uncertainty_added_on_conflict():
    fused = build_mock_fused_signals()
    conflicts = detect_conflicts(fused)

    updated = apply_conflict_effects(fused, conflicts)

    assert "uncertainty" in updated["sentiment"][0]
    assert updated["sentiment"][0]["uncertainty"] > 0.0
