#!/usr/bin/env python3
"""sample_prep.py — analyze and chop audio for /cook (Claude Collider).

STATUS: dormant until the user supplies samples. It exists so the sample +
vocal-chop branch of /cook is ready the moment material arrives.

What it does
------------
1. Analyzes a source audio file: tempo (BPM), estimated key, and onset/transient
   positions (via librosa).
2. Chops the file into slices — either by detected onsets ("transient" mode) or
   into N equal pieces ("grid" mode) — and writes them as WAVs.
3. Optional vocal-chop helper: pitch-shift a slice by semitones.

The output slice folder is meant to be pointed at by CC_SAMPLES_PATH (or copied
there) so Claude Collider's `cc_sample` tool can load and play the chops.

Usage
-----
  python scripts/sample_prep.py analyze input.wav
  python scripts/sample_prep.py chop input.wav --mode transient --out slices/
  python scripts/sample_prep.py chop input.wav --mode grid --pieces 16 --out slices/
  python scripts/sample_prep.py pitch slices/slice_03.wav --semitones 5 --out slices/

Dependencies (install on the local machine):
  pip install librosa soundfile numpy
"""
from __future__ import annotations

import argparse
import os
import sys


def _require(modules: list[str]):
    """Import optional heavy deps lazily with a friendly error."""
    missing = []
    mods = {}
    for name in modules:
        try:
            mods[name] = __import__(name)
        except ImportError:
            missing.append(name)
    if missing:
        sys.exit(
            "Missing dependencies: {}\nInstall with:\n  pip install librosa soundfile numpy".format(
                ", ".join(missing)
            )
        )
    return mods


_PITCH_CLASSES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]


def estimate_key(y, sr, librosa):
    """Rough major/minor key estimate via chroma + Krumhansl-style correlation."""
    import numpy as np

    chroma = librosa.feature.chroma_cqt(y=y, sr=sr)
    profile = chroma.mean(axis=1)
    # Krumhansl-Schmuckler key profiles
    maj = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
    minr = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])
    best = (None, -1.0)
    for i in range(12):
        for name, prof in (("major", maj), ("minor", minr)):
            rolled = np.roll(prof, i)
            corr = float(np.corrcoef(profile, rolled)[0, 1])
            if corr > best[1]:
                best = ("{} {}".format(_PITCH_CLASSES[i], name), corr)
    return best[0]


def cmd_analyze(args):
    mods = _require(["librosa", "numpy"])
    librosa, np = mods["librosa"], mods["numpy"]
    y, sr = librosa.load(args.input, sr=None, mono=True)
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    tempo = float(np.ravel(tempo)[0])  # librosa may return a 1-element array
    onsets = librosa.onset.onset_detect(y=y, sr=sr, units="time")
    key = estimate_key(y, sr, librosa)
    dur = librosa.get_duration(y=y, sr=sr)
    print("File:        {}".format(args.input))
    print("Duration:    {:.2f}s   Sample rate: {} Hz".format(dur, sr))
    print("Tempo:       {:.1f} BPM (est.)".format(float(tempo)))
    print("Key:         {} (est.)".format(key))
    print("Onsets:      {} transients detected".format(len(onsets)))
    if len(onsets):
        preview = ", ".join("{:.2f}".format(t) for t in onsets[:12])
        print("First hits:  {}{}".format(preview, " ..." if len(onsets) > 12 else ""))


def _write_slices(y, sr, bounds, out_dir, soundfile):
    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for i in range(len(bounds) - 1):
        start, end = bounds[i], bounds[i + 1]
        if end <= start:
            continue
        path = os.path.join(out_dir, "slice_{:02d}.wav".format(i))
        soundfile.write(path, y[start:end], sr)
        paths.append(path)
    return paths


def cmd_chop(args):
    mods = _require(["librosa", "soundfile", "numpy"])
    librosa, soundfile = mods["librosa"], mods["soundfile"]
    import numpy as np

    y, sr = librosa.load(args.input, sr=None, mono=True)
    if args.mode == "transient":
        frames = librosa.onset.onset_detect(y=y, sr=sr, units="samples", backtrack=True)
        bounds = np.concatenate(([0], frames, [len(y)]))
        bounds = np.unique(bounds.astype(int))
    else:  # grid
        bounds = np.linspace(0, len(y), args.pieces + 1).astype(int)
    paths = _write_slices(y, sr, bounds, args.out, soundfile)
    print("Wrote {} slices to {}".format(len(paths), args.out))
    print("Point CC_SAMPLES_PATH at this folder (or copy in), then `cc_sample` reload.")


def cmd_pitch(args):
    mods = _require(["librosa", "soundfile"])
    librosa, soundfile = mods["librosa"], mods["soundfile"]
    y, sr = librosa.load(args.input, sr=None, mono=True)
    shifted = librosa.effects.pitch_shift(y=y, sr=sr, n_steps=args.semitones)
    os.makedirs(args.out, exist_ok=True)
    base = os.path.splitext(os.path.basename(args.input))[0]
    sign = "+" if args.semitones >= 0 else ""
    path = os.path.join(args.out, "{}_pitch{}{}.wav".format(base, sign, args.semitones))
    soundfile.write(path, shifted, sr)
    print("Wrote {}".format(path))


def main(argv=None):
    p = argparse.ArgumentParser(description="Analyze and chop audio for /cook.")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("analyze", help="Print tempo, key, and onset info.")
    a.add_argument("input")
    a.set_defaults(func=cmd_analyze)

    c = sub.add_parser("chop", help="Slice the file into WAVs.")
    c.add_argument("input")
    c.add_argument("--mode", choices=["transient", "grid"], default="transient")
    c.add_argument("--pieces", type=int, default=16, help="Slices for grid mode.")
    c.add_argument("--out", default="slices", help="Output folder.")
    c.set_defaults(func=cmd_chop)

    pi = sub.add_parser("pitch", help="Pitch-shift a slice (vocal chops).")
    pi.add_argument("input")
    pi.add_argument("--semitones", type=float, required=True)
    pi.add_argument("--out", default="slices")
    pi.set_defaults(func=cmd_pitch)

    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
