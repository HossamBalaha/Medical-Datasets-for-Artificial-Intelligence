### 🗣️ STS-2D-Tooth

**Study**: Wang, et al. (2025). A multi-modal dental dataset for semi-supervised deep learning image segmentation.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                               |
|-------------------------|---------------------------------------|
| **📛 Title**            | STS-2D-Tooth                          |
| **🔗 Source**           | https://zenodo.org/records/10597292   |
| **🗣️ Target Organ**     | Oral Cavity (Teeth / Dentition)       |
| **📅 Last Accessed**    | December 18, 2026                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (tooth)               |
| **📐 Image Size**       | ❓ Not specified in the source record |
| **📁 Data Format**      | ❓ Not specified in the source record |
| **👥 Demographics**     | ❓ Not specified in the source record |
| **🔄 Train/Test Split** | ❓ Not specified in the source record |

#### 📊 Dataset Composition

| Category                | Details                    |
|-------------------------|----------------------------|
| **🖼️ Total Images**     | 900                        |
| **🏥 Imaging Modality** | Radiographic X-ray Imaging |
| **🔐 License**          | CC BY 4.0                  |

#### 🏷️ Segmentation Task Details

- **Task Type**: segmentation of tooth.
- **Target Structures**: 1 label(s) in the source record (tooth).

#### 💡 Usage Notes

- ✅ Carries pixel-level annotations for tooth, built for segmentation research.
- 📅 The source record dates the collection to 2025.
- 🔐 License: CC BY 4.0.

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
@article{wang2025multi,
title={A multi-modal dental dataset for semi-supervised deep learning image segmentation},
author={Wang, Yaqi and Ye, Fan and Chen, Yifei and Wang, Chengkai and Wu, Chengyu and Xu, Feng and Ma, Zhean and Liu, Yi and Zhang, Yifan and Cao, Mingguo and others},
journal={Scientific Data},
volume={12},
number={1},
pages={117},
year={2025},
publisher={Nature Publishing Group UK London}
}
```

---
