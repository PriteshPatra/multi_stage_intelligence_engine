from collections import defaultdict


def fuse_signals_v1(signals):
    """
    Deterministic first-stage fusion.
    - Merges duplicate signals
    - Groups by family
    - Propagates confidence conservatively
    """

    merged = {}

    for signal in signals:
        name = signal["name"]

        if name not in merged:
            merged[name] = {
                "name": name,
                "family": signal["family"],
                "value": signal["value"],
                "severity": signal["severity"],
                "confidence": signal["confidence"],
                "provenance": [signal["provenance"]],
                "explanation": [signal["explanation"]]
            }
        else:
            existing = merged[name]

            # Average values (if numeric)
            if isinstance(existing["value"], (int, float)) and isinstance(signal["value"], (int, float)):
                existing["value"] = (existing["value"] + signal["value"]) / 2

            # Severity: max
            existing["severity"] = max(existing["severity"], signal["severity"])

            # Confidence: min (conservative)
            existing["confidence"] = min(existing["confidence"], signal["confidence"])

            # Provenance & explanation
            existing["provenance"].append(signal["provenance"])
            existing["explanation"].append(signal["explanation"])

    # Group by family
    fused_output = defaultdict(list)
    for signal in merged.values():
        fused_output[signal["family"]].append(signal)

    return dict(fused_output)
