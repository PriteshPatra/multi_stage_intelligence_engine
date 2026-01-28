def detect_conflicts(fused_signals):
    """
    Detects known signal conflicts.
    Returns a list of conflict descriptions.
    """

    conflicts = []

    sentiment = fused_signals.get("sentiment", [])
    risk = fused_signals.get("risk", [])

    polarity = next(
        (s for s in sentiment if s["name"] == "polarity_score"), None
    )
    toxicity = next(
        (s for s in risk if s["name"] == "toxicity_score"), None
    )

    if polarity and toxicity:
        if polarity["value"] > 0.3 and toxicity["value"] > 0.5:
            conflicts.append({
                "type": "sentiment_vs_toxicity",
                "signals": ["polarity_score", "toxicity_score"]
            })

    return conflicts


def apply_conflict_effects(fused_signals, conflicts):
    """
    Applies deterministic confidence and uncertainty adjustments.
    """

    for conflict in conflicts:
        for family in fused_signals.values():
            for signal in family:
                if signal["name"] in conflict["signals"]:
                    signal["confidence"] *= 0.7
                    signal["uncertainty"] = min(
                        signal.get("uncertainty", 0.0) + 0.2, 1.0
                    )

    return fused_signals
