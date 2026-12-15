# audio-sheep

Generative game scores. Musical grammars as state spaces.
Audio-sheep as local passes. Kaid as transitions.
Crystallisation as selection.

## Entry Points

These are currently available ways into this OE.
They are not a complete or mandatory reading sequence.

| Entry point | Function | Path |
|-------------|----------|------|
| **Project skill** | What this is, what it is not, working discipline, constraints. | `core/SKILL.md` |
| **Definitions** | Record types, stopping conditions, entry points. Independent of the continuation record. | `core/DEFINITIONS.md` |
| **Grammar formalism** | Production rules, macro/micro, Kaid, crystallisation. | `core/GRAMMAR.md` |
| **Architecture** | Two-level model, profiles, state space, meta OE relationship. | `core/ARCHITECTURE.md` |
| **Continuation record** | Current position: what is visible, what is next, re-entries, open questions. | `trace/CONTINUATION.md` |
| **Provenance** | The decision state space: how the formalism was built. | `meta/PROVENANCE.md` |
| **MCP config** | Server definitions, profile scoping. | `mcp/config.yaml` |
| **Profile routing** | Which profile handles which task class. | `mcp/delegation.yaml` |
| **State** | The OE's physical memory: population, cold storage, permanent rejections. | `state/` |
| **Recipes** | Specific end-to-end procedures. Load when the task matches. | `recipes/` |
| **Local skills** | Skills under development. Load the specific skill for the task at hand. | `skills/` |
| **Tests** | Structural and conformance checks. Run before committing. | `tests/` |
| **Export** | Lessons with broader applicability than this domain. | `meta/FEEDBACK.md` |

## Re-entry

If a Critic rejection sends work back to an earlier state, record the
re-entry in `trace/CONTINUATION.md` under "Re-entries" with the reason
and the state returned to. The record preserves traversals, not just
forward progression.

## Change Log

| Date | Change | Provenance |
|------|--------|------------|
| 2026-12-15 | Initial seed provisioned (v3, OE model) | `provision.sh` v3.0.0 |
