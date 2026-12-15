# ACE-Step 1.5 — Reference

## The Melt

ACE-Step 1.5 is the rendering engine. Its latent space is the melt.
Your grammar provides the nucleation sites.

## LoRA as Seed Crystals

- Train: 8 songs, 1 hour, 12GB VRAM
- One LoRA adapter per grammar instance in the library
- Blend adapters for crossover (continuous interpolation in latent space)
- **Qaida rule:** only use adapters from parent grammars

## The Missing Bridge

Grammar parameter vector → steering vector.
Train a small MLP probe: grammar params → residual stream activations.
~125k parameters. One day to build.
