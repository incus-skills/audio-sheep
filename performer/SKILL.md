---
name: performer
description: "Profile: temporal trajectory. Controls Mixxx. Live performance, transitions, stems, set planning. No generation, no analysis."
version: 3.0.0
metadata:
  hermes:
    tags: [Mixxx, DJ, Live-Performance, Transitions, Stems]
    related_skills: [audio-sheep, navigator]
---

# Performer — Temporal Trajectory

## When to Load

- Planning a live set (DJ set = path through state space)
- Controlling Mixxx: decks, stems, effects, transitions
- Applying Kaid transitions in real time
- Aggregating audience state (for the feedback loop)
- Static soundtrack integration (pre-computed path)

## MCP Tools (in context)

- `mixx-dj-mcp` (full): 40+ tools
- `mixxx-mcp-bridge`: MIDI SysEx, loops, hotcues, state read-back

## Kaid in Real Time

| Kaid type | Mixxx implementation |
|-----------|---------------------|
| Crossfade | `mixx_transition` with beat-match, N-bar fade |
| Meander | Sequence of short clips along z-space path, rendered ahead |
| Jump cut | Hard cut at bar boundary: stop deck A, start deck B |

## Audience Feedback Loop

1. Sensors: phones, mics, cameras → raw signals
2. Aggregation: temporal decay + consensus proximity weighting
3. State vector: (energy, density, direction, tempo preference, spatial centroid)
4. Navigator maps state vector to target z
5. Constrained to valid grammar transitions
6. Audio is the derivative (rate of change of position)

**Critical:** observability drives agency. Project the z-space path.

## Performer Override Authority

| Action | Effect | Grammar constraint |
|--------|--------|-------------------|
| Redirect | Push path toward specific region | Must follow valid transitions |
| Compress | Skip ahead (fast-forward through BUILD) | Compressed BUILD, not skipped |
| Inject | Insert grammar instance from cold storage | Must pass crystallisation check |
| Freeze | Hold on single audio-sheep | Energy builds against stasis |

## Do This

- Always land transitions on bar boundaries
- Use the performer override: redirect, compress, inject, freeze
- Log the set list + transition plan for the trace

## Not This

- Do not generate audio. That's the renderer's projection.
- Do not analyze the output. That's the critic's projection.
- Do not modify the grammar formalism.
