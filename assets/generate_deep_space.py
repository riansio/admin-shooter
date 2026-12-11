"""Generate the repository's 90-second outer-space ambience."""
from pathlib import Path
import math
import random
import struct
import wave

DURATION = 90
SAMPLE_RATE = 22050
OUTPUT = Path(__file__).with_name("deep_space.wav")

rng = random.Random(4217)
with wave.open(str(OUTPUT), "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(SAMPLE_RATE)
    frames = bytearray()
    for i in range(DURATION * SAMPLE_RATE):
        t = i / SAMPLE_RATE
        drone = sum(math.sin(2 * math.pi * f * t) for f in (42.0, 63.0, 84.0))
        drift = math.sin(2 * math.pi * 0.035 * t) * 0.45
        noise = (rng.random() * 2 - 1) * 0.055
        shimmer = math.sin(2 * math.pi * (180 + 25 * math.sin(2 * math.pi * 0.04 * t)) * t) * 0.018
        envelope = min(1.0, t / 3.0, (DURATION - t) / 3.0)
        value = int(max(-32768, min(32767, (drone * 1450 + drift * 350 + noise * 900 + shimmer * 600) * envelope)))
        frames += struct.pack("<h", value)
    wav.writeframes(frames)

print(f"Created {OUTPUT} ({OUTPUT.stat().st_size} bytes)")
