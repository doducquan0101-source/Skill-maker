#!/usr/bin/env python3
"""export_stems.py — hand a /cook idea off to a DAW.

Two jobs, so a beat made in Claude Collider can be finished/mixed in FL Studio,
Ableton, etc.:

1. `midi`  — turn a simple JSON beat-spec into a multitrack MIDI file you can
             drag into any DAW (one MIDI track per instrument).
2. `stems` — collect/normalize rendered element WAVs into a tidy stems folder
             (consistent peak level, sorted names) for import as audio tracks.

Beat-spec JSON schema (times are in BEATS; tempo in BPM)
--------------------------------------------------------
  {
    "tempo": 150,
    "tracks": [
      {
        "name": "808",
        "channel": 0,
        "notes": [
          {"pitch": 41, "start": 0.0, "dur": 0.5, "vel": 112},
          {"pitch": 41, "start": 1.0, "dur": 0.75, "vel": 100}
        ]
      }
    ]
  }

Usage
-----
  python scripts/export_stems.py midi beat_spec.json --out beat.mid
  python scripts/export_stems.py stems recordings/ --out stems/ --peak -1.0

Dependencies (install on the local machine):
  pip install mido            # for `midi`
  pip install pydub           # for `stems` (also needs ffmpeg on PATH)
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

TICKS_PER_BEAT = 480


def _require(module: str, hint: str):
    try:
        return __import__(module)
    except ImportError:
        sys.exit("Missing dependency '{}'. Install with:\n  {}".format(module, hint))


def cmd_midi(args):
    mido = _require("mido", "pip install mido")
    from mido import Message, MetaMessage, MidiFile, MidiTrack, bpm2tempo

    with open(args.input) as f:
        spec = json.load(f)

    tempo = int(spec.get("tempo", 120))
    mid = MidiFile(ticks_per_beat=TICKS_PER_BEAT)

    # Tempo/meta on its own conductor track.
    meta = MidiTrack()
    meta.append(MetaMessage("set_tempo", tempo=bpm2tempo(tempo), time=0))
    mid.tracks.append(meta)

    for tdef in spec.get("tracks", []):
        track = MidiTrack()
        track.append(MetaMessage("track_name", name=str(tdef.get("name", "track")), time=0))
        channel = int(tdef.get("channel", 0))
        # Build absolute-time on/off events, then sort and delta-encode.
        events = []  # (tick, kind, pitch, vel)
        for n in tdef.get("notes", []):
            start = int(round(float(n["start"]) * TICKS_PER_BEAT))
            end = start + int(round(float(n["dur"]) * TICKS_PER_BEAT))
            pitch = int(n["pitch"])
            vel = int(n.get("vel", 100))
            events.append((start, 1, pitch, vel))   # note_on
            events.append((end, 0, pitch, 0))        # note_off
        events.sort(key=lambda e: (e[0], e[1]))      # offs before ons at same tick
        prev = 0
        for tick, kind, pitch, vel in events:
            delta = tick - prev
            prev = tick
            msg = "note_on" if kind == 1 else "note_off"
            track.append(Message(msg, note=pitch, velocity=vel, channel=channel, time=delta))
        mid.tracks.append(track)

    mid.save(args.out)
    n_tracks = len(spec.get("tracks", []))
    print("Wrote {} ({} instrument tracks, {} BPM).".format(args.out, n_tracks, tempo))


def cmd_stems(args):
    AudioSegment = _require("pydub", "pip install pydub  (and install ffmpeg)").AudioSegment

    os.makedirs(args.out, exist_ok=True)
    files = sorted(
        f for ext in ("wav", "aif", "aiff", "flac")
        for f in glob.glob(os.path.join(args.indir, "*." + ext))
    )
    if not files:
        sys.exit("No audio files found in {}".format(args.indir))

    for i, path in enumerate(files):
        seg = AudioSegment.from_file(path)
        # Normalize to target peak (dBFS). seg.max_dBFS is the current peak.
        if seg.max_dBFS != float("-inf"):
            seg = seg.apply_gain(args.peak - seg.max_dBFS)
        base = os.path.splitext(os.path.basename(path))[0]
        out = os.path.join(args.out, "{:02d}_{}.wav".format(i, base))
        seg.export(out, format="wav")
        print("  {}  ->  {}".format(os.path.basename(path), out))
    print("Wrote {} stems to {} (peak {} dBFS).".format(len(files), args.out, args.peak))


def main(argv=None):
    p = argparse.ArgumentParser(description="Export /cook ideas to a DAW (MIDI + stems).")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("midi", help="JSON beat-spec -> multitrack MIDI.")
    m.add_argument("input", help="Beat-spec JSON file.")
    m.add_argument("--out", default="beat.mid")
    m.set_defaults(func=cmd_midi)

    s = sub.add_parser("stems", help="Normalize/collect rendered WAVs into a stems folder.")
    s.add_argument("indir", help="Folder of rendered element audio.")
    s.add_argument("--out", default="stems")
    s.add_argument("--peak", type=float, default=-1.0, help="Target peak in dBFS.")
    s.set_defaults(func=cmd_stems)

    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
