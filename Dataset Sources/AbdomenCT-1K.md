### 🫀 AbdomenCT-1K

**Study**: Ma, et al. (2022). AbdomenCT-1K: Is Abdominal Organ Segmentation a Solved Problem?. IEEE Transactions on
Pattern Analysis and Machine Intelligence.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                               |
|-------------------------|-------------------------------------------------------|
| **📛 Title**            | AbdomenCT-1K                                          |
| **🔗 Source**           | https://github.com/JunMa11/AbdomenCT-1K               |
| **🩺 Target Organ**     | Digestive System (Liver)                              |
| **📅 Last Accessed**    | December 18, 2026                                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Liver / Kidneys / Pancreas / Spleen) |
| **📐 Image Size**       | ❓ Not specified in the source record                 |
| **📁 Data Format**      | ❓ Not specified in the source record                 |
| **👥 Demographics**     | ❓ Not specified in the source record                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                 |

#### 📊 Dataset Composition

| Category                | Details                  |
|-------------------------|--------------------------|
| **🖼️ Total Images**     | 1056                     |
| **🏥 Imaging Modality** | Computed Tomography (CT) |
| **🔐 License**          | CC-BY-NC                 |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of liver, kidneys, pancreas, spleen.
- **Target Structures**: 4 label(s) in the source record (Liver, Kidneys, Pancreas, Spleen).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for liver, kidneys, pancreas, spleen, built for segmentation research.
- 📅 The source record dates the collection to 2022.
- 🔐 License: CC-BY-NC.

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
@article{Ma-2021-AbdomenCT-1K,
author={Ma, Jun and Zhang, Yao and Gu, Song and Zhu, Cheng and Ge, Cheng and Zhang, Yichi and An, Xingle and Wang, Congcong and Wang, Qiyuan and Liu, Xin and Cao, Shucheng and Zhang, Qi and Liu, Shangqing and Wang, Yunpeng and Li, Yuhui and He, Jian and Yang, Xiaoping},
journal={IEEE Transactions on Pattern Analysis and Machine Intelligence},
title={AbdomenCT-1K: Is Abdominal Organ Segmentation a Solved Problem?},
year={2022},
volume={44},
number={10},
pages={6695-6714}
}
```

---
