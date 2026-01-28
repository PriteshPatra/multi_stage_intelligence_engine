import sys
import os
import time

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from engine.extractor import extract_intelligence
from engine.fusion.fusion_v1 import fuse_signals_v1


text = "This is a normal sentence for benchmarking."

start = time.perf_counter()
raw = extract_intelligence(text)
fused = fuse_signals_v1(raw["signals"])
end = time.perf_counter()

print("Small input time:", round(end - start, 6), "seconds")
