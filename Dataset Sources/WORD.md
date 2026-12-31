### 🩺 WORD

**Study**: Luo, et al. (2022). WORD: A large scale dataset, benchmark and clinical applicable study for abdominal organ
segmentation from CT image. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | WORD                                  |
| **🔗 Source**           | https://github.com/HiLab-git/WORD     |
| **🧬 Target Organ**     | Abdominal Region (Multi-organ)        |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdomen organs)      |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                         |
|-------------------------|---------------------------------|
| **🖼️ Total Images**     | 170                             |
| **🏥 Imaging Modality** | Computed Tomography (CT)        |
| **🔐 License**          | GNU General Public License v3.0 |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of abdomen organs.
- **Target Structures**: 16 label(s) in the source record (Abdomen organs).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for abdomen organs, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: GNU General Public License v3.0.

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
@article{luo2022word,
title={WORD: A large scale dataset, benchmark and clinical applicable study for abdominal organ segmentation from CT image},
author={Luo, Xiangde and Liao, Wenjun and Xiao, Jianghong and Chen, Jieneng and Song, Tao and Zhang, Xiaofan and Li, Kang and Metaxas, Dimitris N and Wang, Guotai and Zhang, Shaoting},
journal={Medical Image Analysis},
volume={82},
pages={102642},
year={2022}
}
```

---
