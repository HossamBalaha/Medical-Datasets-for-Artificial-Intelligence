### 👁️ Cataract-1K

**Study**: Ghamsarian, et al. (2024). Cataract-1K: Cataract Surgery Dataset for Lens Incision Detection and Grading.
arXiv.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                              |
|-------------------------|----------------------------------------------------------------------|
| **📛 Title**            | Cataract-1K                                                          |
| **🔗 Source**           | https://github.com/Negin-Ghamsarian/Cataract-1K                      |
| **👁️ Target Organ**     | Eye (Eye)                                                            |
| **📅 Last Accessed**    | December 31, 2026                                                    |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification, ✂️ Segmentation (Surgical instruments) |
| **📐 Image Size**       | ❓ Not specified in the source record                                |
| **📁 Data Format**      | Video files (MP4/MOV)                                                |
| **👥 Demographics**     | ❓ Not specified in the source record                                |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 1,000                                 |
| **🏥 Imaging Modality** | Microscopy                            |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of eye.
- **Target Structures**: 13 types of Surgical Phases, 12 types of Segmentations, 2 types of Anomaly Detection. label(s)
  in the source record (Eye)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of eye.
- **Number of Classes**: Multiclass (13 surgical phases and instrument types)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries voxel-level annotations for eye, assembled for segmentation research.
- 🔐 License: ❓ Not specified in the source record.

#### ⚠️ Usage Considerations

| Aspect                  | Recommendation                                                                                                                                                                      |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Structure Balance**   | The target structures differ in size and prevalence; report per-structure Dice and surface distances, not only the case-level mean.                                                 |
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
@inproceedings{Cataract-1K,
author    = {Negin Ghamsarian and
Yosuf El-Shabrawi and
Sahar Nasirihaghighi and
Doris Putzgruber-Adamitsch and
Martin Zinkernagel and
Sebastian Wolf and
Klaus Schoeffmann and
Raphael Sznitman},
title     = {Cataract-1K: Cataract Surgery Dataset for Scene Segmentation, Phase Recognition, and Irregularity Detection (to appear)},

}
```

---
