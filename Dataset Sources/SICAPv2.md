### 🩺 SICAPv2

**Study**: Silva-Rodríguez, et al. (2020). Going Deeper Through the Gleason Scoring Scale in Convolutional Networks for
Prostate Cancer Detection. IEEE International Conference on Image Processing (ICIP).
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                               |
|-------------------------|---------------------------------------------------------------------------------------|
| **📛 Title**            | SICAPv2                                                                               |
| **🔗 Source**           | https://data.mendeley.com/datasets/9xxm58dvs3/1                                       |
| **🩺 Target Organ**     | Pelvis (Cell)                                                                         |
| **📅 Last Accessed**    | December 31, 2026                                                                     |
| **🎯 Supported Tasks**  | 🏷️ Multiclass Classification (Gleason grading), ✂️ Segmentation (Histological glands) |
| **📐 Image Size**       | ❓ Not specified in the source record                                                 |
| **📁 Data Format**      | JPEG images                                                                           |
| **👥 Demographics**     | ❓ Not specified in the source record                                                 |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                 |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 18,783                                |
| **🏥 Imaging Modality** | Histopathology                        |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of cell.
- **Target Structures**: 4 label(s) in the source record (Cell)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of cell.
- **Number of Classes**: Ordinal (4 Gleason grades)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2020.
- ✅ Carries voxel-level annotations for cell, assembled for segmentation research.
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
@article{silva2020going,
title={Going deeper through the Gleason scoring scale: An automatic end-to-end system for histology prostate grading and cribriform pattern detection},
author={Silva-Rodr{\'\i}guez, Julio and Colomer, Adri{\'a}n and Sales, Mar{\'\i}a A and Molina, Rafael and Naranjo, Valery},
journal={Computer Methods and Programs in Biomedicine},
volume={195},
pages={105637},
year={2020},
publisher={Elsevier}
}
```

---
