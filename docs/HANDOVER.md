# HANDOVER — `/cook` experimental rap beat production

> **For the local Claude Code instance picking this up cold, and for the owner.**
> This file is self-contained: everything needed to set up and run the project is
> here or linked from here. Read it first.

---

## 1. What this project is

A Claude Code skill, **`/cook`**, that turns Claude into an experimental rap
producer. It programs drums, basslines, melodies, and **full arrangements** in
real time by driving a live **SuperCollider** audio engine through the
**[Claude Collider](https://github.com/jeremyruppel/claude-collider)** MCP server,
narrating its production choices as it goes.

- **Priority lanes:** rage/trap and experimental rap (also boom-bap, ambient,
  cloud rap).
- **Owner is an experienced beat-maker** (FL Studio / Ableton / Adobe Audition),
  evaluating how far Claude can go with music — so explanations are welcome.
- **OS:** Windows. **Cost constraint:** free / no new subscription.

## 2. The two hard constraints (read before doing anything)

1. **Claude cannot hear its own output.** It drives the engine "blind." The
   **owner is the ears** — `/cook` plays, the owner reacts ("more swing, darker
   pad"), Claude adjusts. This live loop is the whole point of running locally.
2. **Windows support for Claude Collider is unproven** (its docs target
   macOS/Linux). SuperCollider + Node both run on Windows, so it *should* work,
   but `docs/SETUP-claude-collider.md` has a **verification gate**. If it won't
   boot, fall back to **Strudel** (browser-based) — `/cook` works unchanged with
   either engine.

## 3. Current state — what's already built and pushed

Branch: **`claude/music-production-capabilities-rk3FS`** (not merged to main).

```
.claude/commands/cook.md           # the /cook skill (creative core + interview + workflow)
docs/SETUP-claude-collider.md      # Windows setup + verification gate + Strudel fallback
docs/reference/production-notes.md # grounding knowledge, distilled + cited from 9 books
docs/HANDOVER.md                   # this file
scripts/sample_prep.py             # analyze/chop samples + vocal chops (dormant until samples exist)
scripts/export_stems.py            # bounce stems + export MIDI for finishing in a DAW
README.md, .gitignore              # overview; book files are never committed
```

**Validated already** (in a headless Linux sandbox; real-time audio + the Windows
install are validated on the owner's machine via the setup guide):
- SuperCollider 3.13 synthesizes audio headless (NRT render to a valid WAV).
- Claude Collider builds (`tsc`) and its unit tests pass.
- `export_stems.py` produces a valid multitrack MIDI; `sample_prep.py`
  analyze/chop/pitch works.

## 4. Locked decisions (the owner's preferences — honor these)

| Topic | Decision |
|---|---|
| Engine | SuperCollider + Claude Collider; **verify first, Strudel fallback** |
| Sound (Phase 1) | **Synthesis-first**, rap-focused: priorities **rage/trap + experimental** |
| Output target | **Full arrangements** (intro/verse/hook/outro), not just loops |
| Samples/vocals | None yet → sample + **vocal-chop** branch built but **dormant** |
| Vocals | beats + **vocal chops only** (no full vocal mixing) |
| Mix/master | **Balanced levels + loudness target in-engine** (simple) |
| Output destinations | Stay in engine (record) **and** export stems/MIDI for a DAW |
| Interaction | One **`/cook`** command, **teaching narration ON** (explain choices) |

## 5. Architecture (so this can grow to other DAWs)

`/cook` separates a **portable creative core** (musical reasoning: rhythm,
harmony, arrangement, sample analysis) from a thin **engine adapter** (the actual
commands that drive Claude Collider). To add an **FL Studio** (`geezoria/
FLStudioMCP`) or **Ableton** (`ahujasid/ableton-mcp`) adapter later, you write a
new adapter + setup doc and reuse the entire creative core — no rewrite.

## 6. Setup — the exact first moves

**You're already in a clone of this repo** (if not: clone it, `git checkout
claude/music-production-capabilities-rk3FS`, open Claude Code in the folder).

1. **Manual installs (the owner does these — GUI downloads):**
   - SuperCollider → <https://supercollider.github.io/downloads>
   - Node.js LTS → <https://nodejs.org>
2. **Claude does the rest** (with the owner approving each command) by following
   `docs/SETUP-claude-collider.md`:
   - clone Claude Collider, `npm install`, `npm run build`
   - copy the `ClaudeCollider` quark into `%LOCALAPPDATA%\SuperCollider\Extensions`
   - register the MCP: `claude mcp add -t stdio -s project -e CC_SAMPLES_PATH=... -e CC_RECORDINGS_PATH=... claude-collider -- node <path>\dist\index.js`
3. **Restart Claude Code** so the `claude-collider` MCP server loads.

Key env vars: `CC_SAMPLES_PATH`, `CC_RECORDINGS_PATH`, `SCLANG_PATH` (if sclang
isn't auto-found), `SC_BOOT_TIMEOUT` (raise to `20000` on slow machines).

## 7. Verification gate (do not skip)

In a Claude Code session in this repo, after restart:
1. `/mcp` → `claude-collider` shows connected (`cc_execute`, `cc_status`,
   `cc_control`, `cc_recording`, …).
2. Ask: *"Use `cc_status` to list synths, then `cc_execute` to play a single kick,
   then stop."* → you should **hear** a kick (first call auto-boots the server).
3. Ask: *"`cc_recording` start, play 2 bars of four-on-the-floor kick, stop, stop
   recording."* → confirm a `.wav` in `CC_RECORDINGS_PATH`.

**Pass → run `/cook`.** **Fail on Windows → use the Strudel fallback** in the
setup guide; tell `/cook` which engine you verified.

## 8. Running `/cook`

Type `/cook`. It will: discover engine capabilities (`cc_status`), interview you
(lane / felt-tempo / key+mood / length), then build drums → bass/808 → lead →
pads → fx, **narrating each choice**, assemble a full arrangement, balance levels
in-engine, and record. It runs a non-generic self-check before finishing.
Optionally `scripts/export_stems.py` bounces stems + a MIDI sketch for a DAW.

## 9. Grounding knowledge — `docs/reference/production-notes.md`

This is what keeps output **specific, not generic** — read it before composing.
It's distilled and **cited from 9 books**:

- **Tier 1:** Mixing Secrets (Senior) · Music Theory for Computer Musicians
  (Hewitt) · The SuperCollider Book
- **Tier 2:** Dance Music Manual (Snoman) · Making Beats (Schloss)
- **Tier 3:** The Computer Music Tutorial · Microsound · Composing Electronic
  Music (Roads) · Designing Sound (Farnell)

Highlights it encodes: 808-as-bassline + low-end discipline (HPF everything but
kick/808), the **4:1 sidechain "pump"** recipe, Phrygian/harmonic-minor mood
mapping, 808-to-root tuning, the **"always flip it / no biting"** sample ethic,
SuperCollider `Pbind`/`Pdef`/`GrainBuf` idioms, and FM/waveshaping for rage
timbres. **Book source files are gitignored (copyright)** — only the notes live in
the repo.

## 10. Dormant & future work

- **Sample + vocal-chop branch:** built but inactive until the owner supplies
  audio. Point `CC_SAMPLES_PATH` at a folder of chops; use `scripts/sample_prep.py`
  (`analyze`/`chop`/`pitch`, with formant-correct pitch for vocal chops) and
  `cc_sample` to load them. Then `/cook`'s sample branch activates.
- **Other DAW adapters** (FL Studio / Ableton) — see Architecture (§5).
- **Deeper offline mastering** (LUFS/spectral via `librosa`) — out of scope now,
  documented as a later option.

## 11. First thing the local Claude should do

1. Read `docs/SETUP-claude-collider.md` and this file.
2. Confirm with the owner whether SuperCollider + Node are installed; if not, give
   them the two download links (§6).
3. Offer to run the remaining setup commands from the guide (with approval).
4. After restart, run the §7 verification gate.
5. Then `/cook`.
