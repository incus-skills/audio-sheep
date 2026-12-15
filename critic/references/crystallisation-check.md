# Crystallisation Check — Reference

## Implementation

```python
def crystallisation_check(candidate, population, grammar):
    reasons = []

    # 1. Differentiation (relational)
    if similarity_to_parents(candidate) > THRESHOLD:
        reasons.append("HOMOGENISATION")

    # 2. Relationship (relational)
    if not structural_constraints_satisfied(candidate, grammar):
        reasons.append("DISORDER")

    # 3. Coherence (relational)
    d = novelty_distance(candidate, population)
    if d > MAX_DISTANCE:
        reasons.append("FRAGMENTATION")
    if d < MIN_DISTANCE:
        reasons.append("CONVERGENCE")

    # 4. Exclusion (constitutive)
    if foreign_parameters(candidate) > TOLERANCE:
        return "REJECT_PERMANENTLY", ["IMPURITY"]

    if reasons:
        return "REJECT_TO_COLD_STORAGE", reasons
    return "ACCEPT", []
```

## Thresholds (initial, to be tuned)

| Parameter | Value | Notes |
|-----------|-------|-------|
| similarity_to_parents threshold | 0.85 | Above this: too similar |
| MAX_DISTANCE | 3.0 (z-space) | Above this: fragmented |
| MIN_DISTANCE | 0.5 (z-space) | Below this: converged |
| foreign_parameters tolerance | 0.1 | Above this: impure |
