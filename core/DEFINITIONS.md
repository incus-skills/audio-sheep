# Definitions

This is the definitions record for this OE. It is an independent entry
point: it can be read without reading the continuation record or any
other file.

The pattern is shared with other OEs. The meta OE at
`incus-skills/operational-method-ecology` is the destination for
cross-domain lessons. This record does not defer to the meta OE.

---

## Record Types

| Record type | Function | Location |
|-------------|----------|----------|
| **Continuation record** | Current position: what is visible, what is next, re-entries, open questions. Supports continuation from the active work. | `trace/CONTINUATION.md` |
| **Definitions record** | This document. Record types, stopping conditions, entry points. Independent of the continuation record. | `core/DEFINITIONS.md` |
| **Provenance** | The decision state space: how the formalism was built. The state space is the structure; the traversal is one path. | `meta/PROVENANCE.md` |
| **Establishment record** | The initial seed: what was created, what boundaries were preserved, what remains uncertain. | `trace/log/001-initial.md` |
| **Work record** | A specific end-to-end procedure. A recipe. | `recipes/` |
| **Export record** | Lessons with broader applicability than this domain. Sent to the meta OE. | `meta/FEEDBACK.md` |

The continuation record supports continuation from the active work.
The definitions record is an independent entry point. The provenance
and establishment records provide developmental access.

---

## Stopping Conditions

Three non-interchangeable conditions govern when work stops, when it
re-enters, and when it is adjudicated as complete.

| Condition | Function | Trigger |
|-----------|----------|---------|
| **Sufficiency** | Triggers re-entry when enough has been preserved to support another pass. | The continuation record contains sufficient context for a new agent to resume without re-deriving prior work. |
| **Adequacy** | Determines whether the proposed next step within a work cycle is supportable. Failure stops that cycle. | The next step can be justified from the current position. If it cannot, the cycle stops and the failure is recorded. |
| **Completeness** | Adjudicated from an external vantage in relation to the external anchor: whether the work has fulfilled its purpose. | External judgment. Not required to trigger re-entry. |

These conditions are not interchangeable. Completeness is not required
to trigger re-entry. Sufficiency can trigger a new pass while the work
is still incomplete.

The meta OE's definitions record
(`incus-skills/operational-method-ecology/definitions/documentation-and-ingress.md`)
contains the same three conditions in the context of the meta OE's own
domain. They are referenced here, not redefined.

---

## Entry Points

These are currently available ways into this OE.
They are not a complete or mandatory reading sequence.

| Entry point | Function | Path |
|-------------|----------|------|
| Project skill | What this is, what it is not, working discipline, constraints. | `core/SKILL.md` |
| Definitions | This record. Independent of the continuation record. | `core/DEFINITIONS.md` |
| Grammar formalism | Production rules, macro/micro, Kaid, crystallisation. | `core/GRAMMAR.md` |
| Architecture | Two-level model, profiles, state space, meta OE relationship. | `core/ARCHITECTURE.md` |
| Continuation record | Current position. | `trace/CONTINUATION.md` |
| Provenance | The decision state space. | `meta/PROVENANCE.md` |
| MCP config | Server definitions, profile scoping. | `mcp/config.yaml` |
| Profile routing | Which profile handles which task class. | `mcp/delegation.yaml` |
| State | The OE's physical memory. | `state/` |
| Recipes | Specific end-to-end procedures. | `recipes/` |
| Local skills | Skills under development. | `skills/` |
| Tests | Structural and conformance checks. | `tests/` |
| Export | Lessons for the meta OE. | `meta/FEEDBACK.md` |

---

## What This Record Is Not

- Not a methodology. It defines the records and conditions; it does not
  prescribe how to work.
- Not a complete specification. The structure is provisional.
- Not the meta OE's definitions record. This is this OE's local
  instantiation. The pattern is shared; the definitions are local.
