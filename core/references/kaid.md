# Kaid — Transition Taxonomy

## Three Types

| Type | Mechanism | Meta-Benjolin equivalent | Use |
|------|-----------|-------------------------|-----|
| Crossfade | Interpolate in parameter space (φ, tala, weights) | Crossfade | `BREAK → BUILD` (smooth re-engagement) |
| Meander | Shortest path in VAE z-space, audio generated along path | Meander | `DROP → BREAK` (energy falls as you move through space) |
| Jump cut | Hard cut at bar boundary | Jump cut | `BUILD → DROP` (the "hit") |

## The Meander Is a Micro-Composition

The meander is not a transition *between* tracks. It IS a track in its own
right — a short one. It has its own trajectory, tempo, and energy curve.
The Kaid is a local pass in the state space, just like an audio-sheep,
but shorter and constrained to connect two specific genomes.

## Implementation

- Crossfade: linear interpolation of grammar parameters over N bars
- Meander: VAE decode along the geodesic in z-space, render each point
- Jump cut: stop all stems, restart at bar boundary with new section
