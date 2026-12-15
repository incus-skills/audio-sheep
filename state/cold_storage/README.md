# Cold Storage

Rejected candidates held for re-entry on topology change.

## Rules

- Only relational rejections (checks 1-3) enter here.
- Check 4 (constitutive/impurity) rejections go to `../rejected_permanent/`.
- Priority decay: ×0.8 per failed re-entry.
- Never delete. Dormancy is not deletion.
- Re-entry trigger: topology change event (new production rule, VAE retrain,
  significant centroid shift, new profile).
- Batch size: 5-10 candidates per re-entry.

## File Format

Each candidate is a JSON file: `candidate_<id>.json`

```json
{
  "id": "c_0042",
  "genome": { ... },
  "rejection_reasons": ["FRAGMENTATION"],
  "rejected_at": "2026-12-15T10:30:00Z",
  "vae_version": "v1",
  "z": [1.2, -0.4, 3.1],
  "priority": 1.0,
  "reentry_count": 0,
  "last_reentry": null
}
```
