# Confidence & Uncertainty Model

## Definitions

Confidence represents how reliable the extracted intelligence is.
Uncertainty represents how incomplete or contradictory the available information is.

These values are tracked independently.

---

## Confidence Aggregation

System confidence is computed conservatively as the minimum confidence
across all contributing signals.

This ensures weak signals reduce overall certainty.

---

## Uncertainty Aggregation

Uncertainty accumulates as signals introduce ambiguity or conflict.
Total uncertainty is capped at 1.0.

---

## Determinism

All confidence and uncertainty calculations are deterministic.
No randomness or external state is involved.
