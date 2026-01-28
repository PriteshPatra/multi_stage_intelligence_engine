import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.extractor import extract_intelligence


def test_high_entropy_input_flags_anomaly():
    random_text = "".join(chr(i % 256) for i in range(1000))

    result = extract_intelligence(random_text)

    anomaly = next(
        s for s in result["signals"]
        if s["name"] == "input_anomaly_flag"
    )

    assert anomaly["value"] is True
