# 001 — Establishment Record

**Date:** 2026-12-15
**Agent:** provisioning script (v3.0.0)
**Action:** Created project structure from scratch. OE model.

## Movements

1. Established the directory tree (core, 5 profiles, recipes, mcp, state, trace, tests, meta)
2. Wrote the grammar formalism (production rules, macro/micro, Kaid, crystallisation)
3. Wrote the architecture (this OE, profiles, state space, meta OE relationship)
4. Wrote the definitions record (record types, stopping conditions, entry points)
5. Defined MCP configurations (9 servers, 5 profiles)
6. Wrote the manual PoC recipe (8 steps, Suno-based)
7. Wrote the live set recipe (6 steps)
8. Created state/ directory (population, cold_storage, rejected_permanent)
9. Created meta/PROVENANCE.md (decision state space)
10. Created meta/FEEDBACK.md (export to meta OE)

## Boundaries Preserved

- This OE (container) vs grammar instance (inhabitant) vs track (projection)
- Level 1 (development) vs Level 2 (application) — different agent shapes
- Macro (game-state-determined) vs Micro (procedurally generated)
- Relational rejections (cold storage) vs Constitutive rejections (permanent)
- Profiles (axes of projection) vs job descriptions (static roles)
- This OE (lateral) vs meta OE (lateral, cross-domain lessons) — not parent/child
- The track is a view, not the object. The OE is the object.

## Uncertainties

- VAE dimensionality (3D vs 32D) — unresolved
- ACE-Step initial corpus source — unresolved
- Hermes profile routing bug timeline — unknown
- Whether the three stopping conditions (sufficiency, adequacy, completeness)
  need domain-specific parameterisation for this OE — unresolved
