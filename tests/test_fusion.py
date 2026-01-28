import sys
import os

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.extractor import extract_intelligence
from engine.fusion.fusion_v1 import fuse_signals_v1


def test_fusion_groups_by_family():
    raw = extract_intelligence("HELLO HELLO HELLO")
    fused = fuse_signals_v1(raw["signals"])

    assert isinstance(fused, dict)
    assert "linguistic" in fused
    assert "structural" in fused


def test_fusion_preserves_signal_fields():
    raw = extract_intelligence("Hello World")
    fused = fuse_signals_v1(raw["signals"])

    signal = fused["linguistic"][0]

    assert "name" in signal
    assert "family" in signal
    assert "value" in signal
    assert "confidence" in signal
    assert "severity" in signal
    assert "provenance" in signal
    assert "explanation" in signal


def test_fusion_merges_same_signal_name():
    raw = extract_intelligence("HELLO HELLO HELLO")
    fused = fuse_signals_v1(raw["signals"])

    names = [s["name"] for s in fused["linguistic"]]

    assert len(names) == len(set(names))


def test_fusion_output_is_deterministic():
    raw1 = extract_intelligence("HELLO HELLO")
    raw2 = extract_intelligence("HELLO HELLO")

    fused1 = fuse_signals_v1(raw1["signals"])
    fused2 = fuse_signals_v1(raw2["signals"])

    assert fused1 == fused2
