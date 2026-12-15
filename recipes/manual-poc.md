# Recipe: Manual Proof-of-Concept

## Purpose

Do the full pipeline by hand, once. A specific pass through the state
space. Each step is one profile's work.

## Steps

### 1. Ingest (analyst)

Pick one reference track (120-128 BPM electronic, clear section structure).
Manually listen and write:

| Section | Start | End | BPM | Energy | Density | What changes |
|---------|-------|-----|-----|--------|---------|--------------|
| Intro | 0:00 | 0:24 | 120 | 0.2 | 0.3 | Pad enters, sparse hat |
| Build 1 | 0:24 | 0:52 | 120→126 | 0.5→0.8 | 0.5→0.8 | Filter opens, perc layers in |
| Drop 1 | 0:52 | 1:20 | 126 | 1.0 | 1.0 | Full stack |
| Break | 1:20 | 1:44 | 126→120 | 0.3 | 0.3 | Elements drop out |
| Build 2 | 1:44 | 2:12 | 120→126 | 0.5→0.8 | 0.5→0.8 | Different rhythm than Build 1 |
| Drop 2 | 2:12 | 2:40 | 126 | 1.0 | 1.0 | Variation on Drop 1 |
| Outro | 2:40 | 3:04 | 120→112 | 0.5→0.1 | 0.5→0.1 | Decay |

### 2. Induce production rules (analyst)

```
INTRO  → BUILD
BUILD  → DROP
DROP   → BREAK | BUILD
BREAK  → BUILD | OUTRO
OUTRO  → (terminal)
```

### 3. Define game state mapping (analyst)

| Game state | Maps to |
|------------|---------|
| Exploration | INTRO or BREAK |
| Enemy proximity | BUILD |
| Combat | DROP |
| Post-combat | BREAK |
| Level complete | OUTRO |

### 4. Choose micro parameters (renderer)

For each section: one rhythm pattern, one harmonic colour, one non-isochrony ratio.

### 5. Write the Suno prompt (renderer)

**Style field:**
```
dark techno, 120 BPM building to 126, minor key,
deep sub bass, filtered saw pad, syncopated 16th-note hi-hats,
slightly swung rhythm, sidechained kick, dark atmospheric,
industrial texture, sparse to dense dynamic range,
progressive build and drop structure,
cold and precise production, no vocals, instrumental
```

**Lyrics field (structure tags):**
```
[Intro]
(sparse, atmospheric pad, 120 BPM, minimal)

[Build]
(filter opening, percussion layers in, tempo pushing to 126, rising tension)

[Drop]
(full energy, heavy kick, syncopated bass, dark and driving)

[Break]
(stripped back, pad only, tempo drops, breathing space)

[Build]
(different rhythmic pattern, dotted 8ths, sus4 harmony, tension building again)

[Drop]
(peak energy, variation on first drop, heavier syncopation, pushed backbeats)

[Outro]
(decaying, pad fading, tempo slowing, resolution)
```

### 6. Evaluate (critic)

Apply the four-part check. Note which check fails and which section.
On rejection: write to `state/cold_storage/`.

### 7. Re-project (the "track is a view" test)

Same style + lyrics. Change ONE micro parameter. Generate again.
Two crystals from the same genome.

### 8. Kaid test (performer)

Suno Extend from end of Break. Test the transition seam.

## What This Proves

- Structural grammar drives form
- Macro/micro split works in practice
- Non-isochrony as tension dial
- Track is a view (same genome, different micro → different track)
- Kaid as transition
- Crystallisation check
- Cold storage / re-entry

## What It Doesn't Prove (yet)

- Real-time adaptation (SuperCollider path)
- State space navigation (VAE + ACE-Step)
- Audience feedback loop (Mixxx + sensors)
- Evolution (genetic algorithm over many generations)
