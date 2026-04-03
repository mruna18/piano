import numpy as np
from scipy.io.wavfile import write

sample_rate = 44100
duration = 1  # seconds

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

# Semitone offset from C for each file (12-TET: multiply by 2**(n/12))
NATURALS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
SHARPS = {"C#": 1, "D#": 3, "F#": 6, "G#": 8, "A#": 10}


def hz_from_semitones(n: int) -> float:
    return BASE_HZ * (2 ** (n / 12))


t = np.linspace(0, duration, int(sample_rate * duration), False)

all_notes = {name: hz_from_semitones(semi) for name, semi in NATURALS.items()}
all_notes.update({name: hz_from_semitones(semi) for name, semi in SHARPS.items()})

for name, frequency in all_notes.items():
    note = np.sin(frequency * t * 2 * np.pi)
    audio = note * (2**15 - 1) / np.max(np.abs(note))
    audio = audio.astype(np.int16)
    write(f"{name}.wav", sample_rate, audio)

order = list(NATURALS) + list(SHARPS)
print("Wrote:", ", ".join(f"{n}.wav" for n in order))
