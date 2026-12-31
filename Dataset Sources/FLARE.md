### 🧬 FLARE

**Study**: Ma, et al. (2023). Unleashing the Strengths of Unlabeled Data in Federated Learning for Medical Image
Segmentation. Medical Image Analysis.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                          |
|-------------------------|------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | FLARE                                                                                                            |
| **🔗 Source**           | https://flare22.grand-challenge.org/                                                                             |
| **🩺 Target Organ**     | Abdomen                                                                                                          |
| **📅 Last Accessed**    | December 31, 2026                                                                                                |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Abdominal organs and tumors)                                                                    |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                            |
| **📁 Data Format**      | NIfTI compressed volumes (.nii.gz)                                                                               |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                            |
| **🔄 Train/Test Split** | ✅ Yes (as recorded in the source: 50 annotated, 2000 unannotated for training; 50 for validation; 200 for test) |

| Category                | Details                                                                                                                                                                   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **🖼️ Total Images**     | A cumulative series: 361 labeled and 50 unlabeled CT volumes (2021), 2,050 volumes with 50 labeled (2022), 4,500 volumes (2023), and 14,817 volumes across the 2024 tasks |
| **🏥 Imaging Modality** | Computed Tomography (CT)                                                                                                                                                  |
| **🔐 License**          | ❓ Not specified in the source record                                                                                                                                     |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of kidney, liver, pancreas, spleen, stomach, esophagus, duodenum, adrenal gland.
- **Target Structures**: 13 label(s) in the source record (Kidney, Liver, Pancreas, Spleen, Stomach, Esophagus,
  Duodenum, Adrenal Gland)

#### 💡 Usage Notes

- 📅 The source record dates the collection to March 2022.
- ✅ Carries voxel-level annotations for kidney, liver, pancreas, spleen, stomach, esophagus, duodenum, adrenal gland,
  assembled for segmentation research.
- A multi-year benchmark family (2021–2024) with cumulative partially labeled and unlabeled abdominal CT volumes for
  whole-organ and tumor segmentation.
- The editions introduced federated-learning and continual-learning settings in 2022 and 2023.
- 🔐 License: Not specified in the source record.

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
@article{FLARE22,
author = {Jun Ma and Yao Zhang and Song Gu and Cheng Ge and Shihao Ma and Adamo Young and Cheng Zhu and Kangkang Meng and Xin Yang and Ziyan Huang and Fan Zhang and Wentao Liu and YuanKe Pan and Shoujin Huang and Jiacheng Wang and Mingze Sun and Weixin Xu and Dengqiang Jia and Jae Won Choi and Natália Alves and Bram de Wilde and Gregor Koehler and Yajun Wu and Manuel Wiesenfarth and Qiongjie Zhu and Guoqiang Dong and Jian He and the FLARE Challenge Consortium and Bo Wang},
title = {Unleashing the Strengths of Unlabeled Data in Pan-cancer Abdominal Organ Quantification: the FLARE22 Challenge},
year = {2023},
journal = {arXiv preprint arXiv:2308.05862},
}
```

---
