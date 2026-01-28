import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.fusion.confidence_engine import (
    initialize_uncertainty,
    aggregate_confidence,
    aggregate_uncertainty,
    apply_confidence_and_uncertainty
)


def build_mock_fused_signals():
    return {
        "linguistic": [
            {
                "name": "text_length",
                "confidence": 1.0,
                "severity": 0.1
            }
        ],
        "risk": [
            {
                "name": "toxicity_score",
                "confidence": 0.6,
                "severity": 0.8,
                "uncertainty": 0.3
            }
        ]
    }


def test_initialize_uncertainty_adds_field():
    fused = build_mock_fused_signals()

    result = initialize_uncertainty(fused)

    assert "uncertainty" in result["linguistic"][0]
    assert result["linguistic"][0]["uncertainty"] == 0.0


def test_aggregate_confidence_uses_minimum():
    fused = build_mock_fused_signals()

    confidence = aggregate_confidence(fused)

    assert confidence == 0.6


def test_aggregate_uncertainty_sums_and_clamps():
    fused = build_mock_fused_signals()

    uncertainty = aggregate_uncertainty(fused)

    assert uncertainty == 0.3


def test_apply_confidence_and_uncertainty_returns_system_scores():
    fused = build_mock_fused_signals()

    result = apply_confidence_and_uncertainty(fused)

    assert "system_confidence" in result
    assert "system_uncertainty" in result
    assert result["system_confidence"] == 0.6
    assert result["system_uncertainty"] == 0.3
