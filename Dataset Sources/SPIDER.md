### 🦴 SPIDER

**Study**: van der Graaf, et al. (2024). Lumbar spine segmentation in MR images: a dataset and a public benchmark.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                 |
|-------------------------|-----------------------------------------|
| **📛 Title**            | SPIDER                                  |
| **🔗 Source**           | https://zenodo.org/records/10159290     |
| **🦴 Target Organ**     | Skeletal System (Bone and Spine)        |
| **📅 Last Accessed**    | December 18, 2026                       |
| **🎯 Supported Tasks**  | ✂️ Segmentation (IVD; Vertebrae; Spine) |
| **📐 Image Size**       | ❓ Not specified in the source record   |
| **📁 Data Format**      | ❓ Not specified in the source record   |
| **👥 Demographics**     | ❓ Not specified in the source record   |
| **🔄 Train/Test Split** | ❓ Not specified in the source record   |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 447                              |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC 4.0                           |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of ivd; vertebrae; spine.
- **Target Structures**: 15 label(s) in the source record (IVD; Vertebrae; Spine).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for ivd; vertebrae; spine, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC 4.0.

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
@article{spider,
title={Lumbar spine segmentation in MR images: a dataset and a public benchmark},
author={van der Graaf, Jasper W and van Hooff, Miranda L and Buckens, Constantinus FM and Rutten, Matthieu and van Susante, Job LC and Kroeze, Robert Jan and de Kleuver, Marinus and van Ginneken, Bram and Lessmann, Nikolas},
journal={Scientific Data},
volume={11},
number={1},
pages={264},
year={2024}
}
```

---
