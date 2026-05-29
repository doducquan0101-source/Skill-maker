# Skill-maker

A collection of Claude Code skills (slash commands in `.claude/commands/`).

- **`/cook`** — live experimental rap beat production (this document)
- **`/tiktok-script`** — TikTok scriptwriter

---

## `/cook` — make beats with Claude, live

`/cook` turns Claude Code into an experimental rap producer that programs drums,
basslines, melodies, and **full arrangements** in real time through a live
**SuperCollider** audio engine (via the [Claude Collider](https://github.com/jeremyruppel/claude-collider)
MCP), narrating its production choices as it goes. Priority lanes: **rage/trap**
and **experimental rap**; also fluent in boom-bap, ambient, and cloud rap.

### The one honest limitation

Claude **cannot hear** its own output. It drives the engine "blind" — *you* are
the ears. The workflow is built around that: it plays, you react ("more swing,
darker pad"), it adjusts. That live loop is why this runs locally, not in the cloud.

### What's realistic per DAW (why we chose this stack)

| Path | Live control? | Cost | Notes |
|---|---|---|---|
| **SuperCollider + Claude Collider** (chosen) | ✅ real-time, free | free | Synthesis + native sample tools; best fit for *experimental* beats. |
| FL Studio (`geezoria/FLStudioMCP`) | ✅ real-time | own FL | Windows-only, needs FL 2024/2025. A future adapter. |
| Ableton (`ahujasid/ableton-mcp`) | ✅ mature | paid | MIDI + stock devices only; weak VST control. A future adapter. |
| Adobe Audition | ⚠️ minimal | — | No real scripting DSP; offline only. |

The skill separates a **portable creative core** (musical reasoning) from a thin
**engine adapter**, so an FL Studio or Ableton adapter can be added later without
rewriting the creative workflow.

---

## Quickstart

1. **Set up the engine (one time):** follow [`docs/SETUP-claude-collider.md`](docs/SETUP-claude-collider.md).
   It includes a Windows **verification gate** and a browser-based **Strudel
   fallback** if Claude Collider won't run on your machine.
2. **Make a beat:** run `/cook` in Claude Code and answer the short interview
   (lane, tempo, key/mood, length). It builds, narrates, and you steer by ear.
3. **Keep it / hand off:** the take is recorded to your `CC_RECORDINGS_PATH`; use
   `scripts/export_stems.py` to bounce stems + a MIDI sketch for finishing in a DAW.

---

## Repo layout

```
.claude/commands/cook.md          # the /cook skill (creative core + interview + workflow)
docs/SETUP-claude-collider.md     # Windows setup + verification gate + Strudel fallback
docs/reference/production-notes.md # grounding knowledge (enriched from the owner's books)
scripts/sample_prep.py            # analyze + chop samples / vocal chops (dormant until samples exist)
scripts/export_stems.py           # bounce stems + export MIDI for a DAW
```

Sample/vocal-chop support is built but **dormant** until you supply audio — point
`CC_SAMPLES_PATH` at a folder of chops and `/cook` activates the sample branch.

---

## Validation status

Verified in a headless Linux sandbox (real-time audio playback and the Windows
install are validated on your own machine via the setup guide):

- ✅ SuperCollider 3.13 synthesizes audio headless (NRT render to a valid WAV).
- ✅ Claude Collider builds (`tsc`) and its unit tests pass.
- ✅ `export_stems.py` produces a valid multitrack MIDI file.
- ✅ `sample_prep.py` analyzes/chops audio (librosa).

---

## Production knowledge

`docs/reference/production-notes.md` grounds `/cook` so output is specific, not
generic. It's seeded with general knowledge and designed to be enriched from the
owner's production books — the **book files themselves are gitignored** (copyright);
only distilled, cited notes are committed.
