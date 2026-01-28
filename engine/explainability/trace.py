def build_trace(input_text, raw_signals, fused_signals, conflicts, confidence_summary):
    """
    Builds a deterministic trace of the intelligence pipeline.
    """

    return {
        "input": input_text,
        "raw_signal_count": len(raw_signals),
        "fused_families": list(fused_signals.keys()),
        "conflicts_detected": conflicts,
        "system_confidence": confidence_summary["system_confidence"],
        "system_uncertainty": confidence_summary["system_uncertainty"]
    }
