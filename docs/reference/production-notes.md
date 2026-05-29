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
provided, distill them into this file under per-topic headings and **cite the
book + chapter** inline so the skill can reference grounded technique.

**Ingested so far:**
- *Mixing Secrets for the Small Studio* — Mike Senior (MS) [Tier 1]
- *Music Theory for Computer Musicians* — Michael Hewitt (MTCM) [Tier 1]
- *The SuperCollider Book, 2nd ed.* — Wilson, Cottle & Collins (SCB) [Tier 1]
- *The Computer Music Tutorial, 2nd ed.* — Curtis Roads (CMT) [Tier 3]
- *Dance Music Manual, 2nd ed.* — Rick Snoman (DMM) [Tier 2]
- *Making Beats: The Art of Sample-Based Hip-Hop* — Joseph Schloss (MB) [Tier 2]
- *Microsound* — Curtis Roads [Tier 3]
- *Composing Electronic Music: A New Aesthetic* — Curtis Roads [Tier 3]
- *Designing Sound* — Andy Farnell [Tier 3]

Remaining: one more book the owner is sending — not yet ingested.

> **To enrich further:** upload the book files in chat; Claude distills + cites
> them here. Source files are gitignored (copyright) — only notes are committed.

<!-- ================= BOOK-SOURCED NOTES ================= -->

## Low end & 808s — grounded technique

*From MS Ch.3 "Low-End Damage Limitation" + the compression chapter (Ch.13).*

- **High-pass everything except kick and 808.** "Apart from the kick drum and the
  bass, there's generally not much going on below 120–150 Hz" (Phil Tan, MS Ch.3).
  HPF pads/leads/hats to clear mud and protect headroom. In SuperCollider:
  `HPF.ar(sig, 120)` on non-bass voices.
- **Keep serious sub on the fewest tracks** — ideally just the 808. Replacing
  sub-100 Hz with a dedicated sub-bass synth is "a common hip-hop and R&B trick"
  (MS Ch.3) and gives precise control of the low end. This is exactly the 808-as-
  bassline approach.
- **Too much bass *lowers* perceived loudness.** Dave Pensado: if bass is too loud,
  "every time the [kick] hits the vocal level sounds like it's dropping 3 dB"
  (MS Ch.3). Watch subsonics — they eat headroom without adding audible level.
  → For `/cook`'s in-engine loudness step: tame sub before pushing the master.
- **Sidechain "pump" is a deliberate rage/dance device.** Compressing the whole
  range from the kick transient (pumping/breathing) "lends sounds an artificial
  sense of aggression and power" and is "a standard dance-music effect" (MS Ch.13).
  Use a kick-triggered amp duck on 808/pads for the rage pump.
- **Parallel kick attack:** a second, hard-compressed kick bus with added top end
  makes it "as if the drummer was hitting it harder" (Pensado, MS Ch.13).

## EQ & mixing discipline

*From MS EQ chapter + Ch.13.*

- **Most tracks need only a high-pass filter** — if nothing's wrong, don't EQ
  (MS). Reach for EQ only to fix a defined problem.
- **Wide Q for tonal shaping, narrow Q for problems.** "I generally use very wide
  Qs on everything… narrow-bandwidth boosting takes the music out of most
  instruments" (Chuck Ainlay, MS). Use narrow **notches** only to remove specific
  dissonant resonances.
- **Multiband on drums** to compress an over-loud kick low end without pumping the
  rest of the loop (MS Ch.13).

## Harmony, key & mood

*From MTCM Ch.4 (scales) + Ch.6 (chord progressions).*

- **Mode → mood (MTCM Ch.4 "Modes and Emotions"):** Aeolian / natural minor =
  *melancholic, despairing*; **Phrygian = mystical, darker, middle-eastern** (the
  go-to for menace in rage/trap); Locrian = *unstable, uncomfortable* (sparingly,
  for dread). Pick the mode to the brief's emotion.
- **Harmonic minor** raises the 7th a semitone (step pattern `2 1 2 2 1 3 1`),
  sounding "exotic," and enables a major **dominant→tonic** resolution not
  available in natural minor (MTCM Ch.4). Useful for a tense melodic hook.
- **Progressions (MTCM Ch.6):** four chords is the common length; keep them simple
  (triads) for beats. Starting points: `i–iv–v–i`, `VI–iv–i–v`, `i–iv–VI–v`. Vary
  the **harmonic rhythm** (how often chords change per bar) for movement rather
  than adding more chords.
- **Tune the 808 to the chord root** so the bassline *is* the harmony.

## SuperCollider engine idioms

*From SCB Ch.2 (Unit Generator), Ch.6 (Events & Patterns), Ch.16 (Microsound).*

- **Synthesis (SCB Ch.2):** kick/808 = `SinOsc.ar(XLine.kr(highHz, lowHz, t))`
  through `EnvGen.kr(Env.perc(...), doneAction:2)`, with `.tanh` for saturation;
  hats = `WhiteNoise`/`LFNoise` → `HPF`/`BPF` + short perc env; filters `LPF/HPF/
  BPF/RLPF` for movement. (Validated by our headless NRT render.)
