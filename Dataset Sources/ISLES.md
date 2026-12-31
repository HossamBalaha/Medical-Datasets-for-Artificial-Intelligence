### 🧠 ISLES

**Study**: Hernandez Petzsche, et al. (2022). ISLES 2022: A multi-center magnetic resonance imaging stroke lesion
segmentation dataset. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                  |
|-------------------------|------------------------------------------|
| **📛 Title**            | ISLES                                    |
| **🔗 Source**           | https://zenodo.org/records/7960856       |
| **🧠 Target Organ**     | Central Nervous System (Brain)           |
| **📅 Last Accessed**    | December 18, 2026                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Ischemic stroke lesion) |
| **📐 Image Size**       | ❓ Not specified in the source record    |
| **📁 Data Format**      | ❓ Not specified in the source record    |
| **👥 Demographics**     | ❓ Not specified in the source record    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record    |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 180                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC-BY-4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of ischemic stroke lesion.
- **Target Structures**: 1 label(s) in the source record (Ischemic stroke lesion).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for ischemic stroke lesion, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC-BY-4.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground** | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
| **Split Discipline**  | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

#### 💡 Suggested Preprocessing Pipeline

1. **Preserve the Metadata**: Load the images with the publisher's reference reader and keep the original spacing,
   orientation, and label definitions.
2. **Normalize per Modality**: Apply the modality's standard intensity scheme (windowing for CT, per-volume z-scoring
   for MRI, stain normalization for histology).
3. **Resample and Patch**: Resample to the model's working resolution, pad or crop to a coherent patch grid, and keep
   the original resolution for final metric computation.
4. **Validate the Labels**: Reconcile the label set against the source record before training; unexpected label values
   usually indicate a silent reader or encoding mismatch.

#### 📚 Citation

```bibtex
@article{hernandez2022isles,
title={ISLES 2022: A multi-center magnetic resonance imaging stroke lesion segmentation dataset},
author={Hernandez Petzsche, Moritz R and de la Rosa, Ezequiel and Hanning, Uta and Wiest, Roland and Valenzuela, Waldo and Reyes, Mauricio and Meyer, Maria and Liew, Sook-Lei and Kofler, Florian and Ezhov, Ivan and others},
journal={Scientific Data},
volume={9},
number={1},
pages={762},
year={2022}
}
```

---
