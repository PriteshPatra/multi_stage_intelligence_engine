import sys
import os
import pytest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.extractor import extract_intelligence
from engine.validation import ValidationError


def test_basic_extraction_returns_signals():
    result = extract_intelligence("Hello world")

    assert "signals" in result
    assert isinstance(result["signals"], list)
    assert len(result["signals"]) > 0


def test_extraction_signal_structure():
    result = extract_intelligence("HELLO HELLO")

    signal = result["signals"][0]

    required_fields = {
        "name",
        "family",
        "value",
        "severity",
        "confidence",
        "provenance",
        "explanation"
    }

    assert required_fields.issubset(signal.keys())


def test_empty_string_allowed():
    result = extract_intelligence("")

    assert "signals" in result
    assert isinstance(result["signals"], list)


def test_invalid_input_none_raises_error():
    with pytest.raises(ValidationError):
        extract_intelligence(None)


def test_input_length_exceeded_raises_error():
    long_text = "A" * 20000

    with pytest.raises(ValidationError):
        extract_intelligence(long_text)
