# Sargam Piano

A small **Python + pygame** on-screen piano: **Western note names** and **Indian Sargam** (Sa Re Ga …) on the keys. **Sa** is fixed to **middle C** (C4).

## Features

- One octave of **white keys** (C–B) and **black keys** (C#, D#, F#, G#, A#)
- **Soft synth** tones generated with NumPy/SciPy (harmonics + envelope)
- **Release to stop**: letting go of a key fades the note out so short taps do not ring for the full sample length
- **Key repeat** ignored so Windows autorepeat does not retrigger notes

## Requirements

- Python 3.10+ (tested with 3.12)
- [pygame](https://www.pygame.org/)
- [NumPy](https://numpy.org/) and [SciPy](https://scipy.org/) (for `Sound.py` only)

Install dependencies:

```bash
pip install pygame numpy scipy
```

## Quick start

1. **Generate or refresh the `.wav` files** (run from the project folder so files land next to `piano.py`):

   ```bash
   python Sound.py
   ```

2. **Run the piano**:

   ```bash
   python piano.py
   ```

Close the window to quit.

## Keyboard map

| Key | Western | Sargam (shuddh, Sa = C) |
|-----|---------|-------------------------|
| A | C | Sa |
| S | D | Re |
| D | E | Ga |
| F | F | Ma |
| G | G | Pa |
| H | A | Dha |
| J | B | Ni |

**Black keys (sharps):**

| Key | Note |
|-----|------|
| W | C# |
| E | D# |
| T | F# |
| Y | G# |
| U | A# |

*(There is no black key between E–F or B–C on a piano, so there are five sharp files, not seven.)*

## Project layout

| File | Role |
|------|------|
| `piano.py` | UI, keyboard input, sound playback |
| `Sound.py` | Builds `C.wav` … `B.wav` and `C#.wav` … `A#.wav` |
| `*.wav` | Generated audio (recreated by running `Sound.py`) |

## Tips

- Run `python piano.py` from the **same directory** as the `.wav` files (paths are relative).
- For melodies with **short notes**, lift each key quickly; **hold** for longer notes.
- To change timbre, length, or tuning, edit `Sound.py` and run it again to overwrite the WAVs.

## License

Personal / educational project. Pygame, NumPy, and SciPy have their own licenses when you distribute software that bundles them.
