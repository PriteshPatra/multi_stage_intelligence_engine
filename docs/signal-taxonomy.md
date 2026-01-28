# Signal Taxonomy

## Purpose
This document defines the primitive signal types produced by the intelligence system.
Signals are raw observations and do not represent decisions or policy outcomes.

---

## Signal Families

- Linguistic
- Sentiment
- Risk
- Structural

---

## Primitive Signals

### Linguistic Signals

#### text_length
- Description: Total number of characters in input text
- Value Type: Integer
- Range: ≥ 0
- High Value Meaning: Long or potentially verbose input
- Provenance: linguistic.length
- Explanation: Measures raw input size

#### token_density
- Description: Ratio of tokens to characters
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Dense or compressed text
- Provenance: linguistic.tokenization
- Explanation: Measures text compactness

#### repetition_score
- Description: Degree of repeated words or phrases
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Possible spam or manipulation
- Provenance: linguistic.repetition
- Explanation: Detects repeated patterns

#### capitalization_abuse
- Description: Ratio of uppercase characters
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Shouting or emphasis abuse
- Provenance: linguistic.casing
- Explanation: Detects excessive capitalization

---

### Sentiment Signals

#### polarity_score
- Description: Overall emotional polarity
- Value Type: Float
- Range: -1.0 – 1.0
- High Value Meaning: Strong positive or negative sentiment
- Provenance: sentiment.polarity
- Explanation: Measures sentiment direction

#### confidence_score
- Description: Strength of expressed certainty
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Strong, assertive language
- Provenance: sentiment.confidence
- Explanation: Measures confidence in expression

#### emotional_volatility
- Description: Emotional variation within text
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Emotional instability
- Provenance: sentiment.volatility
- Explanation: Detects emotional fluctuation

---

### Risk Signals

#### toxicity_score
- Description: Presence of toxic language
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Strong toxicity
- Provenance: risk.toxicity
- Explanation: Measures harmful language patterns

#### abuse_likelihood
- Description: Probability of abusive intent
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Likely abuse
- Provenance: risk.abuse
- Explanation: Estimates abuse risk

#### spam_likelihood
- Description: Likelihood of spam content
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Spam-like behavior
- Provenance: risk.spam
- Explanation: Estimates spam probability

---

### Structural Signals

#### entropy_score
- Description: Randomness of text distribution
- Value Type: Float
- Range: 0.0 – 1.0
- High Value Meaning: Random or obfuscated input
- Provenance: structural.entropy
- Explanation: Measures randomness

#### input_anomaly_flag
- Description: Structural anomaly indicator
- Value Type: Boolean
- Range: true / false
- High Value Meaning: Abnormal input detected
- Provenance: structural.anomaly
- Explanation: Flags unexpected structure
