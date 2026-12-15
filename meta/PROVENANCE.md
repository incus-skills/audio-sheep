# Provenance — Decision State Space

**Destination:** The grammar instance is an inhabitant. The track is a
projection from a profile. The OE evolves. The view is infinite.

**Initiation:** "Gameplay music SuperCollider" — a question about how to
make adaptive game scores.

This document records the state space of the decisions and one specific
pass through it. The state space is the structure. The pass is one path.
Other paths are valid. Re-entry is explicit.

---

## State Space

The nodes are **states**, not steps. You can enter at any state.
Transitions are bidirectional where re-projection is valid.
Cold storage is a meta-state: rejection is not terminal.
Topology change (OE evolution) reshapes the available transitions.

```mermaid
stateDiagram-v2
    [*] --> INITIATION
    [*] --> GRAMMAR_EXTRACTION : entry: have a track, want its grammar
    [*] --> STATE_SPACE : entry: have grammars, want geometry
    [*] --> MELT : entry: have a space, want to render
    [*] --> CRYSTALLISATION : entry: have a render, want evaluation

    INITIATION --> REVERSE_MAPPING : the form must be generated
    REVERSE_MAPPING --> MACRO_MICRO : two layers, not one
    MACRO_MICRO --> NON_ISOCHRONY : the micro layer has a dial
    NON_ISOCHRONY --> GRAMMAR_EXTRACTION : the structure is extractable
    GRAMMAR_EXTRACTION --> LEVELS : the pipeline needs agents
    LEVELS --> SELF_ITERATIVE : the agents must self-iterate
    SELF_ITERATIVE --> STATE_SPACE : the genomes need geometry
    STATE_SPACE --> KAID : transitions between genomes are typed
    KAID --> CRYSTALLISATION : selection is four-part
    CRYSTALLISATION --> MELT : the neural model is the medium
    MELT --> PROFILES : the profiles are vantage points
    PROFILES --> OE : the container is the primary artifact
    OE --> DESTINATION

    CRYSTALLISATION --> NON_ISOCHRONY : re-project: adjust deviation
    CRYSTALLISATION --> MACRO_MICRO : re-project: rethink structure
    MELT --> STATE_SPACE : re-project: VAE retrain
    PROFILES --> LEVELS : re-project: rethink architecture
    OE --> STATE_SPACE : topology change: space reshapes
    OE --> GRAMMAR_EXTRACTION : topology change: new production rules

    CRYSTALLISATION --> COLD_STORAGE : reject (checks 1-3)
    COLD_STORAGE --> CRYSTALLISATION : re-entry on topology change
    CRYSTALLISATION --> [*] : reject (check 4, permanent)

    note right of COLD_STORAGE
        Priority decay ×0.8 per failed re-entry.
        Never deleted. Re-entry trigger: topology change.
    end note

    note right of OE
        Topology change reshapes the state space:
        new production rules, VAE retrain,
        significant centroid shift, new profile.
    end note
```

## Pass (this session)

One specific path through the state space. Not the only valid path.

```mermaid
flowchart TD
    A["0 · Initiation"] --> B["1 · Reverse mapping"]
    B --> C["2 · Macro / micro"]
    C --> D["3 · Non-isochrony"]
    D --> E["4 · Grammar extraction"]
    E --> F["5 · L1 / L2"]
    F --> G["6 · Self-iterative loop"]
    G --> H["7 · State space (VAE)"]
    H --> I["8 · Kaid"]
    I --> J["9 · Crystallisation"]
    J --> K["10 · Melt / nucleation"]
    K --> L["11 · Profiles"]
    L --> M["12 · OE"]
    M --> N["13 · Destination"]

    style A fill:#f9f,stroke:#333
    style N fill:#9f9,stroke:#333
```

This pass entered at INITIATION and exited at DESTINATION.
It did not visit COLD_STORAGE. It did not re-project.
A different session might enter at GRAMMAR_EXTRACTION, pass through
CRYSTALLISATION, be rejected to COLD_STORAGE, re-enter on a topology
change, and exit at MELT. That path is equally valid.

---

## States

| State | Boundary | Entry condition | Resolves |
|-------|----------|----------------|----------|
| **INITIATION** | Adaptive game music: the score responds to the player. | No prior context. | Establishes the problem. |
| **REVERSE_MAPPING** | Game state selects the production rule, not the other way. | The form must be generated. | Dissolves the "static soundtrack" frame. |
| **MACRO_MICRO** | Structure to key into + ambiguity for expression. | Two layers, not one. | Splits the music into two categorically distinct layers. |
| **NON_ISOCHRONY** | The deviation from the isochronous grid is the tension. 6–60 ms. | The micro layer needs a continuous dial. | Bounded by the entrainment window. |
| **GRAMMAR_EXTRACTION** | A track's structure can be extracted as a CFG. | You have a reference track. | Makes the grammar inducible. |
| **LEVELS** | L1 and L2 have different agent shapes. | The pipeline needs to be built. | Prevents conflation. |
| **SELF_ITERATIVE** | On failure, must produce a skill library delta. | The agents must improve. | Makes the skill tree alive. |
| **STATE_SPACE** | The grammar instances live in a VAE latent space. | The genomes need geometry. | The track is a view; the space is the object. |
| **KAID** | Transitions between genomes are typed. | The state space is navigable. | Completes the transition taxonomy. |
| **CRYSTALLISATION** | Four-part check with re-entry mechanism. | You have a rendered track. | Distinguishes premature collapse from adequate ordering. |
| **MELT** | The neural model's latent space is the medium. | You have a space and want to render. | Reframes the AI model from tool to medium. |
| **PROFILES** | The five profiles are vantage points, not job descriptions. | The agent architecture needs to be understood. | A new profile is a topology change. |
| **OE** | The ecology is the container. The genome is an inhabitant. | The hierarchy needs to be corrected. | The OE evolves. The repo is structured around the ecology. |
| **DESTINATION** | The four-clause constraint. The view is infinite. | All prior states are committed. | The project's governing principle. |

---

## Branches (rejected alternatives)

| State | Branch considered | Rejected because |
|-------|------------------|-----------------|
| REVERSE_MAPPING | Vertical layering / horizontal resequencing | Changes which content plays, not the form. |
| MACRO_MICRO | Single-layer music | No ambiguity = no space for expressive response. |
| GRAMMAR_EXTRACTION | HMM / McFee latent repetition | Heavier, requires annotated corpus. |
| STATE_SPACE | Fixed VAE (Space DJ pattern) | The space must evolve. |
| STATE_SPACE | Growing latent dimensionality | Impractical. Fixed 32D with active subset. |
| CRYSTALLISATION | Delete rejected candidates | Loses cryptic variation. |
| MELT | Use model output directly (no grammar) | Premature collapse. Nucleation is required. |
| PROFILES | Profile segmentation as "job descriptions" | Implies static roles. Profiles are axes of projection. |
| OE | "The grammar instance is the primary artifact" | Collapses the hierarchy. |
| DESTINATION | Three-clause version | Describes re-entry. The fourth clause makes it inexhaustible. |

---

## Provenance

| Policy / Reference | Source | Revision |
|--------------------|--------|----------|
| Diagram Policy | `incus-skills/skills-development` | 2.2 |
| Content-Emission Policy | `incus-skills/skills-development` | 2.0.0 |
| Meta OE | `incus-skills/operational-method-ecology` | — |

*The state space is the structure. The pass is one path.
Other paths are valid. Re-entry is explicit. The space evolves.*
