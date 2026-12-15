# The Grammar Formalism

## Terminal Symbols (Sections)

| Symbol | Role | Tempo | Energy | Density |
|--------|------|-------|--------|---------|
| `INTRO` | Establish tempo/key, sparse | 120 | 0.2 | 0.3 |
| `BUILD` | Rising tension, filter opens | 120→126 | 0.5→0.8 | 0.5→0.8 |
| `DROP` | Peak, full density | 126 | 1.0 | 1.0 |
| `BREAK` | Energy falls, elements drop out | 126→120 | 0.3 | 0.3 |
| `BRIDGE` | Harmonic pivot, transitional | 120 | 0.4 | 0.4 |
| `OUTRO` | Decay, elements exit | 120→112 | 1.0→0.1 | 0.5→0.1 |

## Production Rules

```
S → INTRO BUILD DROP BREAK BUILD DROP OUTRO
S → INTRO BUILD DROP BREAK BRIDGE BUILD DROP OUTRO
S → INTRO BREAK BUILD DROP BREAK BUILD DROP BREAK OUTRO
```

## Transition Constraints

| From | To | Kaid type |
|------|-----|-----------|
| `BUILD` | `DROP` | Jump cut (hard hit) |
| `DROP` | `BREAK` | Meander (z-space geodesic) |
| `BREAK` | `BUILD` | Crossfade (parameter-space interpolation) |
| `INTRO` | `DROP` | **INVALID** — must pass through `BUILD` |

## Macro/Micro Split

| Layer | What it is | Determined by |
|-------|-----------|---------------|
| **Macro** (isochronous frame) | Section identity, tempo trajectory, energy curve, valid transitions | Game state |
| **Micro** (non-isochronous layer) | Rhythmic pattern, harmonic choices, exact transition timing, timbral detail | Procedural generation within section constraints |

## Non-Isochrony Tension Dial

| Section | Deviation range | Effect |
|---------|----------------|--------|
| `INTRO` | [0.95, 1.05] | Near-isochronous, minimal tension |
| `BUILD` | [0.88, 1.12] | Widening deviation, rising tension |
| `DROP` | [0.80, 1.20] | Maximum deviation, peak tension |
| `BREAK` | [0.92, 1.08] | Narrowing, tension resolving |
| `OUTRO` | [0.97, 1.03] | Near-isochronous, resolution |

**Constraint:** deviation must stay within the entrainment window (~6 ms
to ~60 ms at 16th-note level). Beyond ~25% deviation, the isochronous
frame collapses.

## Game State Mapping (Reverse)

| Game State | Maps To | Constraint |
|------------|---------|------------|
| Exploration / safe zone | `INTRO` or `BREAK` | Low tension |
| Enemy proximity / stealth | `BUILD` | Rising tension |
| Combat engaged | `DROP` | Peak energy |
| Post-combat / healing | `BREAK` | Energy falls |
| Boss phase transition | Extended `BUILD` → `DROP` | Longer build, bigger drop |
| Level complete | `OUTRO` | Resolution |

**Bidirectional constraint:** the level's pacing must respect the grammar's
transition rules. If the player skips ahead, the music fast-forwards through
a compressed `BUILD`.

## Kaid (Transition Taxonomy)

| Type | Mechanism | Use |
|------|-----------|-----|
| **Crossfade** | Linear blend in parameter space (interpolate φ, tala, weights) | `BREAK → BUILD` |
| **Meander** | Shortest path in VAE latent z-space, audio generated along path | `DROP → BREAK` |
| **Jump cut** | Hard cut at bar boundary, no interpolation | `BUILD → DROP` |

The meander is a micro-composition, not a fade. It has its own trajectory,
tempo, and energy curve. It is a local pass in the state space, constrained
to connect two specific genomes.

## Crystallisation Check

```
crystallisation_check(candidate):
    rejection_reasons = []

    # 1. Differentiation (relational, re-testable)
    if similarity_to_parents(candidate) > threshold:
        rejection_reasons.append(HOMOGENISATION)

    # 2. Relationship (relational, re-testable)
    if not structural_constraints_satisfied(candidate):
        rejection_reasons.append(DISORDER)

    # 3. Coherence (relational, re-testable)
    if novelty_distance(candidate) > max_distance:
        rejection_reasons.append(FRAGMENTATION)
    if novelty_distance(candidate) < min_distance:
        rejection_reasons.append(CONVERGENCE)

    # 4. Exclusion (constitutive, NOT re-testable)
    if foreign_parameters(candidate) > tolerance:
        return REJECT_PERMANENTLY(IMPURITY)

    if rejection_reasons:
        return REJECT_TO_COLD_STORAGE(rejection_reasons)

    return ACCEPT
```

Cold storage accepts rejections for checks 1–3. Check 4 rejections are
permanent. Re-entry triggers on topology change (new production rule,
VAE retrain, significant centroid shift, new profile).
