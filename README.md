# Multi-Stage Intelligence Fusion Engine

A deterministic, explainable Python system that converts raw text into
structured intelligence signals for downstream systems.

This engine operates strictly at the **application layer**.
It does **not** make decisions, apply policy, or trigger actions.

---

## Purpose

The system extracts primitive signals from text, fuses them into
higher-order intelligence, and provides explicit confidence and
uncertainty information.

It is designed to be:
- Deterministic
- Explainable
- Abuse-resistant
- Integration-safe
- Production-ready

---

## System Scope

### What This System Does
- Extracts structured intelligence signals from text
- Fuses signals deterministically
- Tracks confidence and uncertainty
- Handles adversarial and malformed input
- Provides explainable and traceable output

### What This System Does NOT Do
- Make decisions
- Apply business rules or policy
- Route outcomes
- Assume user intent

---

## Public API (Only Supported Entry Point)

```python
from engine import extract_intelligence

result = extract_intelligence("Sample input text")
print(result)
```

All other modules are internal implementation details and are not
part of the public contract.

---

## Output Structure

The engine returns structured intelligence signals grouped into
the following families:

- **Linguistic** — surface-level text characteristics  
- **Structural** — randomness and anomaly indicators  
- **Sentiment** — polarity, confidence, emotional variation  
- **Risk** — toxicity, abuse likelihood, spam indicators  

The exact output format is defined in:
- `schema/schema.json`

Signal definitions and value ranges are documented in:
- `signal-taxonomy.md`

---

## System Guarantees

- Deterministic output for identical input  
- Fixed and documented output schema  
- Bounded execution time  
- Explicit validation failures  
- Stateless and side-effect-free execution  
- Safe handling of Unicode and adversarial input  

Formal guarantees are documented in:
- `docs/system-guarantees.md`
- `docs/failure-bounds.md`

---

## Input Validation Rules

- Input must be a string  
- Empty strings are allowed  
- Maximum input length: **10,000 characters**  
- Inputs exceeding limits raise `ValidationError`  
- Validation occurs before any signal computation  

---

## Testing & Reliability

The repository includes:

- Unit tests for extraction and fusion  
- Conflict resolution tests  
- Confidence and uncertainty tests  
- Abuse and adversarial input tests  
- Performance benchmarks (small, large, worst-case)  

All tests can be run from the project root:

```bash
pytest
```

## Performance Characteristics

- Execution time scales linearly with input size  
- Worst-case execution is bounded  

Benchmarks and bottleneck analysis are documented under:
- `performance/`

The system is safe for use in latency-sensitive pipelines  
within documented limits.

---

## Documentation Map

Key documentation files:

- `signal-taxonomy.md` — signal definitions and ranges  
- `schema/schema.json` — exact output format  
- `docs/contracts.md` — public API contract  
- `docs/explainability.md` — explainability & traceability  
- `docs/system-guarantees.md` — formal guarantees  
- `docs/failure-bounds.md` — failure handling  
- `docs/adversarial-report.md` — abuse resistance  
- `docs/audit-report.md` — final system audit  
- `HANDOVER.md` — production handover guide  

---

## Installation

This project uses standard Python only.

```bash
pip install -r requirements.txt
```

Integration Notes

This engine is designed to be embedded into:

APIs

Batch pipelines

Internal analysis tools

It should not be modified to apply policy, routing,
or decision logic.

License / Usage

Internal evaluation and integration use only.