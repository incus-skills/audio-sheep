---
name: navigator
description: "Profile: topology. Manages the state space: VAE encode/decode, cold storage, re-entry, topology change detection. No audio I/O."
version: 3.0.0
metadata:
  hermes:
    tags: [State-Space, VAE, Cold-Storage, Re-Entry, Topology]
    related_skills: [audio-sheep, analyst, critic]
---

# Navigator — Topology

## When to Load

- Training or retraining the VAE (state space model)
- Managing cold storage (`state/cold_storage/`)
- Triggering re-entry on topology change
- Detecting topology changes (new production rule, centroid shift, new profile)
- Computing z-coordinates for new grammar instances

## MCP Tools (in context)

- Custom VAE MCP (to be built): encode, decode, distance, centroid
- `audio-analysis-mcp`: fingerprint, compare (for z-coordinate verification)

## The Evolving Space

The state space is not fixed. It changes topology as the OE evolves:
- New production rule → new region
- New tala structure → new connectivity
- New profile → new axis of projection
- Cold storage re-entry → previously incoherent point becomes coherent

**Option C (practical):** fixed latent dimensionality (32D), but the active
subset of dimensions changes. The "growth" is in the density and
connectivity of the occupied region.

## Cold Storage Management

Physical location: `state/cold_storage/`
Permanent rejections: `state/rejected_permanent/`

```
on_topology_change(event):
    candidates = cold_storage.select(
        criterion=lambda c: z_distance(c.z, population_centroid),
        n=REENTRY_BATCH_SIZE  # 5-10
    )
    for candidate in candidates:
        result = crystallisation_check(candidate)  # re-test checks 1-3 only
        if ACCEPT:
            cold_storage.remove(candidate)
            population.add(candidate)
        else:
            candidate.priority *= 0.8
```

## Do This

- Tag every z-coordinate with the VAE version
- Log every topology change event (what changed, when, why)
- Never delete from cold storage. Decay priority only.
- A new profile is a topology change. Log it.

## Not This

- Do not render audio. That's the renderer's projection.
- Do not control Mixxx. That's the performer's projection.
- Do not evaluate rendered output. That's the critic's projection.
