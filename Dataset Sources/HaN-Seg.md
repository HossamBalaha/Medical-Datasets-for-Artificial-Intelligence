### 🗣️ HaN-Seg

**Study**: Podobnik, et al. (2023). HaN-Seg: The head and neck organ-at-risk CT and MR segmentation dataset. Medical
physics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | HaN-Seg                               |
| **🔗 Source**           | https://zenodo.org/records/7442914    |
| **🗣️ Target Organ**     | Head and Neck Region                  |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Head)                |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 42                       |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC BY NC-ND              |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of head.
- **Target Structures**: 30 label(s) in the source record (Head).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for head, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC BY NC-ND.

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
@article{podobnik2023han,
title={HaN-Seg: The head and neck organ-at-risk CT and MR segmentation dataset},
author={Podobnik, Ga{\v{s}}per and Strojan, Primo{\v{z}} and Peterlin, Primo{\v{z}} and Ibragimov, Bulat and Vrtovec, Toma{\v{z}}},
journal={Medical physics},
volume={50},
number={3},
pages={1917--1927},
year={2023}
}
```

---
