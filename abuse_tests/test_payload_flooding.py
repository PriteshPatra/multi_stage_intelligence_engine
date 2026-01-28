import sys
import os
import pytest

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.extractor import extract_intelligence
from engine.validation import ValidationError


def test_rejects_very_long_input():
    text = "A" * 20000

    with pytest.raises(ValidationError):
        extract_intelligence(text)
