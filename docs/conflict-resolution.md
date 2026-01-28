# Conflict & Contradiction Resolution

## Purpose
This module handles situations where signals convey contradictory information.
The system does not resolve conflicts by choosing sides.

---

## Conflict Definition
A conflict occurs when multiple signals about the same concept push in opposing directions.

Example:
- Positive sentiment with high toxicity

---

## Resolution Strategy
- Confidence is reduced conservatively
- Uncertainty is increased
- Severity remains unchanged
- Signals are preserved

---

## Determinism
All conflict handling is deterministic.
No randomness or external state is used.
