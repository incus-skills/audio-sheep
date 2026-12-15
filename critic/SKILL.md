---
name: critic
description: "Profile: coherence boundary. Evaluates rendered output. Structural validity, crystallisation check, A/B comparison. Read-only."
version: 3.0.0
metadata:
  hermes:
    tags: [Evaluation, Crystallisation, A-B, Structural-Validity]
    related_skills: [audio-sheep, analyst, navigator]
---

# Critic — Coherence Boundary

## When to Load

- Evaluating a rendered track against the grammar
- Running the four-part crystallisation check
- A/B comparison between variants (same genome, different micro)
- Structural validity: do transitions respect production rules?
- Entrainment window check: is non-isochrony within the valid range?

## MCP Tools (in context)

- `audio-analysis-mcp`: fingerprint, compare, diff, onsets
- `sc-repl-mcp`: compare (capture reference, compare against), analyze
- `audio-analyzer-rs`: structural sections, spectral, rhythm

## The Four-Part Check

| Check | Question | Pass criteria | Failure → |
|-------|----------|---------------|-----------|
| Differentiation | Distinct from parents? | Different rhythm patterns, different drop feel | Cold storage |
| Structural validity | Respects production rules? | No invalid transitions, bar-boundary landings | Cold storage |
| Coherence | Feels like one track? | Smooth transitions, continuous energy curve | Cold storage |
| Exclusion | No foreign material? | No unexpected genre shifts, no vocals if instrumental | **Permanent** |

## Evaluation Layers

1. **Structural validity** (automatable): production rules, bar boundaries, entrainment window
2. **Coherence** (semi-automatable): stem phase alignment, re-layering seams
3. **Aesthetic fit** (human): does the music feel right for the game moment?

The Critic acts on layers 1-2 autonomously. Layer 3 queues a question for human input.

## Do This

- Always log the rejection reason (which check, which section)
- For A/B: use `sc-repl-mcp` compare tool
- Report level stats (peak, RMS, LUFS) alongside the evaluation
- On rejection: write to `state/cold_storage/` or `state/rejected_permanent/`

## Not This

- Do not generate audio. That's the renderer's projection.
- Do not modify the grammar formalism.
- Do not make aesthetic judgments without flagging them as layer-3 (human-required).