- **Sequencing (SCB Ch.6):** use **`Pbind`** with `\dur`, `\amp`, `\degree`/
  `\freq`; **`Pseq`** for repeating drum/step patterns; **`Pwhite`/`Pxrand`** for
  humanized timing/velocity variation; wrap in **`Pdef`** so patterns can be
  hot-swapped live during the jam.
- **Experimental textures (SCB Ch.16):** **`GrainBuf`/`TGrains`/`GrainSin`** for
  granular clouds and stutters; `Warp1`/`PlayBuf` for time-stretch/resample —
  the core of the experimental-rap "texture over polish" sound.

## Sound design & sample transformation — Curtis Roads (CMT)

*From CMT Ch.13 (Granular), Ch.14 (Subtractive), Ch.16 (FM), Ch.17 (Waveshaping),
Ch.31 (Pitch-Time Changing).*

- **Subtractive = rich source → filter (CMT Ch.14).** Pass a spectrally rich
  source (sawtooth, impulse train, **white noise**) through a filter that carves
  the spectrum. White noise → **colored noise** via filtering is the basis of
  hats/percussion (`WhiteNoise → HPF/BPF`); saw → `RLPF` with resonance for the
  rage lead. The cutoff is the −3 dB / half-power point.
- **Granular for experimental texture (CMT Ch.13).** A grain is ~**1–100 ms**;
  below 1 ms it's heard as a click. Layer many grains into **"clouds"**, or
  granulate sampled sounds for stutters/textures. (Roads cites Alberto de Campo's
  SuperCollider granular code — pairs directly with SCB Ch.16 `GrainBuf`/`TGrains`.)
- **FM for metallic/aggressive timbres (CMT Ch.16).** A modulator varies the
  carrier's frequency; the **modulation index** sets how many sidebands (i.e.
  brightness). **Harmonic** carrier:modulator ratios → musical tones; **inharmonic**
  ratios → metallic/bell/clangorous timbres — handy for rage leads and gnarly FM
  basses.
- **Waveshaping = distortion via a transfer function (CMT Ch.17),** and it's
  **amplitude-sensitive** — harder drive adds more harmonics. This is exactly the
  `.tanh` saturation on the 808: push harder for grit, ease off to clean up.
- **Repitch vs pitch-time (CMT Ch.31).** **Varispeed** changes pitch *and* duration
  together (the vinyl/tape "repitch": chipmunk up, slow-and-low down) — the classic
  sample-flip move. To change pitch *without* length (or vice-versa) use a **phase
  vocoder**; for natural vocal chops use **formant-corrected** pitch shifting so
  they don't chipmunk. → `sample_prep.py pitch` covers the basic case; reach for
  formant correction on vocal chops.

## Production & sampling craft — Tier 2

*From Dance Music Manual (DMM) — Rick Snoman; Making Beats (MB) — Joseph Schloss.*

- **Timing is feel (DMM).** Notes pushed *behind* the beat feel laid-back; pushed
  *ahead* feel intense/nervous. Use micro-timing deliberately per section.
- **Swing & layered quantize (DMM).** Swing quantize shifts the grid to
  alternating long/short slots; layer 2–3 takes at *different* quantize settings
  to build a complex, human groove (great for hats and basslines).
- **The sidechain "pump" recipe (DMM):** set the threshold just below the kick
  peak, **ratio ≈4:1, fast attack**, then tune **release** so the compressor
  recovers just before the next kick. Pump the 808/pads off the kick for the
  rage/dance bounce; "mix pumping" on the bus balances sparse vs full sections —
  use sparingly. (Same device MS Ch.13 frames as deliberate aggression.)
- **Chop vs loop (MB).** *Chopping* = split a sampled phrase into segments and
  reorder them; *looping* = repeat a longer phrase with little change.
- **Always flip it (MB).** The core sample-based ethic: don't reuse a sample as-is
  ("biting") — chop/transform it into "something totally different." This is the
  anti-generic rule for `/cook`'s sample branch: **transform, don't just loop.**

## Experimental depth & sound design — Tier 3

*From Microsound & Composing Electronic Music (Roads); Designing Sound (Farnell).*

- **Compose across time scales (Roads, *Microsound* "Time Scales of Music";
  *Composing EM* "Multiscale organization").** Sound is nested — from the micro
  scale (grains) through the sound object to overall form. Build *and vary*
  experimental beats at the grain level, not just the note level; think of form as
  multiscale.
- **Rhythm as process (*Composing EM* "Processes of rhythm").** Treat rhythm
  generatively and heterogeneously rather than as a fixed grid — grounds the
  experimental lane's polymeter / odd-grouping approach.
- **Procedural sound design (Farnell, *Designing Sound*).** Build a sound "from
  first principles, guided by analysis and synthesis" — analyze the target, model
  it, then synthesize — rather than reaching for a sample. Reinforces the
  synthesis-first 808/lead/texture design in `/cook`.

<!-- More notes appended here as remaining books are ingested. -->

