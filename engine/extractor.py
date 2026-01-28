import math
from collections import Counter

from engine.validation import validate_input
from engine.normalization import normalize_score
from engine.provenance import build_provenance


def extract_intelligence(text):
    validate_input(text)

    length = len(text)
    tokens = text.split()
    token_count = len(tokens)

    token_density = (token_count / length) if length > 0 else 0.0

    repetition_score = 0.0
    if token_count > 0:
        counts = Counter(tokens)
        repetition_score = max(counts.values()) / token_count

    capitalization_abuse = (
        sum(1 for c in text if c.isupper()) / length
        if length > 0 else 0.0
    )

    entropy_score = 0.0
    if length > 0:
        freq = Counter(text)
        entropy_score = -sum(
            (count / length) * math.log2(count / length)
            for count in freq.values()
        )
        entropy_score = normalize_score(entropy_score)

    signals = [
        {
            "name": "text_length",
            "family": "linguistic",
            "value": length,
            "severity": normalize_score(length / 1000),
            "confidence": 1.0,
            "provenance": build_provenance("linguistic", "length"),
            "explanation": "Character count of input text"
        },
        {
            "name": "token_density",
            "family": "linguistic",
            "value": token_density,
            "severity": normalize_score(token_density),
            "confidence": 0.9,
            "provenance": build_provenance("linguistic", "tokenization"),
            "explanation": "Ratio of tokens to characters"
        },
        {
            "name": "repetition_score",
            "family": "linguistic",
            "value": repetition_score,
            "severity": normalize_score(repetition_score),
            "confidence": 0.8,
            "provenance": build_provenance("linguistic", "repetition"),
            "explanation": "Degree of repeated tokens"
        },
        {
            "name": "capitalization_abuse",
            "family": "linguistic",
            "value": capitalization_abuse,
            "severity": normalize_score(capitalization_abuse),
            "confidence": 0.8,
            "provenance": build_provenance("linguistic", "casing"),
            "explanation": "Uppercase character ratio"
        },
        {
            "name": "entropy_score",
            "family": "structural",
            "value": entropy_score,
            "severity": entropy_score,
            "confidence": 0.7,
            "provenance": build_provenance("structural", "entropy"),
            "explanation": "Randomness of character distribution"
        },
        {
            "name": "input_anomaly_flag",
            "family": "structural",
            "value": entropy_score > 0.9,
            "severity": normalize_score(entropy_score),
            "confidence": 0.6,
            "provenance": build_provenance("structural", "anomaly"),
            "explanation": "Flags unusually random input"
        }
    ]

    return {
        "version": "1.0",
        "signals": signals
    }
