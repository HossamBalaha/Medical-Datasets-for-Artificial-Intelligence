### 🩺 JNU-IFM: Pubic Symphysis and Fetal Head Ultrasound (ps-fh-aop-2023)

**Study**: Lu, et al. (2022). The JNU-IFM dataset for segmenting pubic symphysis-fetal head. Data in Brief.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                             |
|-------------------------|---------------------------------------------------------------------|
| **📛 Title**            | JNU-IFM: Pubic Symphysis and Fetal Head Ultrasound (ps-fh-aop-2023) |
| **🔗 Source**           | https://zenodo.org/record/7851339#.ZEH6eHZBztU                      |
| **🩺 Target Organ**     | Pelvic Region (Prostate, Bladder, Cervix, Symphysis)                |
| **📅 Last Accessed**    | December 18, 2026                                                   |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Pubic symphysis Fetal head)                        |
| **📐 Image Size**       | ❓ Not specified in the source record                               |
| **📁 Data Format**      | ❓ Not specified in the source record                               |
| **👥 Demographics**     | ❓ Not specified in the source record                               |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                               |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 4000                       |
| **🏥 Imaging Modality** | Medical Ultrasound Imaging |
| **🔐 License**          | CC BY 4.0                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of pubic symphysis fetal head.
- **Target Structures**: 2 label(s) in the source record (Pubic symphysis Fetal head).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for pubic symphysis fetal head, built for segmentation research.
- 📅 The source record dates the collection to 2023.
- 🔐 License: CC BY 4.0.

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
@article{lu2022jnu,
title={The JNU-IFM dataset for segmenting pubic symphysis-fetal head},
author={Lu, Yaosheng and Zhou, Mengqiang and Zhi, Dengjiang and Zhou, Minghong and Jiang, Xiaosong and Qiu, Ruiyu and Ou, Zhanhong and Wang, Huijin and Qiu, Di and Zhong, Mei and others},
journal={Data in Brief},
volume={41},
pages={107904},
year={2022}
}
```

---
