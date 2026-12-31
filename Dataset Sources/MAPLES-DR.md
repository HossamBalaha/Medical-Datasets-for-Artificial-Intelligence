### 👁️ MAPLES-DR

**Study**: Lepetit-Aimon, et al. (2024). MAPLES-DR: MESSIDOR Anatomical and Pathological Labels for Extracting
Structures in the Diabetic Retina. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                                     |
|-------------------------|---------------------------------------------------------------------------------------------|
| **📛 Title**            | MAPLES-DR                                                                                   |
| **🔗 Source**           | https://www.nature.com/articles/s41597-024-03739-6                                          |
| **👁️ Target Organ**     | Retina (Retina)                                                                             |
| **📅 Last Accessed**    | December 31, 2026                                                                           |
| **🎯 Supported Tasks**  | 🏷️ Ordinal Classification (Diabetic retinopathy grading), ✂️ Segmentation (Retinal lesions) |
| **📐 Image Size**       | 1500 × 1500 pixels                                                                          |
| **📁 Data Format**      | JPEG images                                                                                 |
| **👥 Demographics**     | ❓ Not specified in the source record                                                       |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                                       |

| Category                | Details                               |
|-------------------------|---------------------------------------|
| **🖼️ Total Images**     | 198                                   |
| **🏥 Imaging Modality** | Fundus photography                    |
| **🔐 License**          | ❓ Not specified in the source record |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of retina.
- **Target Structures**: 12 label(s) in the source record (Retina)

#### 🏷️ Classification Task Details

- **Task Type**: Classification of retina.
- **Number of Classes**: Multiclass (12 lesion categories)

#### 💡 Usage Notes

- 📅 The source record dates the collection to 2024.
- ✅ Carries voxel-level annotations for retina, assembled for segmentation research.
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
@article{lepetit2024maples,
title={MAPLES-DR: MESSIDOR Anatomical and Pathological Labels for Explainable Screening of Diabetic Retinopathy},
author={Lepetit-Aimon, Gabriel and Playout, Cl{\'e}ment and Boucher, Marie Carole and Duval, Renaud and Brent, Michael H and Cheriet, Farida},
journal={Scientific Data},
volume={11},
number={1},
pages={914},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
