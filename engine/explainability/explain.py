def generate_explanation(fused_signals, confidence_summary):
    """
    Produces a human-readable explanation of the system output.
    """

    lines = []

    lines.append(
        f"System confidence is {confidence_summary['system_confidence']:.2f} "
        f"with uncertainty {confidence_summary['system_uncertainty']:.2f}."
    )

    for family, signals in fused_signals.items():
        lines.append(f"\n{family.upper()} SIGNALS:")

        for signal in signals:
            lines.append(
                f"- {signal['name']} | "
                f"value={signal['value']} | "
                f"confidence={signal['confidence']:.2f}"
            )

    return "\n".join(lines)
