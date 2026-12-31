### 👁️ FIVES

**Study**: Jin, et al. (2022). Fives: A fundus image dataset for artificial Intelligence based vessel segmentation.
Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                                       |
|-------------------------|---------------------------------------------------------------------------------------------------------------|
| **📛 Title**            | FIVES                                                                                                         |
| **🔗 Source**           | https://figshare.com/articles/figure/FIVES_A_Fundus_Image_Dataset_for_AI-based_Vessel_Segmentation/19688169/1 |
| **👁️ Target Organ**     | Retina (Fundus Blood Vessels)                                                                                 |
| **📅 Last Accessed**    | December 31, 2026                                                                                             |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vessels)                                                                             |
| **📐 Image Size**       | 2048 × 2048 pixels                                                                                            |
| **📁 Data Format**      | ❓ Not specified in the source record                                                                         |
| **👥 Demographics**     | ❓ Not specified in the source record                                                                         |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                                         |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 800                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of fundus blood vessels.
- **Target Structures**: 1 label(s) in the source record (Fundus Blood Vessels)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2022.
- ✅ Carries voxel-level annotations for fundus blood vessels, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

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
@article{jin2022fives,
title={Fives: A fundus image dataset for artificial Intelligence based vessel segmentation},
author={Jin, Kai and Huang, Xingru and Zhou, Jingxing and Li, Yunxiang and Yan, Yan and Sun, Yibao and Zhang, Qianni and Wang, Yaqi and Ye, Juan},
journal={Scientific Data},
volume={9},
number={1},
pages={475},
year={2022},
publisher={Nature Publishing Group UK London}
}
```

---
