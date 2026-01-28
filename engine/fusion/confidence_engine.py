def initialize_uncertainty(fused_signals):
    """
    Ensures every signal has an uncertainty field.
    """
    for family in fused_signals.values():
        for signal in family:
            signal.setdefault("uncertainty", 0.0)

    return fused_signals


def aggregate_confidence(fused_signals):
    """
    Aggregates confidence across signals conservatively.
    Returns a system-level confidence score.
    """
    confidences = []

    for family in fused_signals.values():
        for signal in family:
            confidences.append(signal["confidence"])

    if not confidences:
        return 0.0

    return min(confidences)


def aggregate_uncertainty(fused_signals):
    """
    Aggregates uncertainty across signals.
    Returns a system-level uncertainty score.
    """
    uncertainties = []

    for family in fused_signals.values():
        for signal in family:
            uncertainties.append(signal.get("uncertainty", 0.0))

    if not uncertainties:
        return 0.0

    return min(sum(uncertainties), 1.0)


def apply_confidence_and_uncertainty(fused_signals):
    """
    Applies confidence and uncertainty aggregation.
    """
    fused_signals = initialize_uncertainty(fused_signals)

    system_confidence = aggregate_confidence(fused_signals)
    system_uncertainty = aggregate_uncertainty(fused_signals)

    return {
        "signals": fused_signals,
        "system_confidence": system_confidence,
        "system_uncertainty": system_uncertainty
    }
