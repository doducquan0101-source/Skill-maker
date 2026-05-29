# Production Notes — reference for `/cook`

This is the grounding knowledge `/cook` draws on so its output is
**specific, not generic**. It's seeded with general production knowledge focused
on the owner's priority lanes (**rage/trap** and **experimental rap**), and is
designed to be **enriched from the owner's digital books** — see
[Enriching from books](#enriching-from-books).

> The skill should treat these as *starting heuristics, not rules*. Deliberately
> break them for character. Genericness comes from defaults left untouched;
> identity comes from intentional deviation.

---

## Universal anti-generic levers

1. **Ground every choice.** Tie the kick pattern, key, and tempo to the
   session's stated mood/reference — never a blank-slate preset.
2. **Humanize.** Apply swing and small timing/velocity variation; avoid
   dead-quantized grids unless the style demands rigidity.
3. **Contrast across the arrangement.** Sections must differ (density, register,
   filtering), or the loop just repeats.
4. **One signature move per beat.** A detuned slide, an off-grid hat burst, a
   pitched vocal stab — one memorable hook beats ten safe choices.
5. **Leave space.** Especially in rap: the beat serves a vocal that doesn't
   exist yet. Carve a pocket.

---

## Lane: Rage / Trap

**Tempo.** Trap commonly notated at **130–160 BPM** but *felt* in half-time
(65–80). Rage often **150–165**. Pick the felt-tempo with the user.

**Drums.**
- **Kick + 808 are the same gesture.** The 808 *is* the bassline — tune it to the
  track's key (root note), and let it glide/slide between notes (portamento) for
  the sliding low-end. Distort/saturate it for rage.
- **Snare/clap** on beat 3 (half-time backbeat). Layer a clap + snare; add a short
  room tail. Occasional double-time snare fills before section changes.
- **Hi-hats** are the motion: 16th-note base with **triplet rolls** (1/8T, 1/16T,
  1/32T bursts), velocity ramps, and pitch automation on rolls. Pan/spread for
  width.
- **Open hats / crash** to punctuate phrase ends.

**Harmony / melody.**
- Sparse, **dark minor** tonalities (natural/harmonic minor, Phrygian for menace).
- Rage leans on **detuned/super-saw leads**, distorted synths, simple 2–4 note
  motifs played high and bright against the dark low end.
- Trap melodic loops: bells, plucks, pitched vocal chops, or detuned keys; often
  a 2-bar loop with a fill on the 4th bar.

**Mix feel (in-engine).** 808 loud and centered; hats bright and wide; lead cuts
through with saturation; everything else makes room for the 808 and the (future)
vocal. Aim loud but **no clipping** on the master.

**Arrangement (full track, ~2.5–3.5 min).**
`Intro (atmos + filtered loop, 4–8 bars)` → `Verse/Drop A (full drums + 808)` →
`Hook (add lead/hook melody, biggest energy)` → `Verse B (strip an element for
contrast)` → `Hook` → `Bridge/Switch-up (tempo-half, filter, or beat switch)` →
`Final Hook` → `Outro (filter down / drop drums)`.

---

## Lane: Experimental rap

**Mindset.** Break the grid on purpose. The "rules" above are raw material to
subvert.

**Rhythm.**
- **Polymeter / odd groupings** (5- or 7-against-4 kicks, 3-over-4 hats) for
  lurching, off-kilter motion. Claude Collider supports polymetric sequencing.
- **Glitch / micro-edits:** stutters, gates, retriggers, granular bursts.
- Swing extremes, dropped beats, sudden silences as rhythmic events.

**Sound.**
- Texture over polish: noise floors, tape/vinyl artifacts, granular clouds,
  resampled/bit-crushed elements, detuned and dissonant intervals.
- Unconventional drum sources (pitched found-sound, granular hits) over clean
  one-shots.

**Harmony.** Free use of dissonance, chromatic motion, drones, microtonal-ish
detuning. A static drone bed under shifting rhythmic chaos is a reliable move.

**Arrangement.** Abandon verse/hook symmetry. Through-composed evolution, abrupt
beat switches, sections of unequal length, dynamic extremes (near-silence →
wall-of-sound). Contrast is still the goal; predictability is the enemy.

---

## Adjacent lanes (supported, flexible)

- **Boom-bap / soul-sample (sample-heavy, dormant for now):** ~85–95 BPM, swung
  MPC-style drums, chopped/filtered soul or jazz samples, vinyl dust. Activates
  once the user supplies samples (`scripts/sample_prep.py` + `cc_sample`).
- **Ambient / cloud rap:** lush evolving pads, drones, reverb-drenched space,
  sparse drums; slow movement; sits well in pure synthesis.

---

## Full-arrangement checklist (used by `/cook` self-check)

- [ ] Tempo + key chosen and tied to the stated mood/reference
- [ ] 808/bass tuned to the key; slides/saturation match the lane
- [ ] Hats carry motion (rolls/variation), not a static 16th wall
- [ ] At least 4 distinct sections with real contrast (density/register/filter)
- [ ] One clear signature move
- [ ] Space left for a vocal (rap lanes)
- [ ] Two runs of the same brief would come out audibly different
- [ ] Master is loud but not clipping

---

## Enriching from books

The owner has digital production books to use as the authoritative source. When
provided, distill them into this file under per-topic headings (e.g. *808
tuning*, *trap hat programming*, *arrangement*, *mixing*) and **cite the book +
chapter** inline so the skill can reference grounded technique. Until then,
`/cook` falls back to the general knowledge above.

> **To enrich:** drop the book files (PDF/EPUB) somewhere in the repo or tell
> Claude their path, and confirm it's OK to read them. Claude will expand the
> relevant sections here and mark them as book-sourced.

<!-- BOOK-SOURCED NOTES BELOW (appended as books are ingested) -->
