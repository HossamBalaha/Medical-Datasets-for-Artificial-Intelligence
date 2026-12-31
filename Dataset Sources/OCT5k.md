### 👁️ OCT5k

**Study**: Arikan, et al. (2025). OCT5k: A dataset of multi-disease and multi-graded annotations for retinal layers.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                        |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | OCT5k                                                                                                                                          |
| **🔗 Source**           | https://rdr.ucl.ac.uk/articles/dataset/OCT5k_A_dataset_of_multi-disease_and_multi-graded_annotations_for_retinal_layers/22128671?file=44436359 |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                                                                                                                          |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                              |
| **🎯 Supported Tasks**  | ✂️ Segmentation (retinal layers)                                                                                                               |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                          |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                          |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                          |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                          |

#### 📊 Dataset Composition

| Category                | Details                            |
|-------------------------|------------------------------------|
| **🖼️ Total Images**     | 1672                               |
| **🏥 Imaging Modality** | Optical Coherence Tomography (OCT) |
| **🔐 License**          | CC0 1.0                            |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of retinal layers.
- **Target Structures**: 5 label(s) in the source record (retinal layers).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for retinal layers, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC0 1.0.

#### ⚠️ Usage Considerations

| Aspect                | Recommendation                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance** | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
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
@article{arikan2025oct5k,
title={OCT5k: A dataset of multi-disease and multi-graded annotations for retinal layers},
author={Arikan, Mustafa and Willoughby, James and Ongun, Sevim and Sallo, Ferenc and Montesel, Andrea and Ahmed, Hend and Hagag, Ahmed and Book, Marius and Faatz, Henrik and Cicinelli, Maria Vittoria and others},
journal={Scientific Data},
volume={12},
number={1},
pages={267},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
