# Architecture

## This Repo Is an OE

This repo is an OE. Its domain is the synthesis of tools in relation
to sources, targets, skills, and resources for generative game scores.

It maintains:
- The state space (VAE latent geometry).
- The profiles (analyst, renderer, performer, navigator, critic).
- The valid grammars (topology: production rules, transition constraints).
- The population (accepted grammar instances in `state/population/`).
- Cold storage (rejected candidates in `state/cold_storage/`).

The grammar instance is an inhabitant. The track is a projection from
a profile. The OE evolves.

**A new profile is a topology change of the highest order.** It does not
just add a point to the space. It adds a new axis of projection. The space
is the same, but a new kind of view becomes available.

## Meta OE

`incus-skills/operational-method-ecology`. Lateral. Not a parent.

The meta OE's domain is the operational method itself — the pattern that
recurs across OEs. This repo is one instance. Lessons with broader
applicability than this domain are exported via `meta/FEEDBACK.md`.

This repo does not defer to the meta OE for its own definitions. The
definitions are in `core/DEFINITIONS.md`. The meta OE is the destination
for cross-domain observations, not the source of this repo's definitions.

## Two-Level Agent Model

| Level | Role | Skill artifact | Evaluator | MCP access |
|-------|------|---------------|-----------|------------|
| **1 (Development)** | Build/extend MCP tools, grammar pipeline, synthesis code | Code in the MCP codebase | Unit tests, compile check, audio verification | Read/write |
| **2 (Application)** | Use MCP tools to extract, apply, re-layer grammars | Parameterized grammar mappings, generated content | Structural check, A/B listen, playtest | Read/call only |

Level 1 is not profile-routed. It is a separate coding agent with write
access to the MCP codebases. Level 2 is profile-routed.

## Self-Iterative Loop (Both Levels)

```
Actor → attempts task using current skill library
  → Evaluator → judges success/failure
    → Self-Reflector → on failure:
        → PATCH existing skill (fix)
        → or CREATE new skill (extend)
        → commits to skill library
        → next attempt conditions on updated library
```

**Obligation:** the Self-Reflector's output (a skill library delta) is a
required field, not optional. The agent cannot exit the loop without
succeeding or modifying the library.

## Profiles

| Profile | Sees | MCPs | Does NOT see |
|---------|------|------|-------------|
| `analyst` | Feature geometry | audio-analyzer-rs, mcp-music-analysis, mixx (read-only) | SuperCollider, ACE-Step, Mixxx deck control |
| `renderer` | Synthesis surface | sclang-mcp, ACE-Step (wrapped), audio-studio-mcp | Audio analysis, Mixxx, state space |
| `performer` | Temporal trajectory | mixx-dj-mcp (full), mixxx-mcp-bridge | SuperCollider, ACE-Step, analysis |
| `navigator` | Topology | Custom VAE MCP, audio-analysis-mcp | Audio generation, Mixxx, SuperCollider |
| `critic` | Coherence boundary | audio-analysis-mcp, sc-repl-mcp, audio-analyzer-rs | Generation, DJ control, state space mutation |

**Orchestrator (parent):** sees delegation config, filesystem, git. No MCP servers.

## State Space

- **OE:** this repo. The container. Maintains the space, provides profiles.
- **Genome:** grammar instance (φ values, tala structure, stochastic weights, depth). An inhabitant.
- **Phenotype:** rendered track (local pass around one genome). A projection.
- **State space:** VAE latent space (3D navigable, from Meta-Benjolin pattern).
- **Orbit:** the track's trajectory through z-space over its duration.
- **Kaid:** transition between genomes (crossfade / meander / jump cut).
- **Cold storage:** rejected candidates, held for re-entry on topology change.

## The "Track Is a View" Principle

The same genome, passed at different speed, from different angle, under
different tala constraint, produces a different track. The state space is
the object. The track is a view. There are infinitely many views of the
same point. The view is infinite because the space evolves.

## Provisionality

The structure of this repo is provisional. It will change when the
domain's actual preservation and ingress needs become clearer. No claim
of completeness is made.
