# Quantum Notes — Day 1

## Sections Covered
- Nielsen & Chuang: Sections 1.1 – 1.3

---

## Key Concepts Studied

### Qubits
A qubit is the basic unit of quantum information. Unlike a classical bit that is either 0 or 1, a qubit can exist in a combination of states until it is measured.

In simple terms, the system may hold multiple possibilities at the same time before observation.

---

### Measurement
Measurement is the process of observing a quantum system. Once a measurement is performed, the system collapses into a definite state. The act of measurement changes what we know about the system.

Measurement does not reveal complete reality; it only reveals information based on how the measurement is done.

---

### State vs Information
The quantum state represents the true condition of the system, while information represents what can be known after measurement. There is always a gap between the actual state and the information we can extract.

This gap introduces fundamental uncertainty.

---

## Core Understanding (In My Words)

Quantum systems cannot be fully known with certainty. The result depends on how and what we measure. Different measurement methods may produce different observations from the same system.

Uncertainty is not a flaw but a fundamental property of the system.

---

## Mapping to System Design

In the intelligence system, raw text represents the underlying state. Signal extraction acts as measurement. Each detector measures a different aspect of the same input and produces partial information.

Because different detectors measure the input differently, multiple signals may exist for the same concept. Provenance tracks how each measurement was performed.

Just like quantum measurement reduces uncertainty but does not reveal full truth, signal extraction simplifies input while introducing uncertainty.

---

## Key Takeaway

Uncertainty must be explicitly tracked and managed. Systems should not assume complete knowledge from partial measurements.

This understanding directly influences how confidence and uncertainty are handled in multi-stage intelligence fusion.
