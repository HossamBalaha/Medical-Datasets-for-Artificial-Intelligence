### 👁️ RAVIR

**Study**: Hatamizadeh, et al. (2022). RAVIR: A dataset and methodology for the semantic segmentation and quantitative
analysis of retinal arteries and veins in infrared reflectance imaging. IEEE Journal of Biomedical and Health
Informatics.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                      |
|-------------------------|----------------------------------------------|
| **📛 Title**            | RAVIR                                        |
| **🔗 Source**           | https://ravir.grand-challenge.org/           |
| **👁️ Target Organ**     | Eye (Retina / Fundus)                        |
| **📅 Last Accessed**    | December 18, 2026                            |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal Arteries and Veins) |
| **📐 Image Size**       | ❓ Not specified in the source record        |
| **📁 Data Format**      | ❓ Not specified in the source record        |
| **👥 Demographics**     | ❓ Not specified in the source record        |
| **🔄 Train/Test Split** | ❓ Not specified in the source record        |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 23                       |
| **🏥 Imaging Modality** | Color Fundus Photography |
| **🔐 License**          | CC BY-NC-SA              |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of retinal arteries and veins.
- **Target Structures**: 2 label(s) in the source record (Retinal Arteries and Veins).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for retinal arteries and veins, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC BY-NC-SA.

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
@article{hatamizadeh2022ravir,
title={RAVIR: A dataset and methodology for the semantic segmentation and quantitative analysis of retinal arteries and veins in infrared reflectance imaging},
author={Hatamizadeh, Ali and Hosseini, Hamid and Patel, Niraj and Choi, Jinseo and Pole, Cameron C and Hoeferlin, Cory M and Schwartz, Steven D and Terzopoulos, Demetri},
journal={IEEE Journal of Biomedical and Health Informatics},
volume={26},
number={7},
pages={3272--3283},
year={2022}
}
```

---
