# Cold Storage — Reference

## Physical Location

`state/cold_storage/` — re-testable rejections (checks 1-3)
`state/rejected_permanent/` — constitutive rejections (check 4)
`state/population/` — accepted grammar instances

## Rules

- Accepts: relational rejections (checks 1-3)
- Rejects permanently: constitutive rejections (check 4, qaida/impurity)
- Re-entry trigger: topology change event
- Batch size: 5-10 candidates per re-entry
- Priority decay: ×0.8 per failed re-entry
- Never delete. Dormancy is not deletion.

## Selection for Re-Entry

Diversity-based (island model): prioritize candidates whose z-coordinate
has shifted most relative to the current population centroid.

## The CGV Principle

The candidate is conditionally neutral. It doesn't change.
The population evolves around it. Its relationship to the lattice changes.
Re-entry is the mechanism that converts the conditional into the actual.
