### 🧠 Hippo

**Study**: Chu, et al. (2025). A paired dataset of multi-modal MRI at 3 Tesla and 7 Tesla with manual hippocampal
subfield segmentations. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                                                                                                  |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | Hippo                                                                                                                                                                                    |
| **🔗 Source**           | https://plus.figshare.com/articles/dataset/A_paired_dataset_of_multi-modal_MRI_at_3_Tesla_and_7_Tesla_with_manual_hippocampal_subfield_segmentations_on_7T_T2-weighted_images/26075713/1 |
| **🧠 Target Organ**     | Central Nervous System (Brain)                                                                                                                                                           |
| **📅 Last Accessed**    | December 18, 2026                                                                                                                                                                        |
| **🎯 Supported Tasks**  | ✂️ Segmentation (hippocampal formation subfields (ERC / SUB / CA1 / DG-CA4 / CA2 / CA3 / the hippocampal tail))                                                                          |
| **📐 Image Size**       | ❓ Not specified in the source record                                                                                                                                                    |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                                                                                                    |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                                                                                                    |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                                                                                                    |

#### 📊 Dataset Composition

| Category                | Details                          |
|-------------------------|----------------------------------|
| **🖼️ Total Images**     | 20                               |
| **🏥 Imaging Modality** | Magnetic Resonance Imaging (MRI) |
| **🔐 License**          | CC BY 4.0                        |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of hippocampal formation subfields (erc, sub, ca1, dg-ca4, ca2, ca3, the hippocampal
  tail).
- **Target Structures**: 7 label(s) in the source record (hippocampal formation subfields (ERC, SUB, CA1, DG-CA4, CA2,
  CA3, the hippocampal tail)).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for hippocampal formation subfields (erc, sub, ca1, dg-ca4, ca2, ca3, the
  hippocampal tail), built for segmentation research.
- 📅 The source record dates the collection to 2025.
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
@article{chu2025paired,
title={A paired dataset of multi-modal MRI at 3 Tesla and 7 Tesla with manual hippocampal subfield segmentations},
author={Chu, Lei and Ma, Baoqiang and Dong, Xiaoxi and He, Yirong and Che, Tongtong and Zeng, Debin and Zhang, Zihao and Li, Shuyu},
journal={Scientific Data},
volume={12},
number={1},
pages={260},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
