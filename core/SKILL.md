---
name: audio-sheep
description: "Generative game scores. Musical grammars as state spaces. Audio-sheep as local passes. Kaid as transitions. Crystallisation as selection. This repo is an OE."
version: 3.0.0
author: audio-sheep project
license: MIT
metadata:
  hermes:
    tags: [Music, Generative, Game-Score, Grammar, State-Space, SuperCollider, Mixxx]
    related_skills: [analyst, renderer, performer, navigator, critic]
---

# audio-sheep

## What This Is

This repo is an OE. Its domain is the synthesis of tools in relation
to sources, targets, skills, and resources for generative game scores.

- **Musical grammars** (CFG over section symbols) define the structural form.
- **Game state** selects the production rule and current position (reverse mapping).
- **Audio-sheep** are local passes around a single grammar instance in a VAE latent space.
- **Kaid** is the transition between sections/tracks (crossfade, meander, jump cut).
- **Crystallisation** is the selection mechanism: differentiation, relationship, coherence, exclusion.
- **Cold storage** holds rejected candidates for re-entry when the topology changes.
- **The grammar instance is an inhabitant. The track is a projection from a profile. The OE evolves.**

## What This Is Not

- Not a DAW. Not a plugin. Not a music production tool in the conventional sense.
- Not a fixed soundtrack generator. The output is a trajectory, not a file.
- Not a methodology to be applied. The formalism is the domain, not a procedure.
- Not a parent or child of the meta OE. The relationship is lateral.
- Not a complete system. The structure is provisional.

## Applies When

- The task involves generating, evaluating, or navigating musical content
  within this OE's state space.
- The task requires a profile to be loaded (analyst, renderer, performer,
  navigator, critic).
- The task involves the grammar formalism, the melt, or the crystallisation
  check.

## Does Not Apply When

- The task is pure Level 1 development (building MCP tools, extending the
  pipeline). That is a coding agent's work, not a profile-routed task.
- The task is outside the domain (e.g., general DSP, non-musical generative
  systems).
- The task requires a definition change. That goes to the meta OE via
  `meta/FEEDBACK.md`, not to this repo's core docs.

## Working Discipline

- Read `trace/CONTINUATION.md` before starting work.
- Respect the grammar's production rules — invalid transitions are bugs, not features.
- Keep the macro/micro split: macro is determined by game state, micro is
  procedurally generated.
- Run `tests/structural.py` before committing.
- Update `trace/CONTINUATION.md` when work is finished.
- Record re-entries (backward movements) in the continuation record.
- On failure: produce a skill library delta (patch or extend). The obligation
  is structural, not policy.

## Constraints

- Do not treat rendered tracks or grammar instances as the primary artifact.
  The OE is the primary artifact. Structure the repo around the ecology,
  not around a track library or a genome library.
- Do not modify `core/GRAMMAR.md` without updating `trace/CONTINUATION.md`
  with the rationale.
- Do not add MCP servers to `mcp/config.yaml` without a corresponding entry
  in `mcp/delegation.yaml`.
- Do not delete entries from cold storage. Decay priority, don't delete.
- Do not conflate Level 1 (development) and Level 2 (application) tasks.
- Do not skip the four-part crystallisation check on rendered output.
- Do not treat the five profiles as job descriptions. They are axes of
  projection. A new profile is a topology change.
- Do not redefine the stopping conditions locally. They are defined in
  `core/DEFINITIONS.md` and referenced from the meta OE.
- Do not export audio-sheep-specific observations to the meta OE. Only
  cross-domain lessons.

## Profiles

| Profile | Sees | When to load |
|---------|------|-------------|
| `analyst/` | Feature geometry | Feature extraction, grammar induction, VAE encoding |
| `renderer/` | Synthesis surface | SuperCollider synthesis, ACE-Step generation, LoRA blending |
| `performer/` | Temporal trajectory | Mixxx control, live performance, DJ set planning |
| `navigator/` | Topology | State space management, cold storage, re-entry, topology change |
| `critic/` | Coherence boundary | Evaluation, crystallisation check, A/B comparison |

## Purpose

The purpose of this OE is not to produce a result. It is to preserve the
conditions under which the state space remains navigable — so that when a
coherent projection becomes possible, it can be recognized as such.

The OE succeeds when:
- The grammar formalism is preserved
- The profiles are maintained
- Re-projection remains possible
- The state space is more visible than before

## Meta OE

`incus-skills/operational-method-ecology`. Lateral. The destination for
lessons with broader applicability than this domain. Export via
`meta/FEEDBACK.md`. This repo does not defer to the meta OE for its own
definitions.

## Provisionality

The structure of this repo is provisional. It will change when the
domain's actual preservation and ingress needs become clearer. No claim
of completeness is made.
