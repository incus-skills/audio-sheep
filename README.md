# audio-sheep

Musical grammars as state spaces. Audio-sheep as local passes around
a single grammar instance. Kaid as transitions. Crystallisation as
selection.

This repo is an OE. Its domain is the synthesis of tools in relation
to sources, targets, skills, and resources for generative game scores.

The grammar instance is an inhabitant. The track is a projection from
a profile. The OE evolves. Do not structure the repo around a track
library or a genome library. Structure it around the ecology that
maintains both.

---

## Process

```mermaid
flowchart TD
    A["Reference track"] --> B["Feature extraction"]
    B --> C["Segmentation\n(change-point)"]
    C --> D["Grammar induction\n(CFG + params)"]
    D --> E["Grammar instance\n(genome)"]
    E --> F["Micro-layer generation\n(rhythm, chord, deviation)"]
    F --> G["Render\n(SC | ACE-Step)"]
    G --> H["Rendered track\n(phenotype)"]
    H --> I["Critic\n(four-part check)"]
    I -->|ACCEPT| J["Population\n(grammar library)"]
    I -->|REJECT 1-3| K["Cold storage\n(re-testable)"]
    I -->|REJECT 4| L["Permanent rejection\n(impurity)"]
    K -->|topology change| I
```

## State

```mermaid
stateDiagram-v2
    [*] --> INTRO
    INTRO --> BUILD : tension
    BUILD --> DROP : combat / jump cut
    DROP --> BREAK : post-combat / meander
    DROP --> BUILD : extended combat / crossfade
    BREAK --> BUILD : re-engage / crossfade
    BREAK --> OUTRO : level complete
    OUTRO --> [*]

    note right of INTRO
        120 bpm · E 0.2 · dev [0.95, 1.05]
    end note
    note right of BUILD
        120→126 · E 0.5→0.8 · dev [0.88, 1.12]
    end note
    note right of DROP
        126 · E 1.0 · dev [0.80, 1.20]
    end note
    note right of BREAK
        126→120 · E 0.3 · dev [0.92, 1.08]
    end note
    note right of OUTRO
        120→112 · E 0.5→0.1 · dev [0.97, 1.03]
    end note
```

## Profiles

```mermaid
flowchart LR
    OE["audio-sheep\n(this OE)"] --> A["analyst\nfeature geometry"]
    OE --> R["renderer\nsynthesis surface"]
    OE --> P["performer\ntemporal trajectory"]
    OE --> N["navigator\ntopology"]
    OE --> C["critic\ncoherence boundary"]

    A & R & P & N & C -->|projection| T["track\n(phenotype)"]
```

The five profiles are not job descriptions. They are the vantage points
from which this OE is read. Each sees a different projection of the
same state space. A new profile is a topology change of the highest
order: it adds a new axis of projection.

---

## Terms

| Term | Compression | Resolves to |
|------|------------|-------------|
| **OE** | This repo. The ecology. The container. Maintains the state space, provides profiles, defines valid grammars (topology). Evolves. | The primary artifact. The structure is provisional. |
| **Profile** | A module (analyst, renderer, performer, navigator, critic). A vantage point. Applies source, perturbation, grammar → produces a projection. | The five module directories. Not job descriptions. Axes of projection. |
| **Grammar instance** | Genome. A CFG over section symbols with per-symbol macro params (tempo, energy, density) and micro pools (rhythm patterns, chord voicings, deviation ranges). An inhabitant of the state space. | CFG induction (Eibensteiner 2018). Production rules. Transition constraints. |
| **Audio-sheep** | A local pass around one grammar instance in the VAE latent space. The track's orbit is the path through z-space over its duration. | Meta-Benjolin (composition as path). VAE latent space. Electric Sheep genome/phenotype. |
| **Kaid** | Transition between two grammar instances. Three types: crossfade (parameter-space interpolation), meander (geodesic in z-space, audio generated along path), jump cut (hard cut at bar boundary). The meander is a micro-composition, not a fade. | Meta-Benjolin transition taxonomy. |
| **Crystallisation** | Four-part selection check: differentiation, relationship, coherence, exclusion. Checks 1–3 are relational (re-testable via cold storage). Check 4 is constitutive (permanent). | CGV (Gibson & Dworkin 2004). Waddington canalization (1956). Two-time-scale selection. |
| **Cold storage** | Rejected candidates held for re-entry on topology change. Priority decay ×0.8 per failed re-entry. Never deleted. Physical location: `state/cold_storage/`. | Island model (moderate, infrequent migration). Standing variation. Conditionally-neutral variants. |
| **Topology change** | Event that reshapes the state space: new production rule, VAE retrain, significant centroid shift, new profile. Triggers cold storage re-entry. | The "living organism" property. Distinguishes from Space DJ's fixed constellation. |
| **Macro** | Isochronous frame. Section identity, tempo trajectory, energy curve, valid transitions. Determined by game state. The layer the player keys into. | Leman & Naveda (samba: isochronous beat = structural frame). |
| **Micro** | Non-isochronous layer. Rhythmic pattern, harmonic choices, exact transition timing, timbral detail. Procedurally generated within section constraints. The layer the player's body disambiguates. | Non-isochrony literature (Mande drumming, Swedish polska). |
| **Deviation** | Non-isochronous swing ratio per section. Must stay within entrainment window (~6–60 ms at 16th-note level). Beyond ~25%, the isochronous frame collapses. | Max Planck / Göttingen swing research (2019–2022). JND ~6 ms. Temporal dissonance (Thomas 2000). |
| **Reverse mapping** | Game state selects the production rule and current position. The level's pacing must respect the grammar's transition rules. Bidirectional constraint. | System Shock W/P/C (elevated from loop-switching to form-generation). |
| **Melt** | The neural model's latent space (ACE-Step 1.5). The "generic" one-shot output is the melt's equilibrium without nucleation. | ACE-Step 1.5 (4B DiT, MIT). LoRA as seed crystal. |
| **Nucleation** | Grammar parameters injected into the melt via LoRA adapters + activation steering. Guides the melt into a specific crystalline structure. | LoRA blending (Composer Vector). SAE feature steering. RFM probes. Genre linear probes. |
| **Qaida rule** | Only parameters from parent grammars. The constitutive exclusion (check 4). Canalizes permanently — not released by topology change. | The boundary between fast (canalization) and slow (cryptic variation release) timescales. |
| **Track is a view** | Same genome, different (profile, speed, context) → different track. The state space is the object. The track is a projection. Re-derivable. | Dissolves the "only so many times" problem. Re-projection, not re-listening. |
| **Self-iterative loop** | Actor → Evaluator → Self-Reflector. On failure: must produce a skill library delta (patch or extend). Cannot exit without succeeding or modifying the library. The obligation is structural, not policy. | Reflexion (Shinn 2023). Voyager (Wang 2023). EvoSkill (2026). |
| **Level 1 / Level 2** | L1: development (build/extend MCP tools, pipeline, synthesis). L2: application (use MCP tools to extract, apply, re-layer). Different agent shapes, different evaluators, different MCP access. The MCP tool boundary is the interface. | L2 agents never see L1's implementation. L1 is not profile-routed; it is a separate coding agent with write access to MCP codebases. |
| **Meta OE** | `incus-skills/operational-method-ecology`. Lateral. The destination for lessons with broader applicability than this domain. Not a parent. | The relationship is lateral + meta, not parent + child. Export via `meta/FEEDBACK.md`. |

