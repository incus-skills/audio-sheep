# Feature Extraction — Reference

## Required Features

| Feature | Source | Use |
|---------|--------|-----|
| IOI (inter-onset interval) | librosa onset detection | Tempo trajectory, non-isochrony measurement |
| RMS | librosa.feature.rms | Energy per frame |
| Spectral flux | librosa.feature.spectral_flux | Rhythmic density |
| Spectral centroid | librosa.feature.spectral_centroid | Timbral brightness / filter state |
| Spectral contrast | librosa.feature.spectral_contrast | Textural complexity |
| Chroma (CQT) | librosa.feature.chroma_cqt | Harmonic content per segment |
| MFCC | librosa.feature.mfcc | Timbral fingerprint |

## Segmentation

- Algorithm: ruptures DynamicProgrammer, model="rbf"
- min_size: 4 seconds
- Input: column-stacked, normalized feature matrix

## Grammar Induction

- Cluster segment profiles (KMeans, k=2..8, silhouette score)
- Convert to label sequence
- Count bigram transitions → production rules
- Extract per-symbol parameter ranges (macro) and micro pools
