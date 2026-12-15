# VAE — Reference

## Architecture (Meta-Benjolin pattern)

- Input: 30s spectrogram windows (128×1024) from rendered tracks
- Latent: 3D (navigable) or 32D (full, with active subset)
- Training: corpus of rendered tracks from the grammar library
- Output: z-coordinate per window; track position = centroid; track orbit = path

## Retraining

- Trigger: topology change (new production rule, significant centroid shift, new profile)
- Process: retrain on updated corpus, re-project all existing instances
- Version: increment VAE version tag, invalidate old z-coordinates

## Navigation

- **Crossfade:** linear interpolation in z-space
- **Meander:** geodesic in z-space, decode at each point
- **Jump cut:** direct z change, no interpolation
