# Failure Bounds

## Input Size Bound
Inputs exceeding the maximum allowed length are rejected explicitly.
No partial processing occurs.

---

## Invalid Inputs
Non-string inputs raise validation errors.
Malformed or unexpected data does not propagate.

---

## Performance Bound
All internal operations scale linearly with input size.
Worst-case execution remains within documented limits.

---

## Conflict Handling
Conflicting signals reduce confidence and increase uncertainty.
The system does not resolve conflicts by choosing outcomes.

---

## Abuse Resistance
Adversarial inputs may degrade confidence but do not cause crashes,
infinite loops, or undefined behavior.

---

## Non-Goals
The system does not guarantee:
- Truthfulness of input
- Correctness of user intent
- Semantic understanding beyond defined signals
