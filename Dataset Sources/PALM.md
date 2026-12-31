### 👁️ PALM

**Study**: Fang, et al. (2024). Open Fundus Photograph Dataset with Pathologic Myopia Recognition and Anatomical
Structure Annotation. Scientific Data.
[🔝 Back to Summary](https://HossamBalaha.github.io/Medical-Datasets-for-Artificial-Intelligence/)

| Metadata                | Details                                                                          |
|-------------------------|----------------------------------------------------------------------------------|
| **📛 Title**            | PALM                                                                             |
| **🔗 Source**           | https://palm.grand-challenge.org/Home/                                           |
| **👁️ Target Organ**     | Retina                                                                           |
| **📅 Last Accessed**    | December 31, 2026                                                                |
| **🎯 Supported Tasks**  | 🏷️ Binary Classification (Pathological myopia), ✂️ Segmentation (Myopia lesions) |
| **📐 Image Size**       | Variable (min 1444 × 1444 to max 2124 × 2056 pixels)                             |
| **📁 Data Format**      | JPEG images                                                                      |
| **👥 Demographics**     | ❓ Not specified in the source record                                            |
| **🔄 Train/Test Split** | ❓ Not specified in the source record                                            |

| Category                | Details                                                           |
|-------------------------|-------------------------------------------------------------------|
| **🖼️ Total Images**     | 1,200 fundus photographs (400 training, 400 validation, 400 test) |
| **🏥 Imaging Modality** | Fundus photography                                                |
| **🔐 License**          | ❓ Not specified in the source record                             |

#### 🏷️ Segmentation Task Details

- **Task Type**: Segmentation of the recorded target structures.
- **Target Structures**: As defined in the source record

#### 🏷️ Classification Task Details

- **Task Type**: Classification of pathological myopia.
- **Number of Classes**: Multiclass (5 lesion categories)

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
@article{fang2024open,
title={Open fundus photograph dataset with pathologic myopia recognition and anatomical structure annotation},
author={Fang, Huihui and Li, Fei and Wu, Junde and Fu, Huazhu and Sun, Xu and Orlando, Jos{\'e} Ignacio and Bogunovi{\'c}, Hrvoje and Zhang, Xiulan and Xu, Yanwu},
journal={Scientific Data},
volume={11},
number={1},
pages={99},
year={2024},
publisher={Nature Publishing Group UK London}
}
```

---