---

## Structure

```
audio-sheep/
├── README.md              ← this document
├── interface.md           ← entry points, change log
├── core/
│   ├── SKILL.md           ← project skill
│   ├── GRAMMAR.md         ← formalism
│   ├── ARCHITECTURE.md    ← two-level model, profiles, state space
│   ├── DEFINITIONS.md     ← record types, stopping conditions, entry points
│   └── references/
│       ├── macro-micro.md
│       ├── crystallisation.md
│       └── kaid.md
├── analyst/               ← profile: feature geometry
│   ├── SKILL.md
│   └── references/
├── renderer/              ← profile: synthesis surface
│   ├── SKILL.md
│   └── references/
├── performer/             ← profile: temporal trajectory
│   ├── SKILL.md
│   └── references/
├── navigator/             ← profile: topology
│   ├── SKILL.md
│   └── references/
├── critic/                ← profile: coherence boundary
│   ├── SKILL.md
│   └── references/
├── recipes/
│   ├── manual-poc.md      ← 8-step Suno PoC
│   └── live-set.md        ← live performance planning
├── mcp/
│   ├── config.yaml        ← 9 servers, profile-scoped
│   └── delegation.yaml    ← profile routing (Hermes)
├── skills/                ← local skill development
├── state/
│   ├── population/        ← accepted grammar instances
│   ├── cold_storage/      ← rejected candidates (re-testable)
│   │   └── README.md
│   └── rejected_permanent/← check 4 failures (constitutive)
├── trace/
│   ├── CONTINUATION.md    ← current position (update every session)
│   └── log/               ← movements, boundaries, uncertainties
├── tests/
│   ├── structural.py      ← tree shape
│   └── conformance.py     ← MCP ↔ delegation consistency
└── meta/
    ├── SOURCE             ← version pinning
    ├── PROVENANCE.md      ← the decision state space
    └── FEEDBACK.md        ← export to meta OE
```

**Continuation record.** On entry: read `trace/CONTINUATION.md`. On exit:
update it. On significant movement: add `trace/log/NNN-<name>.md`.
The record is the current position, not a changelog.

**MCP.** `mcp/config.yaml` defines servers and profile scoping.
`mcp/delegation.yaml` defines profile routing. The orchestrator sees no
MCP servers. Known limitation: Hermes #146318 (profile-routed subagents
inherit parent's toolset). Workaround: parent has no MCP connections.

**Level 1 tasks** (build/extend MCP tools, pipeline, synthesis code) are
handled by a coding agent with write access to the MCP codebases. Not
profile-routed. Level 2 tasks (extract, apply, re-layer) are profile-routed.

**Meta OE.** `incus-skills/operational-method-ecology`. Lateral.
Lessons with broader applicability than this domain are exported via
`meta/FEEDBACK.md`. This repo does not defer to the meta OE for its
own definitions.

---

## Provenance

| Source | Revision |
|--------|----------|
| Content-Emission Policy (`incus-skills/skills-development`) | 2.0.0 |
| Diagram Policy (`incus-skills/skills-development`) | 2.2 |
| Meta OE (`incus-skills/operational-method-ecology`) | — |
| Meta-Benjolin (Madaghiele et al., *Organised Sound* 30(3)) | Jan 2026 |
| Space DJ (Magenta) | Nov 2025 |
| ACE-Step 1.5 (MIT, 4B DiT) | Dec 2026 |
| Max Planck / Göttingen swing research | 2019–2022 |
| Leman & Naveda (samba perception) | — |
| Eibensteiner (grammar-based procedural composition) | 2018 |
| EvoSkill (self-evolving agent framework) | 2026 |
| Reflexion (Shinn et al.) | 2023 |
| Voyager (Wang et al.) | 2023 |
| Gibson & Dworkin (cryptic genetic variation) | 2004 |
| Waddington (canalization) | 1956 |

---

The grammar instance is an inhabitant. The track is a projection from
a profile. The OE evolves. The view is infinite.
