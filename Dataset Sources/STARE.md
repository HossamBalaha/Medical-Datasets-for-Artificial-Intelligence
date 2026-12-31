### 👁️ STARE

**Study**: Hoover, et al. (2000). Locating Blood Vessels in Retinal Images by Piecewise Threshold Probing of a Matched
Filter Response. IEEE Transactions on Medical Imaging.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                               |
|-------------------------|-----------------------------------------------------------------------|
| **📛 Title**            | STARE                                                                 |
| **🔗 Source**           | https://cecas.clemson.edu/~ahoover/stare/                             |
| **👁️ Target Organ**     | Retina (Fundus blood vessels)                                         |
| **📅 Last Accessed**    | December 31, 2026                                                     |
| **🎯 Supported Tasks**  | ✂️ Segmentation (Retinal vessels), 🏷️ Binary Classification (Disease) |
| **📐 Image Size**       | 605 × 700 pixels                                                      |
| **📁 Data Format**      | ❓ Not specified in the source record                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 20                                    |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of fundus blood vessels.
- **Target Structures**: 1 label(s) in the source record (Fundus blood vessels)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of fundus blood vessels.
- **Number of Classes**: Binary (vessel vs. background)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2000.
- ✅ Carries voxel-level annotations for fundus blood vessels, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sparse Foreground**   | A single target structure makes the mask sparse; track Dice alongside boundary or Hausdorff metrics, and consider boundary-weighted or topology-aware losses.                       |
| **Class Balance**       | The class frequencies are uneven; report per-class precision, recall, and F1 alongside the overall accuracy, and consider class weighting or resampling.                            |
| **External Validation** | A single-center or single-scanner collection transfers poorly; validate any trained model on an external cohort before drawing clinical conclusions.                                |
| **Split Discipline**    | Follow the publisher's official train/validation/test split when one ships with the data; for challenge collections, keep the held-out set untouched for leaderboard comparability. |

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
@ARTICLE{845178,
author={Hoover, A.D. and Kouznetsova, V. and Goldbaum, M.},
journal={IEEE Transactions on Medical Imaging},
title={Locating blood vessels in retinal images by piecewise threshold probing of a matched filter response},
year={2000},
volume={19},
number={3},
pages={203-210},
doi={10.1109/42.845178}}
```

---
