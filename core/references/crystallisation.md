# Crystallisation — Reference

## The Four-Part Check

| Check | Type | Re-testable? | Failure → |
|-------|------|-------------|-----------|
| Differentiation | Relational | Yes | Cold storage (HOMOGENISATION) |
| Relationship | Relational | Yes | Cold storage (DISORDER) |
| Coherence | Relational | Yes | Cold storage (FRAGMENTATION / CONVERGENCE) |
| Exclusion (qaida) | Constitutive | **No** | Permanent rejection (IMPURITY) |

## Cold Storage Rules

- Accepts: checks 1–3 failures (relational)
- Rejects permanently: check 4 failures (constitutive)
- Re-entry trigger: topology change (new production rule, VAE retrain, centroid shift, new profile)
- Priority decay: ×0.8 per failed re-entry
- Never delete. Decay to dormancy.
- Physical location: `state/cold_storage/`

## CGV (Cryptic Genetic Variation) Analogy

The candidate in cold storage is conditionally neutral:
- Phenotypically inactive in the current lattice
- Phenotypically active in a different one
- The variant doesn't change; the background does
- Re-entry converts the conditional into the actual

## Two-Time-Scale Selection

- **Fast** (within a generation): Critic applies four-part check. Canalization.
- **Slow** (across topology changes): Cold storage re-tested. Release of cryptic variation.
- The qaida rule (check 4) is the boundary: it canalizes permanently.
