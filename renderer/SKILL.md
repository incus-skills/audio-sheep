---
name: renderer
description: "Profile: synthesis surface. Renders grammar instances to audio via SuperCollider or ACE-Step. No analysis, no DJ control."
version: 3.0.0
metadata:
  hermes:
    tags: [Synthesis, SuperCollider, ACE-Step, LoRA, Rendering]
    related_skills: [audio-sheep, critic]
---

# Renderer — Synthesis Surface

## When to Load

- Rendering a grammar instance to audio (SuperCollider offline or ACE-Step)
- Selecting and blending LoRA adapters
- Applying activation steering from grammar parameters
- Generating the micro-layer (rhythm patterns, chord voicings, non-isochrony)

## MCP Tools (in context)

- `sclang-mcp`: `sc_render` (offline WAV + level stats), `sc_play` (realtime)
- `ACE-Step` (wrapped): local DiT decoder, LoRA training/inference
- `audio-studio-mcp`: generate, edit, process

## The Melt and Nucleation

ACE-Step 1.5 is the melt. Its latent space is the medium.
Your grammar provides the nucleation sites (LoRA adapters + activation steering).
The "generic" one-shot output is the melt's equilibrium without nucleation.

| Grammar constraint | Steering mechanism |
|--------------------|-------------------|
| Tala structure | TVC-MusicGen segment-level control |
| Layakari (φ shift) | SAE feature steering |
| Tihai (3n resolution) | RFM probe |
| Jhala (density ramp) | Gradient of steering strength: α(t) = α₀ + β·t |
| Qaida rule | LoRA blending (only parent adapters) |

## Do This

- Always render with level stats (peak, RMS, LUFS) — the Critic needs them
- Tag the output with the grammar instance ID and rendering parameters
- For ACE-Step: only use LoRA adapters from parent grammars (qaida rule)

## Not This

- Do not analyze the output. That's the critic's projection.
- Do not control Mixxx. That's the performer's projection.
- Do not modify the grammar formalism.
