# HANDOVER — Intelligence Fusion Engine

## Purpose
This document enables safe ownership transfer of the Intelligence Fusion Engine.

The system is a deterministic, application-layer intelligence engine.
It produces structured signals only and does not make decisions.

---

## How to Run

### Setup
```bash
pip install -r requirements.txt
```

### Run Tests
```bash
pytest
```

## Basic Usage

```python
from engine import extract_intelligence

result = extract_intelligence("Sample input text")
print(result)
```

## Public API

Only the following function is supported:

```python
from engine import extract_intelligence
```
All other modules are internal and may change without notice.

## System Guarantees

- Deterministic output for identical input  
- Bounded execution time  
- Fixed output schema  
- Explicit validation errors  
- Stateless execution  

Refer to:
- `docs/system-guarantees.md`
- `docs/failure-bounds.md`

---

## Known Constraints

- Maximum input length: **10,000 characters**
- No semantic understanding beyond defined signals
- No policy, routing, or decision logic

---

## Common Failure Causes

- Input exceeds size limits
- Consumer bypasses public API
- Schema modified without version update
- Validation errors swallowed by downstream code

---

## Safe Refactoring Guidelines

### Allowed Changes
- Internal signal logic
- Helper functions
- Internal module organization

### Forbidden Without Version Bump
- Public function signature
- Output schema
- Signal names or documented ranges

---

## Ownership Notes

- The system is stateless and reusable  
- No internal state is persisted  
- Internal modules may evolve, but the public API must remain stable  

---

## Final Note

This system was designed to survive author handover.  
If used as documented, it will integrate cleanly, fail predictably,  
and remain stable under production conditions.
