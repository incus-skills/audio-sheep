---
name: analyst
description: "Profile: feature geometry. Feature extraction, grammar induction, VAE encoding. Read-only audio access. No generation, no playback."
version: 3.0.0
metadata:
  hermes:
    tags: [Analysis, Grammar, Feature-Extraction, VAE]
    related_skills: [audio-sheep, critic]
---

# Analyst — Feature Geometry

## When to Load

- Extracting features from a track (BPM, key, energy, spectral, chroma)
- Inducing a grammar from a track's segment sequence
- Computing z-coordinates in the VAE latent space
- Running change-point detection for segmentation

## MCP Tools (in context)

- `audio-analyzer-rs`: spectral, harmonic, rhythm, timbre, structural sections
- `mcp-music-analysis`: beat/tempo, MFCC, spectral centroid, onset detection
- `mixx-dj-mcp` (read-only): `mixx_analyze` for initial BPM/key/energy

## Pipeline

1. **Feature extraction** (librosa + audio-analyzer-rs)
2. **Segmentation** (change-point detection, ruptures DynamicProgrammer)
3. **Grammar induction** (cluster → labels → transitions → production rules)
4. **VAE encoding** (spectrogram → z-coordinate)

## Do This

- Always normalize features before clustering
- Record the feature extraction parameters in the grammar instance
- Tag the z-coordinate with the VAE version (it changes on retrain)

## Not This

- Do not generate audio. That's the renderer's projection.
- Do not control playback. That's the performer's projection.
- Do not modify the grammar formalism. That's a core/ change with trace update.
