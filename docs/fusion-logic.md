# First-Stage Fusion Logic (v1)

## Purpose
First-stage fusion combines primitive signals into a cleaner, aligned representation.
This stage does not make decisions or resolve semantic conflicts.

---

## Fusion Rules

### Duplicate Signals
Signals with the same name are merged deterministically:
- Value: averaged
- Severity: maximum
- Confidence: minimum (conservative)
- Provenance: combined
- Explanation: combined

### Distinct Signals
Signals with different names are preserved as-is.

---

## Determinism
Fusion logic is fully deterministic.
Identical inputs always produce identical outputs.

---

## Non-Goals
- No decision-making
- No conflict resolution
- No uncertainty modeling beyond confidence propagation
