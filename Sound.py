import numpy as np
from scipy.io.wavfile import write

sample_rate = 44100
duration = 2.0  # long hold OK; piano.py fades out on key release

# Indian sur (Sargam) ↔ Western (one octave, Sa = C) ↔ file name
# | Sargam | Western | File     |
# | Sa     | C       | C.wav    |
# | Re     | D       | D.wav    |
# | Ga     | E       | E.wav    |
# | Ma     | F       | F.wav    |
# | Pa     | G       | G.wav    |
# | Dha    | A       | A.wav    |
# | Ni     | B       | B.wav    |
#
# Western sharps (same octave, 12-tone equal temperament) — black keys on a piano:
# C#.wav  D#.wav  F#.wav  G#.wav  A#.wav  (no E#/B# in one octave)

BASE_HZ = 261.63  # Sa / C4

NATURALS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SHARPS = {"C#": 1, "D#": 3, "F#": 6, "G#": 8, "A#": 10}


def hz_from_semitones(n: int) -> float:
    return BASE_HZ * (2 ** (n / 12))


def smooth_envelope(num_samples: int, sample_rate: int) -> np.ndarray:
    """Raised-cosine attack/release — soft attack; tail for natural release when held."""
    attack = min(int(0.035 * sample_rate), num_samples // 5)
    release = min(int(0.45 * sample_rate), num_samples // 3)
    env = np.ones(num_samples, dtype=np.float64)
    if attack > 1:
        env[:attack] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, attack))
    if release > 1:
        env[-release:] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, release))
    return env


def sweet_tone(frequency: float, t: np.ndarray) -> np.ndarray:
    """
    Warm tone: fundamental + soft overtones (not a naked sine).
    Keeps levels low so pygame mixer has headroom and does not clip.
    """
    ph = 2 * np.pi * frequency * t
    # Softer overtones — less “buzzy”, more mellow when held
    y = (
        1.0 * np.sin(ph)
        + 0.12 * np.sin(2 * ph)
        + 0.045 * np.sin(3 * ph)
        + 0.018 * np.sin(4 * ph)
        + 0.008 * np.sin(5 * ph)
    )
    peak = np.max(np.abs(y))
    if peak > 0:
        y = y / peak
    return y.astype(np.float64)


t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
env = smooth_envelope(len(t), sample_rate)

# Leave headroom (~ -2.5 dB) so multiple keys / mixer resample does not distort
PEAK = (2**15 - 1) * 0.68

all_notes = {name: hz_from_semitones(semi) for name, semi in NATURALS.items()}
all_notes.update({name: hz_from_semitones(semi) for name, semi in SHARPS.items()})

for name, frequency in all_notes.items():
    note = sweet_tone(frequency, t) * env
    peak = np.max(np.abs(note))
    if peak > 0:
        note = note / peak
    audio = (note * PEAK).astype(np.int16)
    write(f"{name}.wav", sample_rate, audio)

order = list(NATURALS) + list(SHARPS)
print("Wrote:", ", ".join(f"{n}.wav" for n in order))
