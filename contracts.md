# Public API Contract

## Supported Entry Point

The system exposes a single public function:

```python
from engine import extract_intelligence
```
All other modules are internal implementation details and are not part of the public contract.

---

## Input Expectations

- Input must be a string  
- Empty strings are allowed  
- Maximum input length: 10,000 characters  
- Inputs exceeding limits raise `ValidationError`  

Validation occurs before any signal computation.

---

## Output Contract

Output strictly follows the schema defined in:

- `schema/schema.json`

The output includes the following signal families:

- Linguistic  
- Structural  
- Sentiment  
- Risk  

Signal definitions and value ranges are documented in:

- `signal-taxonomy.md`

---

## Determinism & Stability

- Identical input always produces identical output  
- No randomness or timestamps are used  
- The system is stateless and safe for parallel use  
